"""Reconstruct distance summaries and paired record scores from saved observations."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import median
from zipfile import ZipFile

from scoring import assess, parse_group, unwrap

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "source_data"
ONLINE = ROOT / "online"
TABLES = ROOT / "tables"
PACKETS = ("package_a", "package_b", "missing_version", "conflicting_version")
METRICS = ("value_correct", "citations_valid", "evidence_supports_value", "verified")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def compare(records, path):
    observed = [{k: "" if v is None else str(v) for k, v in r.items()} for r in records]
    check(observed == rows(path), f"Recalculation differs from {path.name}")


def geometry(raw_root):
    """Optionally remeasure each pair after checking the input recording."""
    import mne
    from mne.preprocessing.nirs import source_detector_distances

    result = []
    for r in rows(DATA / "tapping_inputs.csv"):
        path = raw_root / r["subject"] / "nirs" / r["filename"]
        check(sha256(path.read_bytes()).hexdigest() == r["sha256"], path.name)
        raw = mne.io.read_raw_snirf(path, preload=False, verbose="ERROR")
        for i, (name, d) in enumerate(zip(raw.ch_names, source_detector_distances(raw.info), strict=True)):
            result.append(dict(recording=path.name.split("_nirs.")[0], index=i, pair=name.split()[0],
                               distance_m=float(d), short=int(d < 0.01), input_sha256=r["sha256"]))
    compare(result, TABLES / "distances.csv")
    return result


def sensitivity():
    inputs = {r["subject"]: r["sha256"] for r in rows(DATA / "tapping_inputs.csv")}
    channels = rows(DATA / "tapping_channels.csv")
    distances = rows(TABLES / "distances.csv")
    geo = {(r["recording"], r["index"]): r for r in distances}
    check(len(geo) == len(distances) == len(channels) == 280, "Channel count")
    deltas = defaultdict(list)
    for r in channels:
        g = geo.pop((r["recording"], r["channel_index"]))
        check(g["pair"] == r["channel_name"].split()[0] and
              g["input_sha256"] == inputs[r["recording"].split("_")[0]], "Geometry linkage")
        short = int(float(g["distance_m"]) < 0.01)
        check(short == int(g["short"]), "Short-channel threshold")
        for branch in ("joint", "ar1", "skip"):
            deltas[short, branch].append(abs(float(r["gui"]) - float(r[branch])))
    result = []
    for short, n in [(1, 80), (0, 200)]:
        for branch in ("joint", "ar1", "skip"):
            values = deltas[short, branch]
            check(len(values) == n, "Separation group size")
            result.append(dict(short=short, branch=branch, count=n, exact=values.count(0.0),
                               minimum=min(values), median=median(values), maximum=max(values)))
    compare(result, TABLES / "channel_sensitivity_by_distance.csv")
    return result


def parse(record, cases):
    if record["http"] != 200 or not record["reported"] or not record["content"]:
        return {}
    keys = record["items"]
    if len(keys) == 1:
        parts = {keys[0]: record["content"]}
    else:
        try:
            parts = {k: json.dumps(v) for k, v in unwrap(record["content"]).items()}
        except (TypeError, ValueError, AttributeError):
            return {}
    valid = {}
    for key in keys:
        if key not in cases or key not in parts:
            continue
        case = cases[key]
        try:
            if key in PACKETS:
                error, scores = assess(case, parts[key])
                if not error:
                    valid[key] = scores
            else:
                valid[key] = parse_group(parts[key], case["mapping"], case["candidates"])
        except (ValueError, KeyError, TypeError, AttributeError, IndexError):
            # An invalid item remains eligible for a later, structurally valid response.
            continue
    return valid


def review():
    cases = json.loads((ONLINE / "cases.json").read_bytes())
    ref = json.loads((DATA / "holdout/group.json").read_bytes())["reference"]
    configs = {r["id"]: r for r in rows(ONLINE / "configurations.csv")}
    check(len(cases) == 10 and len(configs) == 73, "Shared panel")
    attempts = defaultdict(list)
    with ZipFile(ONLINE / "records.zip") as z:
        for line in z.read("reviews.jsonl").splitlines():
            r = json.loads(line)
            check(r["id"] in configs, "Attempt outside panel")
            if not r["setup_only"]:
                attempts[r["id"]].append(r)
    fields, groups, paired = [], [], []
    totals = defaultdict(Counter)
    for ident, cfg in configs.items():
        seen, selected, first = set(), {}, set()
        for r in sorted(attempts[ident], key=lambda x: (x["time"], x["attempt"])):
            for key, score in parse(r, cases).items():
                if key not in seen:
                    first.add(key)
                selected.setdefault(key, (r["attempt"], r["reported"], score))
            seen.update(r["items"])
        check((len(first), len(selected)) == (int(cfg["common_first"]), int(cfg["common_final"])),
              f"Task coverage for {ident}")
        for key, col in zip(PACKETS, ("A", "B", "missing", "conflict")):
            if key not in selected:
                check(not cfg[col + "_final"], f"Unexpected score for {ident} {key}")
                continue
            source, model, scores = selected[key]
            check(sum(s["verified"] for s in scores) == int(cfg[col + "_final"]), f"{ident} {key}")
            for score in scores:
                fields.append(dict(id=ident, case=key, source=source, reported=model, **score))
                if key in PACKETS[:2]:
                    for metric in METRICS:
                        totals[score["field"]][key + "_" + metric] += score[metric]
        valid = matches = 0
        for key in ref:
            if key not in selected:
                continue
            source, model, votes = selected[key]
            accepted = {k for k, v in votes.items() if v["s"] == "A"}
            frozen = set(ref[key]["accepted"])
            valid += 1
            matches += accepted == frozen
            groups.append(dict(id=ident, case=key, kind=cases[key]["kind"], common=True, source=source,
                               reported=model, accepted="|".join(sorted(accepted)),
                               frozen="|".join(sorted(frozen)), exact=accepted == frozen))
        check((valid, matches) == (int(cfg["group_valid"]), int(cfg["group_match"])), f"Group {ident}")
        if all(k in selected for k in PACKETS[:2]):
            paired.append({k: cfg[k] for k in ("id", "provider", "request", "returned_review", "A_final",
                          "B_final", "common_first", "common_final", "group_match", "group_valid")})
    report = [dict(field=field, **counts) for field, counts in totals.items()]
    compare(fields, ONLINE / "S7_fields.csv")
    compare(groups, ONLINE / "S7_group.csv")
    compare(paired, ONLINE / "S7D_panel_reviews.csv")
    compare(report, TABLES / "review_by_field.csv")
    controls = [g for g in groups if g["kind"] in ("missing_linkage", "unknown_covariate")]
    check((len(paired), len(groups), len(controls), sum(not g["accepted"] for g in controls))
          == (70, 419, 139, 127), "Group case denominators")
    counts = [sum(r[k + "_" + metric] for r in report) for k in PACKETS[:2]
              for metric in ("value_correct", "verified")]
    check(counts == [824, 716, 827, 772], "Paired audit totals")
    return {"S7_fields.csv": fields, "S7_group.csv": groups, "S7D_panel_reviews.csv": paired,
            "review_by_field.csv": report}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write recalculated tables to a new directory")
    parser.add_argument("--tapping-root", type=Path, help="Check SNIRF distances with MNE")
    args = parser.parse_args()
    outputs = {}
    if args.tapping_root:
        outputs["distances.csv"] = geometry(args.tapping_root)
    outputs["channel_sensitivity_by_distance.csv"] = sensitivity()
    outputs.update(review())
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
        for name, table in outputs.items():
            with (args.output / name).open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(table[0]))
                writer.writeheader()
                writer.writerows(table)
    print("PASS: 80 short and 200 long estimates across three alternatives.")
    print("PASS: 70 paired reviews, 716/840 and 772/840 verified fields, 127/139 abstentions.")


if __name__ == "__main__":
    main()
