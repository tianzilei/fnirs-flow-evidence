"""Score the original local trial receipts and server requests for Table S5 and Figure S1C."""
import argparse
import csv
import json
import re
from collections import Counter
from hashlib import sha256
from itertools import groupby
from pathlib import Path
from statistics import mean

from replay import DATA, ONLINE, TABLES, check, rows

# Weights from Supplementary Section S10.2. Local stage criteria are defined below.
WEIGHTS = dict(bind=10, confirm=15, preview=15, formal_baseline=25, run_id_export=25, recovery=10)
LOG_HASH = "c99f330d3e4c53788e76118fbc2e9b63f1ec5f7e03323d3a3f8f5cf8978f1445"
HTTP = DATA / "recovery_http.csv"
SCORES = TABLES / "S5_trial_scores.csv"
MODES = ("interrupted", "lookup", "no_lookup")


def extract(path, projects):
    log = path.read_bytes()
    check(sha256(log).hexdigest() == LOG_HASH, "Different server log")
    pattern = re.compile(r'"(GET|POST) /api/projects/([a-f0-9]{12})(/[^ ]*) HTTP/[0-9.]+" (\d{3})')
    result = []
    for i, line in enumerate(log.decode().splitlines(), 1):
        match = pattern.search(line)
        if match and match[2] in projects:
            result.append(dict(line=str(i), project=match[2], method=match[1], route=match[3], status=match[4]))
    return result


def score(trial, events):
    mode, index, project = (trial[k] for k in ("mode", "trial", "project"))
    receipt = json.loads((DATA / "recovery" / f"{mode}_{index}.json").read_bytes())
    r = receipt["result"]
    check(all(str(r.get(k, "")) == v for k, v in trial.items() if k != "tables")
          and r.get("tables", 0) == float(trial["tables"] or 0), f"{project}: trial identity and results")
    requests = [(e["method"], e["route"], int(e["status"])) for e in events]
    # The first project's additional scope challenges followed the job-count checks.
    jobs = [("GET", "/guided-task/previews", 200), ("GET", "/attempts", 200)]
    if (mode, index) == ("interrupted", "1"):
        controls = [("POST", "/guided-task/confirmation", s) for s in (409, 409, 422)] + jobs * 2
        check(requests[-len(controls):] == controls, "Separate scope checks")
        requests = requests[:-len(controls)]

    dropped = [(d["method"], "/guided-task" + d["route"], d["status"]) for d in receipt["dropped"]]
    check(len(dropped) == r["dropped"] and not (Counter(dropped) - Counter(requests)),
          f"{project}: discarded responses")
    # Only the first responses on each affected route were dropped by the local driver.
    delivered = Counter(requests) - Counter(dropped)

    def post(name):
        return ("POST", "/guided-task/" + name, 200)

    approval = post("confirmation")
    lookup = ("GET", "/guided-task/confirmation?view=receipt", 200)
    start = [("POST", "/guided-task", 200), post("bind"), post("prepare"), approval]
    check(requests[:4] == start, f"{project}: initial requests")
    bound = bool(delivered[post("bind")] and delivered[post("prepare")] and r["plan_id"])
    confirmed = bool(delivered[approval] or delivered[lookup])
    check(confirmed == bool(r.get("preview")), f"{project}: client approval and use")

    preview = formal = exported = recovered = False
    if not confirmed:
        check(requests == start and dropped == [approval] and not r["completed"]
              and "no approval ID" in r["reason"], f"{project}: stop before execution")
    else:
        preview_job = ("POST", "/guided-task/previews", 202)
        formal_job = ("POST", "/guided-task/runs", 202)
        preview_poll = ("GET", "/guided-task/previews/" + r["preview"], 200)
        formal_poll = ("GET", "/guided-task/attempts/" + r["formal"], 200)
        review, export = post("export-package/preview"), post("export-package/confirm")
        expected = start + ([lookup] if mode == "lookup" else [])
        expected += [preview_job, preview_poll, formal_job, formal_poll, review, export] + jobs
        check([key for key, _ in groupby(requests)] == expected, f"{project}: request order and IDs")
        lost = [preview_job] + [preview_poll] * 7 + [formal_job] + [formal_poll] * 7 + [review]
        check(dropped == (lost if mode == "interrupted" else [approval]), f"{project}: fault injection")
        # The client records IDs only after observing completed jobs, and hashes after verification.
        preview = delivered[preview_job] == 1 and delivered[preview_poll] > 0
        formal = preview and delivered[formal_job] == 1 and delivered[formal_poll] > 0
        exported = bool(formal and delivered[review] == delivered[export] == 1 and r["completed"]
                        and r["tables"] == 6 and re.fullmatch("[0-9a-f]{64}", r["archive_sha"]))
        recovered = exported and (delivered[lookup] == 1 or dropped == lost)
        check(recovered, f"{project}: incomplete recovery evidence")

    stages = dict(bind=bound, confirm=confirmed, preview=preview, formal_baseline=formal,
                  run_id_export=exported, recovery=recovered)
    points = {k + "_points": w * int(stages[k]) for k, w in WEIGHTS.items()}
    return dict(mode=mode, trial=index, project=project, first_log_line=events[0]["line"],
                last_trial_line=events[len(requests) - 1]["line"], completed=r["completed"],
                matched_tables=r.get("tables", ""), **points, total_score=sum(points.values()))


def score_trials(web_log=None):
    trials = rows(TABLES / "S5_recovery.csv")
    projects = {t["project"] for t in trials}
    check(len(projects) == len(trials) == 12 and {(t["mode"], t["trial"]) for t in trials} ==
          {(m, i) for m in MODES for i in "1234"}, "Local trial set")
    http = extract(web_log, projects) if web_log else rows(HTTP)
    numbers = [int(e["line"]) for e in http]
    check(numbers == sorted(set(numbers)) and {e["project"] for e in http} == projects, "HTTP index")
    scores = [score(t, [e for e in http if e["project"] == t["project"]]) for t in trials]
    return http, scores


def verify(web_log=None):
    # Cross-check the weights separately against the scored online records.
    online = [r for r in rows(ONLINE / "S6_attempts.csv") if r["score"]]
    check(len(online) == 78 and all(sum(w for k, w in WEIGHTS.items() if r[k] == "True") ==
                                   int(r["score"]) for r in online), "Online stage weights")
    events, scores = score_trials(web_log)
    if web_log:
        check(events == rows(HTTP), "Server log extract")
    check([{k: str(v) for k, v in r.items()} for r in scores] == rows(SCORES), "Local trial score verification")
    for mode in MODES:
        group = [r for r in scores if r["mode"] == mode]
        avg = mean(r["total_score"] for r in group)
        print(f"Table S5 (original trial records) {mode}: {sum(r['completed'] for r in group)}/4 completed, mean {avg}/100")
    return events, scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--web-log", type=Path, help="Optional original local diagnostics/web.log")
    parser.add_argument("--output", type=Path, help="New directory for trial scores and server requests")
    args = parser.parse_args()
    events, scores = verify(args.web_log)
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
        for path, records in ((HTTP, events), (SCORES, scores)):
            with (args.output / path.name).open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(records)
