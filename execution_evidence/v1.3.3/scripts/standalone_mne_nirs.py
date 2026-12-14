#!/usr/bin/env python3
"""Fit the agreed finger-tapping contrast directly from the five public recordings."""

import argparse
import csv
import json
import platform
import sys
from importlib.metadata import version
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from mne.preprocessing.nirs import (
    beer_lambert_law,
    optical_density,
    scalp_coupling_index,
    short_channels,
    temporal_derivative_distribution_repair,
)
from mne_nirs.statistics import run_glm
from scipy.stats import gamma
from threadpoolctl import threadpool_limits


SUBJECTS = [f"sub-{number:02d}" for number in range(1, 6)]
CONDITIONS = ["15.0", "Control", "Tapping/Right", "Tapping/Left"]
CONTRAST = np.array([0, -1, 0, 1])


def task_design(events_path, sample_count, sfreq):
    with events_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    active = [row for row in rows if row.get("include", "1").strip().lower() in {"1", "true", "yes"}]
    assert {row["trial_type"].strip() for row in active} == set(CONDITIONS)
    stimulus = {label: np.zeros(sample_count) for label in CONDITIONS}
    for row in active:
        onset = max(0, int(float(row["onset"]) * sfreq))
        duration = max(1, round(float(row["duration"]) * sfreq))
        stimulus[row["trial_type"].strip()][onset:onset + duration] += 1.0 / sfreq if float(row["duration"]) > 0 else 1.0
    hrf_times = np.arange(0.0, 32.0, 1.0 / sfreq)
    kernel = gamma.pdf(hrf_times, 6) - 0.35 * gamma.pdf(hrf_times, 12)
    kernel /= kernel.max()
    regressors = {
        label: np.convolve(stimulus[label], kernel)[:sample_count]
        for label in CONDITIONS
    }
    regressors["drift_1"] = np.linspace(-1.0, 1.0, sample_count)
    for harmonic in range(1, 1 + int(np.floor(2 * (sample_count / sfreq) * 0.01))):
        regressors[f"high_pass_{harmonic}"] = np.cos(
            np.pi * (np.arange(sample_count) + 0.5) * harmonic / sample_count
        )
    regressors["constant"] = np.ones(sample_count)
    return pd.DataFrame(regressors, index=np.arange(sample_count) / sfreq)


def sequential_short_regression(haemoglobin):
    mask = short_channels(haemoglobin.info, threshold=0.01)
    assert np.any(mask) and np.any(~mask)
    signal = haemoglobin.get_data()
    out = signal.copy()
    n = signal.shape[1]
    for short in signal[mask]:
        centered_short = short - short.mean()
        energy = centered_short @ centered_short
        if energy > 0:
            response = out[~mask]
            centered = response - response.mean(axis=1, keepdims=True)
            # Match the declared historical coefficient: sample covariance divided by
            # population variance. Subtract each nuisance signal before the next fit.
            coefficient = (centered @ centered_short) * (n / (n - 1)) / energy
            out[~mask] = response - coefficient[:, None] * short
    corrected = mne.io.RawArray(out, haemoglobin.info.copy(), first_samp=haemoglobin.first_samp, verbose=False)
    corrected.set_annotations(haemoglobin.annotations.copy())
    return corrected, mask


def fit_record(data_root, subject):
    record = f"{subject}_task-tapping"
    stem = data_root / subject / "nirs" / record
    raw = mne.io.read_raw_snirf(f"{stem}_nirs.snirf", preload=True, verbose=False)
    od = optical_density(raw)
    sci = scalp_coupling_index(od, l_freq=0.7, h_freq=1.5, verbose=False)
    cleaned = temporal_derivative_distribution_repair(od)
    cleaned.filter(0.01, 0.2, method="fir", fir_design="firwin", fir_window="hamming",
                   phase="zero", pad="reflect_limited", verbose=False)
    hb = beer_lambert_law(cleaned, ppf=6.0)
    corrected, short_mask = sequential_short_regression(hb)
    fs = float(corrected.info["sfreq"])
    design = task_design(Path(f"{stem}_events.tsv"), len(corrected.times), fs)
    glm = run_glm(corrected, design, noise_model="ols", n_jobs=1, verbose=0)
    # Use MNE-NIRS's contrast calculation, with zero weights on drift and intercept.
    contrast_vector = np.pad(CONTRAST, (0, design.shape[1] - len(CONTRAST)))
    estimated = glm.compute_contrast(contrast_vector, contrast_type="t")
    frame = estimated.to_dataframe()
    effects = frame.set_index("ch_name")["effect"]
    assert effects.index.is_unique and set(effects.index) == set(corrected.ch_names)
    table = pd.DataFrame({
        "recording": record,
        "channel_index": np.arange(len(corrected.ch_names)),
        "channel_name": corrected.ch_names,
        "contrast_beta": effects.loc[corrected.ch_names].to_numpy(),
    })
    assert len(table) == 56 and np.isfinite(table.contrast_beta).all()
    metadata = {
        "recording": record, "sample_rate_hz": fs, "samples": len(corrected.times),
        "regressors": list(design.columns), "short_channels": int(short_mask.sum()),
        "sci_below_0_8": int((sci < 0.8).sum()),
    }
    return table, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    mne.set_log_level("ERROR")
    with threadpool_limits(limits=1):
        result = [fit_record(args.data_root, subject) for subject in SUBJECTS]
    frames, details = zip(*result, strict=True)
    all_channels = pd.concat(frames, ignore_index=True)
    all_channels.to_csv(args.output / "recording_contrasts.csv", index=False)
    group = all_channels.groupby("channel_index")["contrast_beta"].agg(["size", "mean", "std"])
    group.to_csv(args.output / "group_summary.csv")
    assert not any(name.split(".", 1)[0] == "fnirs_flow" for name in sys.modules)
    versions = {name: version(name) for name in ["mne", "mne-nirs", "nilearn", "numpy", "scipy", "pandas"]}
    (args.output / "run.json").write_text(json.dumps({
        "python": platform.python_version(), "versions": versions, "recordings": details,
        "fit": "mne_nirs.statistics.run_glm with noise_model='ols'",
        "contrast": "Tapping/Left minus Control", "weights": CONTRAST.tolist(),
        "qc_policy": "Report SCI and retain all channels for the fitted contrast.",
    }, indent=2) + "\n")
    print(f"Fitted {len(frames)} recordings, {len(all_channels)} contrasts and {len(group)} summary rows.")


if __name__ == "__main__":
    main()
