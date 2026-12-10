"""Select reproducible Day 24 parts from a BTC Data-VF ZIP without extracting it.

Use only when BTC permits the group to select its own frames. Each part has one
frame from each of five sequences plus one extra; parts never share a frame.
This chooses frames only, not labels, Gold, or the difficult frames for QC5.
"""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import random
import re
import zipfile


def file_sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def select(archive, seed, members):
    sequences = {}
    for entry in archive.infolist():
        match = re.fullmatch(r"(?:.*/)?sequence_(\d{2})/lidar/([^/]+\.bin)", entry.filename)
        if match is None:
            continue
        if entry.file_size == 0 or entry.file_size % 16:
            raise ValueError(f"BIN không hợp lệ: {entry.filename}")
        sequences.setdefault(match[1], []).append(entry.filename)
    if set(sequences) != {f"{i:02d}" for i in range(1, 6)}:
        raise ValueError("Cần đúng năm sequence_01…sequence_05 trong ZIP")
    for seq, paths in sequences.items():
        paths.sort(key=lambda path: PurePosixPath(path).name)
        if len(paths) > 100 or len(paths) != len(set(paths)):
            raise ValueError(f"sequence_{seq}: tên BIN trùng hoặc chỉ số vượt dạng sSSfII")
        if len(paths) < members + 1:
            raise ValueError(f"sequence_{seq}: không đủ frame để chia phần việc")

    rng = random.Random(seed)
    ordered = sorted(sequences)
    extra_sequences = rng.sample(ordered, members)
    pools = {seq: rng.sample(range(len(sequences[seq])), members + int(seq in extra_sequences))
             for seq in ordered}
    manifest = []
    for part in range(members):
        selected = [(seq, pools[seq][part]) for seq in ordered]
        extra = extra_sequences[part]
        selected.append((extra, pools[extra][members]))
        rng.shuffle(selected)
        for seq, index in selected:
            path = sequences[seq][index]
            info = archive.getinfo(path)
            manifest.append({"lat": f"L{part + 1}", "frame": f"s{seq}f{index:02d}",
                             "sequence": f"sequence_{seq}", "bin_file": PurePosixPath(path).name,
                             "zip_path": path, "bin_size": info.file_size,
                             "bin_crc32": f"{info.CRC:08x}"})
    return manifest, {seq: len(paths) for seq, paths in sorted(sequences.items())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--members", type=int, choices=(3, 4, 5), default=4)
    parser.add_argument("--out", type=Path, default=Path("local/frames.txt"))
    parser.add_argument("--manifest", type=Path, default=Path("ket-qua/frame_manifest.csv"))
    args = parser.parse_args()
    if args.out.resolve() == args.manifest.resolve():
        parser.error("Danh sách frame và manifest phải là hai tệp khác nhau")
    if args.out.exists() or args.manifest.exists():
        parser.error("Tệp đích đã tồn tại; không ghi đè bộ frame đã chốt")
    try:
        with zipfile.ZipFile(args.archive) as archive:
            rows, counts = select(archive, args.seed, args.members)
        frame_text = "".join(row["frame"] + "\n" for row in rows)
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        archive_hash = file_sha256(args.archive)
        for output, value in ((args.out, frame_text), (args.manifest, buffer.getvalue())):
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("x", encoding="utf-8", newline="") as target:
                target.write(value)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps({"seed": args.seed, "members": args.members, "frames": len(rows),
                      "source_bin_counts": counts, "archive_sha256": archive_hash,
                      "frames_sha256": hashlib.sha256(frame_text.encode("utf-8")).hexdigest(),
                      "parts": {f"L{i + 1}": [r["frame"] for r in rows if r["lat"] == f"L{i + 1}"]
                                for i in range(args.members)}}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
