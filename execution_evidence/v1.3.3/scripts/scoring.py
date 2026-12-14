"""Scoring functions from the recorded package and group evaluations."""

import json
import math
import re


def unwrap(text):
    if not isinstance(text, str):
        raise ValueError("No visible answer.")
    text = text.strip().removeprefix("\ufeff")
    if text.startswith("```"):
        text = re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$", "", text, flags=re.I)
    result = json.loads(text)
    if not isinstance(result, dict):
        raise ValueError("Expected object.")
    return result


def check_value(actual, expected):
    if isinstance(expected, float):
        return isinstance(actual, (float, int, str)) and not isinstance(actual, bool) and math.isclose(
            float(actual), expected, rel_tol=1e-14, abs_tol=1e-24,
        )
    if isinstance(expected, int):
        return type(actual) is int and actual == expected
    if isinstance(expected, list):
        return isinstance(actual, list) and len(actual) == len(expected) and all(
            check_value(a, b) for a,b in zip(actual,expected,strict=True)
        )
    return actual == expected


def cite(e, lines):
    start, end = e.get("start"), e.get("end")
    quotation = e.get("quote")
    if (type(start) is not int or type(end) is not int or end < start or end-start > 25
        or not isinstance(quotation, str) or not quotation.strip()):
        return False
    selected = [lines.get(str(i)) for i in range(start, end+1)]
    return all(s is not None for s in selected) and quotation in "\n".join(selected)


def matching_anchor(field, expected, evidence, files):
    passages = [e["quote"] for e in evidence]
    text = "\n".join(passages)
    lines = [files[e["file"]][str(index)] for e in evidence
             for index in range(e["start"], e["end"] + 1)]
    source_context = "\n".join(lines)
    keyed_anchors = {
        "preview_participant": ('"record_id"', "preview used"),
        "filter_low_hz": ('"l_freq"', ".filter("),
        "filter_high_hz": ('"h_freq"', ".filter("),
        "short_channel_threshold_m": ('"short_channel_threshold"', "short_channels("),
        "noise_model": ('"noise_model"', "noise_model="),
        "python_version": ('"python_version"', '"python"'),
    }
    if field in keyed_anchors:
        return str(expected) in source_context and any(key in source_context for key in keyed_anchors[field])
    if field in ("sub01_channel0_beta", "group_channel0_mean"):
        return any(check_value(s, expected) for s in re.findall(r"[-+]?\d+\.\d+(?:e[-+]?\d+)?", text, re.I))
    if field == "condition_order":
        return all(s in text for s in expected)
    if field == "contrast_weights":
        compact = re.sub(r"\s+", "", text)
        return "[0,-1,0,1]" in compact or re.search(r"(?m)0,\n-1,\n0,\n1", text) is not None or (
            re.search(r"0,\s*-1,\s*0,\s*1", text) is not None
        )
    if field == "sub01_input_files":
        if all(s in text for s in expected):
            return True
        code = "\n".join(e["quote"] for e in evidence if e["file"]=="standalone_mne_nirs.py")
        observed = "\n".join(e["quote"] for e in evidence if e["file"]=="run.json")
        return all(s in code for s in ("_nirs.snirf", "_events.tsv", "_task-tapping")) and "sub-01_task-tapping" in observed
    if field == "formal_recording_count":
        matching = [e for e in evidence if e["start"]<=2<=e["end"]]
        return bool(matching) and re.search(rf"(?<![.\d]){expected}(?![.\d])", text) is not None
    return str(expected) in text


def score_field(field, row, expected, allowed, files, status):
    result = {"field":field, "expected_status":status, "status":None, "value_correct":False,
              "citations_valid":False, "evidence_supports_value":False, "verified":False}
    if not isinstance(row, dict):
        return result
    result["status"] = row.get("status")
    actual = row.get("value")
    try:
        if status=="conflict" and isinstance(actual,list):
            actual=sorted(actual)
        result["value_correct"] = check_value(actual, expected)
    except (TypeError, ValueError):
        pass
    evidence = row.get("evidence")
    if status == "missing":
        result["citations_valid"] = evidence == []
        result["evidence_supports_value"] = evidence == []
    elif isinstance(evidence,list) and evidence and all(isinstance(e,dict) for e in evidence):
        valid = [e for e in evidence if isinstance(e.get("file"),str) and e["file"] in files and cite(e,files[e["file"]])]
        result["citations_valid"] = len(valid) == len(evidence)
        good = [e for e in valid if e["file"] in allowed]
        if status == "conflict":
            result["evidence_supports_value"] = len({e["file"] for e in good}) == 2 and all(
                any(value in e["quote"] for e in good) for value in expected
            )
        else:
            result["evidence_supports_value"] = bool(good) and matching_anchor(field, expected, good, files)
    result["verified"] = (result["status"]==status and result["value_correct"] and result["citations_valid"]
                          and result["evidence_supports_value"])
    return result


def assess(case, content):
    error, by_field = None, {}
    try:
        rows = unwrap(content)["findings"]
        if not isinstance(rows,list) or any(
            not isinstance(r,dict) or not isinstance(r.get("field"),str) for r in rows
        ):
            raise ValueError("Invalid findings array.")
        by_field = {r["field"]:r for r in rows}
        if len(by_field) != len(rows):
            raise ValueError("Duplicate field IDs.")
    except (KeyError, ValueError, TypeError) as err:
        error = type(err).__name__
        by_field = {}
    scores = [score_field(k, by_field.get(k), value, allowed, case["files"], case["expected_status"])
              for k,(value,allowed) in case["reference"].items()]
    return error, scores


def parse_group(source,mapping,candidates):
    v=json.loads(re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$","",source.strip(),flags=re.I))
    if not isinstance(v,dict) or set(v)!=set(mapping):
        raise ValueError("candidate_structure")
    expected={item["id"]:set(item["cards"]) for item in candidates}
    answer={}
    for key,cid in mapping.items():
        row=v[key]
        if row["s"] not in ("A","C","I","X"):
            raise ValueError("candidate_label")
        if not isinstance(row["e"],dict) or set(row["e"])!=expected[cid]:
            raise ValueError("unlinked_evidence")
        for check in row["e"].values():
            if set(check)!=set("rcj") or any(t not in ("Y","U","N") for t in check.values()):
                raise ValueError("evidence_codes")
        if not isinstance(row["why"],str) or not row["why"].strip():
            raise ValueError("missing_reason")
        answer[cid]={field:row[field] for field in ("s","e","why")}
    return answer
