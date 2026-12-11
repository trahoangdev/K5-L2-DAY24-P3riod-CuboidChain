"""Inventory snapshots and audit evidence without treating missing work as zero errors.

Run from the Day 24 repository: python scripts/long_audit_status.py
This is a structural check; it never certifies visual review or label quality.
"""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from labkit.__main__ import load_schedule, read_csv, SNAPSHOT_FIELDS, template_fields

CLASSES = {"Car", "Truck", "Bus", "Pedestrian", "Cyclist"}
INVENTORY_FIELDS = ("file", "round", "lat", "role", "member", "status", "cuboids",
                    "frames_with_boxes", "frames_without_boxes", "sha256", "issues")


def snapshot_status(path, assignment, round_number, role):
    frames = set(assignment["frames"].split())
    result = dict(file=path.name, round=round_number, lat=assignment["lat"], role=role,
                  member=assignment["T" if role == "r0" else role], status="missing",
                  cuboids=None, frames_with_boxes="", frames_without_boxes=" ".join(sorted(frames)),
                  sha256="", issues="")
    if not path.is_file():
        return result
    result["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    try:
        rows = list(read_csv(path, SNAPSHOT_FIELDS))
        seen, observed = set(), set()
        for row in rows:
            key = row["frame"], row["id"]
            numbers = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (row["frame"] not in frames or not row["id"].strip() or key in seen
                    or row["class"] not in CLASSES or row["occluded"] not in {"0", "1"}
                    or not all(map(math.isfinite, numbers.values()))
                    or min(numbers[k] for k in ("l", "w", "h")) <= 0):
                raise ValueError("frame/ID/lớp/hình học/occluded không hợp lệ hoặc trùng ID")
            seen.add(key)
            observed.add(row["frame"])
        result.update(status="valid_structure" if rows else "empty_unverified", cuboids=len(rows),
                      frames_with_boxes=" ".join(sorted(observed)),
                      frames_without_boxes=" ".join(sorted(frames - observed)))
    except (OSError, ValueError, csv.Error) as exc:
        result.update(status="invalid", issues=str(exc))
    return result


def audit_status(path, assignments, round_number):
    result = dict(file=path.name, rows=0, complete_rows=0, completeness=None,
                  meets_90_percent=None, status="missing", issues=[])
    try:
        fields = template_fields(f"templates/audit_log_r{round_number}.csv")
        rows = list(read_csv(path, fields))
    except FileNotFoundError:
        return result
    except (OSError, ValueError, csv.Error) as exc:
        result.update(status="invalid", issues=[str(exc)])
        return result
    result["rows"] = len(rows)
    for line, row in enumerate(rows, start=2):
        if all(row[k].strip() for k in ("ma_loi", "muc", "ghi_chu")):
            result["complete_rows"] += 1
        assignment = assignments.get(row["lat"])
        role = {"2": "K1", "3": "K2"}.get(row["luot"])
        valid = (assignment is not None and role is not None
                 and row["round"] == str(round_number)
                 and row["frame"] in assignment["frames"].split()
                 and row["nguoi_kiem"] == assignment[role]
                 and row["tac_gia"] == assignment["T"]
                 and row["class"] in CLASSES
                 and row["ma_loi"] in {f"E{i}" for i in range(1, 9)}
                 and row["muc"] in {"nang", "chinh", "nhe"}
                 and row["da_sua"] in {"co", "khong"}
                 and row["nguon_loi"] in {"T", "K1", "PL"}
                 and (row["nguon_loi"] != "K1" or row["luot"] == "3")
                 and (row["box_id"].strip() or row["ma_loi"] == "E5"))
        if round_number == 2:
            valid = valid and row["co_bi_script_co"] in {"co", "khong"}
        if not valid:
            result["issues"].append(f"dòng {line}: sai lịch/vai/mã lỗi/giá trị hoặc thiếu ID")
    if rows:
        ratio = result["complete_rows"] / len(rows)
        result.update(completeness=ratio, meets_90_percent=ratio >= 0.9,
                      status="invalid" if result["issues"] else "recorded_unverified")
    else:
        result["status"] = "empty_unverified"
    return result


def build_status(out_dir):
    first = load_schedule(out_dir / "schedule.csv")
    second = load_schedule(out_dir / "schedule_r2.csv")
    if first.keys() != second.keys():
        raise ValueError("Phần việc hai lịch không khớp")
    for part, row in first.items():
        other = second[part]
        if (row["T"] != other["T"] or row["frames"].split() != other["frames"].split()
                or (row["K1"], row["K2"]) != (other["K2"], other["K1"])):
            raise ValueError(f"{part}: vòng 2 phải giữ T/frame và đảo K1/K2")
    inventory = []
    for part, assignment in sorted(first.items()):
        for round_number, role, name in [
            (0, "r0", f"r0_{part}.csv"),
            *((1, role, f"r1_{part}_{role}.csv") for role in ("T", "K1", "K2")),
            *((2, role, f"r2_{part}_{role}.csv") for role in ("T", "K1", "K2")),
        ]:
            assignment = (second if round_number == 2 else first)[part]
            inventory.append(snapshot_status(out_dir / "snapshots" / name, assignment, round_number, role))
    summary = dict(
        scope="local_checkout_only",
        note="Cấu trúc hợp lệ không xác nhận đã kiểm bằng mắt; file thiếu/rỗng không phải 0 lỗi. "
             "Frame không có dòng hộp cần đối chiếu task/meta và quét E5.",
        expected_snapshots=len(inventory),
        present_snapshots=sum(row["status"] != "missing" for row in inventory),
        valid_nonempty_snapshots=sum(row["status"] == "valid_structure" for row in inventory),
        missing_snapshots=[row["file"] for row in inventory if row["status"] == "missing"],
        audit_round_1=audit_status(out_dir / "audit_log_r1.csv", first, 1),
        audit_round_2=audit_status(out_dir / "audit_log_r2.csv", second, 2),
    )
    return inventory, summary


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "ket-qua")
    parser.add_argument("--report-dir", type=Path, default=ROOT / "local/submission_support")
    args = parser.parse_args()
    args.report_dir.mkdir(parents=True, exist_ok=True)
    try:
        inventory, summary = build_status(args.out_dir)
        with (args.report_dir / "snapshot_inventory.csv").open("w", encoding="utf-8", newline="") as out:
            writer = csv.DictWriter(out, INVENTORY_FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(inventory)
        (args.report_dir / "audit_status.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
    print(f"Snapshot cục bộ: {summary['present_snapshots']}/{summary['expected_snapshots']}; "
          "đã ghi snapshot_inventory.csv và audit_status.json")


if __name__ == "__main__":
    main()
