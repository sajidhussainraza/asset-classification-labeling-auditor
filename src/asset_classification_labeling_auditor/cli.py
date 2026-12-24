"""CLI for Asset Classification Labeling Auditor."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from asset_classification_labeling_auditor.core import analyze

DEMO = json.loads('[{"asset": "Customer database", "classification": "confidential", "contains_sensitive_data": true, "owner": "Data Lead", "review_due_in_days": 90}, {"asset": "Shared drive exports", "classification": null, "contains_sensitive_data": true, "owner": "", "review_due_in_days": -30}, {"asset": "Public website content", "classification": "public", "contains_sensitive_data": false, "owner": "Marketing", "review_due_in_days": 200}, {"asset": "Payroll spreadsheet", "classification": "internal", "contains_sensitive_data": true, "owner": "HR", "review_due_in_days": 60}]')

def main(argv=None):
    ap = argparse.ArgumentParser(description="Asset Classification Labeling Auditor - Cyber Legends")
    ap.add_argument("input", nargs="?", help="JSON input file (see examples/sample.json)")
    ap.add_argument("--demo", action="store_true", help="run with built-in demo data")
    ap.add_argument("--output", help="write JSON report to this file")
    args = ap.parse_args(argv)
    data = DEMO if (args.demo or not args.input) else json.loads(Path(args.input).read_text(encoding="utf-8"))
    text = json.dumps(analyze(data), indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
