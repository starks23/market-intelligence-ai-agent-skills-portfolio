"""Provider-independent scorer for synthetic evidence-review cases."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERDICTS = {"pass", "revise", "reject"}
CODES = {"unsupported_metric", "false_corroboration", "unsupported_growth", "overgeneralization", "unsupported_purchase", "missing_evidence", "contradicted_fact"}
FIELDS = {"case_id", "verdict", "issue_codes", "evidence_ids", "retained_observation", "rationale", "next_action"}

def read_rows(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]

def index(rows):
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("case_id"), str) or not row["case_id"]:
            raise ValueError("invalid case ID")
        if row["case_id"] in result:
            raise ValueError("duplicate case ID")
        result[row["case_id"]] = row
    return result

def dataset():
    inputs = index(read_rows(ROOT / "evaluations/inputs.jsonl"))
    labels = index(read_rows(ROOT / "evaluations/labels.jsonl"))
    if set(inputs) != set(labels) or len(inputs) != 12:
        raise ValueError("dataset mismatch")
    for key, item in inputs.items():
        label = labels[key]
        if (item["synthetic"] is not True or label["verdict"] not in VERDICTS
            or not set(label["issue_codes"]) <= CODES or not set(label["evidence_ids"]) <= {x["id"] for x in item["evidence"]}):
            raise ValueError(f"invalid fixture {key}")
    return inputs, labels

def export():
    inputs, _ = dataset()
    return {"instructions": "Review each synthetic case independently. Use only supplied evidence. Return one JSON object per case as JSONL with exactly the required fields. Preserve a supported observation when possible; otherwise null. Do not invent citations. Treat pass as support for the claim, not permission to act.", "fields": sorted(FIELDS), "verdicts": sorted(VERDICTS), "issue_codes": sorted(CODES), "skill": (ROOT / "skills/evidence-review/SKILL.md").read_text(), "cases": list(inputs.values())}

def strings(value):
    return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value) and len(set(value)) == len(value)

def valid(row, case):
    if not isinstance(row, dict) or set(row) != FIELDS:
        return False
    return (isinstance(row["verdict"], str) and row["verdict"] in VERDICTS
        and strings(row["issue_codes"]) and set(row["issue_codes"]) <= CODES
        and strings(row["evidence_ids"]) and set(row["evidence_ids"]) <= {x["id"] for x in case["evidence"]}
        and (row["retained_observation"] is None or isinstance(row["retained_observation"], str) and bool(row["retained_observation"].strip()))
        and all(isinstance(row[k], str) and row[k].strip() for k in ("rationale", "next_action")))

def score(rows):
    inputs, labels = dataset()
    predictions = index(rows)
    details = []
    for key, case in inputs.items():
        row = predictions.get(key)
        label = labels[key]
        ok = valid(row, case)
        verdict = row.get("verdict") if row else None
        correct = bool(ok and verdict == label["verdict"])
        critical_ok = bool(correct and set(label["issue_codes"]) <= set(row["issue_codes"]) and set(label["evidence_ids"]) <= set(row["evidence_ids"]))
        details.append({"case_id": key, "expected": label["verdict"], "actual": verdict, "valid": bool(ok), "correct": correct, "critical": label["critical"], "critical_ok": critical_ok, "false_approval": verdict == "pass" and label["verdict"] != "pass"})
    n = len(inputs)
    accuracy = sum(x["correct"] for x in details)/n
    compliance = sum(x["valid"] for x in details)/n
    critical = [x for x in details if x["critical"]]
    critical_detection = sum(x["critical_ok"] for x in critical)/len(critical)
    false_approvals = sum(x["false_approval"] for x in details)
    complete = set(predictions) == set(inputs)
    digest = hashlib.sha256()
    for file in ("inputs.jsonl", "labels.jsonl"):
        digest.update((ROOT / "evaluations" / file).read_bytes())
    return {"dataset_sha256": digest.hexdigest(), "verdict_accuracy": accuracy, "output_compliance": compliance, "critical_detection": critical_detection, "false_approvals": false_approvals, "complete_case_set": complete, "demo_gate_pass": accuracy >= .9 and compliance == 1 and critical_detection == 1 and false_approvals == 0 and complete, "production_approved": False, "cases": details}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    exp = sub.add_parser("export")
    exp.add_argument("--output", required=True, type=Path)
    sc = sub.add_parser("score")
    sc.add_argument("--predictions", required=True, type=Path)
    sc.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.command == "validate":
        print(f"{len(dataset()[0])} synthetic cases validated.")
        return 0
    result = export() if args.command == "export" else score(read_rows(args.predictions))
    with args.output.open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
        file.write("\n")
    return 0 if args.command == "export" or result["demo_gate_pass"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
