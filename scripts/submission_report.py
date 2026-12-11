"""Rebuild required reports using private local evidence without adding submission files."""
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.final_submission_report import generate
from scripts.submission_layout import REQUIRED, assert_layout, compact_report


def main():
    out = ROOT / 'ket-qua'
    support = ROOT / 'local/submission_support'
    if not (support / 'submission_context.json').exists():
        raise SystemExit('Report inputs are private in local/submission_support/. The submitted reports are finalized; obtain those local inputs before rebuilding.')
    assert_layout(out)
    context = json.loads((support / 'submission_context.json').read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory(prefix='day24-reports-') as temporary:
        scratch_root = Path(temporary)
        scratch = scratch_root / 'ket-qua'
        shutil.copytree(out, scratch)
        for source in support.iterdir():
            if source.is_file() and source.name not in REQUIRED:
                shutil.copy2(source, scratch / source.name)
        generate(scratch_root, context)
        for name in ['script_report.md','member_report_v0.md','member_report_v1.md','decision.md','gold_report.md']:
            text = compact_report(name, (scratch/name).read_text(encoding='utf-8'), support)
            (out/name).write_text(text, encoding='utf-8')
        for source in scratch.iterdir():
            if source.is_file() and source.name not in REQUIRED:
                shutil.copy2(source, support/source.name)
    assert_layout(out)
    print('Published only the five required reports; supplementary outputs remain in local/submission_support/.')


if __name__ == '__main__':
    main()
