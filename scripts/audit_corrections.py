"""Apply explicit, row-exact audit errata while preserving the reviewer source logs."""

import hashlib
import json


def canonical_bytes(raw):
    """UTF-8 without BOM, LF newlines; do not alter CSV values or whitespace."""
    return raw.decode("utf-8-sig").replace("\r\n", "\n").encode("utf-8")


def row_digest(row):
    payload = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def apply_corrections(rows, path, round_number):
    if not path.exists():
        return rows, []
    ledger = json.loads(path.read_text(encoding="utf-8"))
    entries = [entry for entry in ledger["entries"]
               if entry["original_row"]["round"] == str(round_number)]
    by_digest = {}
    for entry in entries:
        digest = row_digest(entry["original_row"])
        if (digest != entry["original_row_sha256"] or digest in by_digest
                or entry["classification"] not in {"refinement", "pending_classification", "reclassified"}
                or not entry["reason"].strip()):
            raise ValueError("Audit correction is duplicate, incomplete or has a changed source row")
        if entry['classification'] == 'reclassified':
            replacement = entry.get('replacement_row', {})
            original = entry['original_row']
            if (replacement.keys() != original.keys()
                    or any(replacement[k] != original[k] for k in original if k not in {'ma_loi', 'muc', 'ghi_chu'})
                    or replacement.get('ma_loi') not in {f'E{i}' for i in range(1,9)}
                    or replacement.get('muc') not in {'nang', 'chinh', 'nhe'}
                    or not replacement.get('ghi_chu', '').strip()):
                raise ValueError('Reclassification may only change code, severity and explanatory note')
        by_digest[digest] = entry
    kept, excluded, matched = [], [], set()
    for row in rows:
        digest = row_digest(row)
        if digest in by_digest:
            if digest in matched:
                raise ValueError("Audit correction matches more than one source row")
            matched.add(digest)
            excluded.append(by_digest[digest])
            if by_digest[digest]['classification'] == 'reclassified':
                kept.append(dict(by_digest[digest]['replacement_row']))
        else:
            kept.append(row)
    if matched != by_digest.keys():
        raise ValueError("Audit correction no longer matches a source row; review before merging")
    return kept, excluded
