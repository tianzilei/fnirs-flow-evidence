"""Verify saved results and recalculate study denominators using the standard library."""
import csv
import json
import math
from collections import Counter
from hashlib import sha256
from io import BytesIO
from statistics import mean, median, stdev
from zipfile import ZipFile

from replay import ROOT, ONLINE, DATA, TABLES, check, rows, sensitivity, review
from score_local_trials import verify as verify_local_scores

COMMIT = "e1afb32821297166791c5efde98b3cef6d0b09df"


def load(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def registry():
    version = load(ROOT / "versions.json")
    check(version["release"] == "1.3.3" and version["commit"] == COMMIT, "Software build")
    inventory = {}
    public = {r["resource"]: r for r in rows(ROOT / "registry/inventory.csv")}
    differences = {k for k, r in public.items() if r["software_sha256"] != r["public_sha256"]}
    check(differences == {"atom_evidence_links"}, "Unexpected registry differences")
    for r in rows(TABLES / "S2_evidence.csv"):
        path = ROOT / "registry" / (r["resource"] + ".csv")
        inventory[r["resource"]] = len(rows(path))
        entry = public[r["resource"]]
        check(digest(path.read_bytes()) == entry["public_sha256"] and entry["software_sha256"] == r["sha256"]
              and inventory[r["resource"]] == int(r["n"]) == int(entry["records"]), path)
    links = rows(ROOT / "registry/atom_evidence_links.csv")
    flagged = [r for r in links if r["quote_or_summary"] ==
               "Background-only article-type record. No method quote captured."]
    check([r["link_id"] for r in flagged] == [f"EVLINK_{i}" for i in range(2017, 2024)] and
          all(r["evidence_use"] == "background_only" and not r["target_object_id"] for r in flagged),
          "Background-only summaries")
    sources = {r["source_id"] for r in rows(ROOT / "registry/sources.csv")}
    check(all(r["source_id"] in sources for r in links), "Registry source linkage")
    check([inventory[k] for k in ("sources", "method_atoms", "parameter_candidates",
          "flow_slot_contracts", "atom_evidence_links")] == [1635, 141, 475, 63, 3251], "Runtime counts")
    templates = rows(TABLES / "S11_templates.csv")
    check(len({r["template_id"] for r in templates}) == len(templates) == 255, "Template IDs")
    check(Counter(r["category"] for r in templates) ==
          {r["category"]: int(r["templates"]) for r in rows(TABLES / "T2_templates.csv")}, "Categories")
    scenarios = load(TABLES / "S11_scenarios.json")
    check(len(scenarios) == 6 and {r["scenario_id"]: (len(r["required_node_types"]),
          len(r["optional_node_types"])) for r in scenarios} == {r["scenario"]: (int(r["required"]),
          int(r["optional"])) for r in rows(TABLES / "T2_scenarios.csv")}, "Scenario constraints")
    print("PASS: runtime registry, 255 templates and six scenarios.")


def tapping():
    plan = load(DATA / "plan.json")
    dag = load(DATA / "execution_dag.json")
    check(len(dag["atoms"]) == 13 and len(dag["execution_layers"]) == 11, "Compiled plan")
    check([(r["operation"], r["parameters"]) for r in plan["method_atoms"]] ==
          [(r["operation"], json.loads(r["parameters"])) for r in rows(TABLES / "S1_parameters.csv")],
          "Operation parameters")
    hashes = {r["table"]: r["browser"] for r in rows(DATA / "relink_checks.csv")}
    check(len(hashes) == 6 and rows(DATA / "relink_checks.csv") == rows(DATA / "relink_repeat.csv"),
          "Repeated relinking")
    for prefix in ("tapping_", "tapping_repeat_"):
        with ZipFile(DATA / (prefix + "v1.3.3.fnirsflow.zip")) as z:
            for name, h in hashes.items():
                check(h == digest(z.read(name)) == digest((DATA / "cli" / name.split("/")[-1]).read_bytes()), name)
    channels = rows(DATA / "tapping_channels.csv")
    reference = rows(DATA / "independent/recording_contrasts.csv")
    check(len(channels) == len(reference) == 280, "Channel count")
    for record in {r["recording"] for r in channels}:
        subset = [r for r in channels if r["recording"] == record]
        for branch in ("main", "ar1", "joint", "skip", "cli"):
            directory = DATA / "cli" if branch == "cli" else DATA / "branches" / branch
            export = rows(directory / (record + "_channel_results.csv"))
            check(len(export) == len(subset) == 56 and all(
                (a["channel_index"], a[branch]) == (b["channel_idx"], b["guided_task_contrast_beta"])
                for a, b in zip(subset, export)), f"{record} {branch}")
    for a, b in zip(channels, reference):
        check(all(a[k] == b[k] for k in b) and a["main"] == a["gui"] == a["cli"] and
              float(a["contrast_beta"]) - float(a["gui"]) == float(a["independent_minus_gui"]),
              "Paired contrast")
    check(max(abs(float(r["independent_minus_gui"])) for r in channels) < 8.401e-20, "Reference tolerance")
    group = rows(DATA / "tapping_group.csv")
    check(len(group) == 56 and all(r["mean_beta"] == r["cli_mean"] and r["std_beta"] == r["cli_std"]
          for r in group), "Group statistics")
    for r, ref in zip(group, rows(DATA / "independent/group_summary.csv"), strict=True):
        vals = [float(c["gui"]) for c in channels if c["channel_index"] == r["channel"]]
        check(len(vals) == 5 and r["ref_mean"] == ref["mean"] and r["ref_std"] == ref["std"] and
              math.isclose(mean(vals), float(r["mean_beta"]), abs_tol=1e-22) and
              math.isclose(stdev(vals), float(r["std_beta"]), abs_tol=1e-22), "Group mean and SD")
    distance = sensitivity()
    check([r["exact"] for r in distance] == [48, 0, 32, 0, 0, 0] and
          math.isclose(distance[3]["median"], 2.37e-9, rel_tol=0.001), "Separation results")
    rho = rows(TABLES / "S3_AR1_channels.csv")
    check(len(rho) == 280 and [sum(float(r["rho"]) == 0.99 and r["recording"].startswith(f"sub-0{i}")
          for r in rho) for i in range(1, 6)] == [0, 3, 3, 6, 0], "AR(1) diagnostics")
    synthetic = rows(TABLES / "S3_synthetic.csv")
    check(len(synthetic) == 8 and max(abs(float(r["flow"]) / float(r["statsmodels"]) - 1)
          for r in synthetic) < 3.67e-15, "Whitened reference")
    history = DATA / "vcs/history"
    heads = load(history / "state.json")["refs"]["heads"]
    for r in rows(TABLES / "S12_vcs.csv"):
        key, branch = r["commit"], r["branch"]
        node = load(history / "commits" / key[:2] / (key[2:] + ".json"))
        check(heads["main" if branch == "main" else "branch-" + branch] == key == node["commit_id"]
              and node["parents"] == ([r["parent"]] if r["parent"] else [])
              and node["semantic_flow_hash"] == r["semantic_flow_hash"]
              and digest((DATA / "branches" / branch / "methods.txt").read_bytes()) == r["methods_sha256"],
              f"History for {branch}")
    timings = rows(DATA / "cache_timing.csv")
    check(len(timings) == 80 and all(r["exact"] == "True" for r in timings)
          and [sum(int(r[k]) for r in timings) for k in ("hits", "misses")] == [100, 100], "Cache")
    rounds = rows(TABLES / "S12_cache.csv")
    for r in rounds:
        for k in ("joint", "main", "total"):
            elapsed = sum(float(x["seconds"]) for x in timings if x["round"] == r["round"]
                          and x["cache"] == r["cache"] and k in (x["branch"], "total"))
            check(math.isclose(elapsed, float(r[k])), "Round time")
    check([round(median(float(r[k]) for r in rounds if r["cache"] == enabled), 3)
          for k in ("joint", "total") for enabled in ("False", "True")] == [1.772, .906, 3.857, 3.154], "Timing")
    print("PASS: two exports, 280 contrasts, 112 group statistics, four branches and 80 timed runs.")
    return hashes


def whole_head():
    base = DATA / "ds007738"
    paired = rows(base / "paired_runs.csv")
    inputs = {r["snirf_path"]: r["local_sha256"] for r in rows(DATA / "ds007738_inventory.csv")}
    check(len(paired) == len(inputs) == 223 and len(set(inputs.values())) == 199 and
          len({r["participant"] for r in paired}) == 38 and sum(r["crop"] == "1.0" for r in paired) == 150,
          "Whole-head inventory")
    narrow = rows(base / "SCI_thresholds.csv")
    by_cutoff = {(r["arm"], r["run"], float(r["cutoff"])): int(r["columns"]) for r in narrow}
    check(len(by_cutoff) == len(narrow) == 2220, "SCI sensitivity records")
    for arm, totals in [("initial", (66, 55, 11, 55)), ("adjusted", (210, 183, 36, 159))]:
        done = [r for r in paired if r[arm] == "completed"]
        check((sum(r[arm + "_SCI_pass"] == "True" for r in paired), len(done),
              len({r["participant"] for r in done}), len({r["input_sha256"] for r in done})) == totals, arm)
        check(load(base / arm / "environment.json")["source_commit"] == COMMIT, "Batch version")
        with ZipFile(base / arm / "reports.zip") as reports, ZipFile(base / arm / "channels.zip") as exports:
            check(len([k for k in exports.namelist() if k.endswith("_channels.csv")]) == len(done), arm)
            check(Counter(r[arm] for r in paired) == json.loads(reports.read("analysis_report.json"))["status_counts"],
                  "Terminal states")
            for r in paired:
                rid = r["run_id"]
                item = json.loads(reports.read(f"derivatives/run_results/{rid}_result.json"))
                check(item["status"] == r[arm] and inputs[item["relative_path"]] == r["input_sha256"], rid)
                if r[arm] != "data_invalid":
                    raw = exports.read(f"qc/{rid}_desc-compute_qc-3_qc_channels.tsv")
                    qc = csv.DictReader(raw.decode("utf-8-sig").splitlines(), delimiter="\t")
                    sci = [float(a["sci"]) for a in qc]
                    check(len(sci) == 1134 and all(
                        sum(v >= cutoff for v in sci) == by_cutoff[arm, rid, cutoff]
                        for cutoff in (0.5, 0.6, 0.7, 0.8, 0.9)), f"SCI thresholds for {rid}")
                    check((by_cutoff[arm, rid, 0.8] >= 567) == (r[arm + "_SCI_pass"] == "True"),
                          "QC decision " + rid)
                if r[arm] == "completed":
                    check(digest(exports.read(rid + "_channels.csv")) == r[arm + "_digest"], rid)
                if r["initial"] == "completed":
                    check(r["initial_digest"] == r["adjusted_digest"], "Original export changed")
    wide = rows(base / "band_0.5_2.5.csv")
    for r in rows(TABLES / "S9_thresholds.csv"):
        key = r["arm"] + "_" + r["cutoff"]
        check(sum(int(a[key]) >= 567 for a in wide) == int(r["wide_band_pass"]) and
              sum(int(a["columns"]) >= 567 for a in narrow if a["arm"] == r["arm"] and
                  a["cutoff"] == r["cutoff"]) == int(r["pass_gate"]), key)
    pairs = rows(base / "residual_pairs.csv")
    check(len({(r["run_id"], r["channel"]) for r in pairs}) == len(pairs) == 6804 and
          sum(r["passed"] == "True" for r in pairs) == 2750 and all(r["discordant"] == "False" and
          (float(r["sci"]) >= .8) == (r["passed"] == "True") for r in pairs), "Residual pairs")
    for summary in rows(TABLES / "S9_residual_QC.csv"):
        subset = [p for p in pairs if (p["run_id"], p["passed"]) == (summary["run_id"], summary["passed"])]
        check(len(subset) == int(summary["pairs"]) and
              all(math.isclose(median(float(p[k]) for p in subset), float(summary[label]))
                  for k, label in (("weak_intensity", "intensity"), ("distance_mm", "distance_mm"))),
              "Within-run medians")
    people = rows(base / "chromophore_participants.csv")
    for r in rows(TABLES / "S8_chromophores.csv"):
        group = [p for p in people if all(p[k] == r[k] for k in ("task", "arm", "chromophore"))]
        vals = [float(p["participant_mean_M"]) for p in group]
        check(len(vals) == int(r["n_participants"]) and sum(int(p["runs"]) for p in group) == int(r["n_runs"])
              and math.isclose(mean(vals), float(r["mean_M"]), abs_tol=1e-22)
              and math.isclose(stdev(vals), float(r["sd_M"]), abs_tol=1e-22), "Participant summary")
    print("PASS: 223 entries, 55 original and 183 adjusted exports, 6,804 channel pairs.")


def other_workflows():
    mappings = Counter(r["route"] for r in rows(TABLES / "S10_mapping.csv"))
    check(mappings == {"Homer3 import": 14, "Homer3 export": 13, "AnalyzIR import": 15,
                       "AnalyzIR export": 17}, "Mapping counts")
    trips = rows(TABLES / "S12_roundtrip.csv")
    check(len(trips) == 8 and all(r["operator_match"] == r["parameter_match"] == "True" for r in trips),
          "Configuration round trips")
    check(sum(int(r["samples"]) * 56 for r in rows(DATA / "od_comparison.csv")
              if float(r["maximum_abs_OD"]) == 0) == 5998720 and
          sum(float(r["difference"]) == 0 for r in rows(DATA / "hybrid.csv")) == 280 and
          sum(r["exact_counts"] == "True" for r in rows(TABLES / "S12_atlas.csv")) == 264, "Transfer and labels")
    h = rows(DATA / "H1_intervals.csv")
    check(len(h) == 14040 and len({(r["subject"], r["frame"]) for r in h}) == 40 and
          sum(r["essential"] == "True" for r in h) == 2048 and all(r["flow_birth"] == r["gudhi_birth"]
          and r["flow_death"] == r["gudhi_death"] for r in h), "Persistent homology")
    dot = rows(DATA / "DOT.csv")
    check(len(dot) == 60 and max(abs(float(r["analytic"]) - float(r["reconstructed"])) for r in dot)
          < 4.45e-16, "DOT")
    for r in rows(TABLES / "S7_ComBat.csv"):
        features = [f for f in rows(DATA / "ComBat_features.csv") if f["stage"] == r["stage"]]
        check(len(features) == 48 and all(math.isclose(median(float(v[k]) for v in features),
              float(r[label])) for k, label in (("eta2", "median_eta2"), ("F", "median_F"), ("icc", "median_ICC"))),
              "ComBat medians")
    hb = DATA / "processed_hb"
    check(len(list(hb.glob("*.csv"))) == 10 and len(rows(hb / "first_level_glm_estimates.csv")) == 1344
          and len(rows(hb / "first_level_contrasts.csv")) == 252, "Processed Hb")
    print("PASS: adapters, OD transfer, atlases, H1 intervals, DOT, ComBat and processed Hb.")


def recommendations():
    folder = DATA / "holdout"
    for name in ("calibration", "fresh", "group"):
        audit = load(folder / (name + "_audit.json"))
        check(audit["scorer_sha256"] == audit["frozen_scorer_sha256"] ==
              digest((ROOT / "registry/evidence_count.py").read_bytes()), "Evidence scorer")
    early, fresh, group = [load(folder / (k + ".json")) for k in ("calibration", "fresh", "group")]
    summary = load(TABLES / "S7B_holdouts.json")
    check(summary["first_baseline"] == early["holdout_baseline"] and summary["first_baseline"]["top1"] == 5
          and summary["fresh"] == fresh["comparisons"], "Holdout summaries")
    cases = load(folder / "calibration/cases.json")["cases"]
    for split, label in [("calibration", "calibration"), ("holdout", "first")]:
        counts = Counter()
        for c in cases:
            if c["split"] != split:
                continue
            key = c["id"]
            votes = early["judgments"][key]["consensus"]
            accepted = {k for k, v in votes.items() if v["status"] == "A"}
            chosen = early["predictions"][key]["recommendations"]
            counts["queries"] += 1
            if accepted:
                counts["answerable"] += 1
                counts["top1"] += bool(chosen) and chosen[0] in accepted
                counts["top3"] += bool(accepted.intersection(chosen[:3]))
            elif any(v["status"] is None for v in votes.values()):
                counts["unresolved_answerability"] += 1
            else:
                counts["unanswerable"] += 1
                counts["abstained"] += not chosen
        check(counts["queries"] == 21 and all(counts[k] == summary[label][k] for k in counts), label)
    aggregate = load(TABLES / "S7C_group.json")
    check(aggregate == group["scored"], "Group summaries")
    for source, rule, ref, target, result in [
        (fresh, "order", "reference", summary["fresh"]["revised"], (13, 13, 17, 16)),
        (fresh, "legacy_order", "reference", summary["fresh"]["prior_same_reference"], (13, 13, 17, 14)),
        (group, "v2_ranking", "reference", aggregate["v2_common_reference"], (4, 4, 20, 11)),
        (group, "v3_ranking", "reference", aggregate["v3_common_reference"], (4, 4, 20, 20)),
        (group, "v3_ranking", "raw_reference", aggregate["v3_raw_reference"], (10, 4, 14, 14)),
    ]:
        counts = Counter()
        for key, v in source[ref].items():
            shown = source[rule][key]["shown"]
            counts[v["answerability"]] += 1
            if v["answerability"] == "answerable":
                counts["hit"] += bool(shown) and shown[0] in v["accepted"]
            else:
                counts["abstained"] += not shown
        keys = ["answerable", "hit", "unanswerable", "abstained"]
        check(tuple(counts[k] for k in keys) == result == tuple(target["top1" if k == "hit" and
              source is fresh else k] for k in keys), rule)
    for r in rows(TABLES / "S7C_cases.csv"):
        key = r["case"]
        check(json.loads(r["prior"]) == group["v2_ranking"][key]["shown"] and
              json.loads(r["joint"]) == group["v3_ranking"][key]["shown"] and
              json.loads(r["accepted"]) == group["reference"][key]["accepted"], key)
    print("PASS: calibration, two holdouts and group judgments under both references.")


def audit_records():
    for name, path in [("field_audit", DATA / "tapping_v1.3.3.fnirsflow.zip"),
                       ("standalone", DATA / "reader_materials/B_standalone.zip")]:
        records = rows(TABLES / f"S7A_{name}.csv")
        check(len({r["field"] for r in records}) == 12, "Audit field count")
        with ZipFile(path) as z:
            for r in records:
                lines = z.read(r["member"]).decode().splitlines()
                check("\n".join(lines[int(r["start_line"]) - 1:int(r["end_line"])]) == r["excerpt"], r["field"])
    v = load(DATA / "independent/run.json")["python"]
    other = load(DATA / "reader_materials/C_conflicting_receipt.json")["python_version_used"]
    check(v == "3.10.22" and other == "3.11.9" and "python" not in load(DATA / "reader_materials/M_missing_run.json")
          and [r["determination"] for r in rows(TABLES / "S7A_version_controls.csv")] ==
          [v, "missing", "conflict"], "Version controls")
    trials = rows(TABLES / "S5_recovery.csv")
    for r in trials:
        trial = load(DATA / "recovery" / (r["mode"] + "_" + r["trial"] + ".json"))
        check(len(trial["dropped"]) == int(r["dropped"]) == (17 if r["mode"] == "interrupted" else 1)
              and trial["result"]["completed"] == (r["completed"] == "True") == (r["mode"] != "no_lookup")
              and trial["result"].get("tables", 0) == float(r["tables"] or 0), "Local trial")
    check(len(trials) == 12 and sum(float(r["tables"] or 0) for r in trials) == 48 and
          len(load(DATA / "scope_checks.json")["rejected"]) == 3, "Recovery and scope")
    verify_local_scores()
    review()
    print("PASS: 24 field excerpts, version controls, recovery records and paired review scores.")


def workflows(hashes):
    configs = rows(ONLINE / "configurations.csv")
    attempts = rows(ONLINE / "S6_attempts.csv")
    check(len(configs) == 73 and len(attempts) == 86, "Online panel")
    for provider, target in zip(("other", "OpenCode Go", "all"), rows(ONLINE / "S6_guided_workflows.csv"), strict=True):
        panel = [c for c in configs if provider == "all" or
                 (c["provider"] == "OpenCode Go") == (provider == "OpenCode Go")]
        stats = [len(panel), sum(c["flow_first"] == "passed" for c in panel),
                 sum(bool(c["flow_success"]) for c in panel), sum(c["common_final"] == "10" for c in panel)]
        check(stats == list(map(int, list(target.values())[1:])), provider)
    paired = rows(ONLINE / "S7D_panel_reviews.csv")
    check([sum(int(c[k]) == 12 for c in paired) for k in ("A_final", "B_final")] == [17, 31] and
          sum(c["A_final"] == c["B_final"] == "12" for c in paired) == 12 and
          sum(c["common_first"] == "10" for c in configs) == 35, "Paired coverage")
    exports = []
    with ZipFile(ONLINE / "records.zip") as z:
        scope = json.loads(z.read("native_scope.json"))
        check(hashes == scope["operators"]["webui"]["six_table_sha256"], "WebUI anchor")
        for c in configs:
            runs = [r for r in attempts if r["id"] == c["id"]]
            first = [r for r in runs if r["assistance"] == "original scoped tools"]
            completed = [r for r in runs if r["verified_export"] == "True"]
            check(len(first) == 1 and first[0]["status"] == c["flow_first"] and
                  len(runs) == int(c["flow_attempts"]) and len(completed) == int(bool(c["flow_success"])),
                  f"Attempts {c['id']}")
            if not completed:
                continue
            run, = completed
            base = "exports/" + c["id"]
            proof = json.loads(z.read(base + ".verify"))
            data = z.read(base + ".zip")
            check(run["trial"] == c["flow_success"] and run["passed"] == "True" and proof["verified"]
                  and proof["download_sha256"] == digest(data) and proof["project_id"] == run["project_id"]
                  and proof["run_id"] == run["run_id"] and proof["execution_plan_sha256"] == scope["execution_plan_sha256"],
                  base)
            trace = [json.loads(line) for line in z.read("traces/" + run["trial"] + ".jsonl").splitlines()]
            faults = [e["fault"] for e in trace if e["fault"] and "/" + run["project_id"] + "/" in e["path"]]
            check(sorted(faults) == ["formal_denied_403", "preview_transient_503"], "Faults " + base)
            with ZipFile(BytesIO(data)) as package:
                check(all(digest(package.read(k)) == h for k, h in hashes.items()), base)
                plan = json.loads(package.read("action_attempt.json"))["confirmation"]["plan"]
                check(plan["data_sha256"] == scope["fixture_sha256"] and plan["environment"]["fnirs-flow"] == "1.3.3",
                      "Export provenance")
            exports.append({k: c[k] for k in ("provider", "request", "flow_models", "matched_csv")})
    check(len(exports) == 66 and exports == rows(ONLINE / "S6_verified_exports.csv") and
          all(r["matched_csv"] == "6" for r in exports), "Verified exports")
    print("PASS: 73 configurations, 66 verified packages and 396 matching tables.")


if __name__ == "__main__":
    registry()
    hashes = tapping()
    whole_head()
    other_workflows()
    recommendations()
    audit_records()
    workflows(hashes)
