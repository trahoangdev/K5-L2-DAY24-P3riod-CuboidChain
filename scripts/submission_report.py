"""Rebuild final reports from the declared group decisions and evidence.

Run merge_audit, audit_report and script_eval first. Snapshots and source audit
logs are read-only inputs. Missing Gold reference metrics remain N/A.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.final_submission_report import generate


def main():
    context = json.loads((ROOT / 'ket-qua/submission_context.json').read_text(encoding='utf-8'))
    generate(ROOT, context)


if __name__ == '__main__':
    main()
