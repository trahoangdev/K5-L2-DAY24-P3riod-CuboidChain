"""Generate the 5-slide Day 24 presentation PDF (tables, charts, and diagrams only — no camera/CVAT/BEV images)."""

import argparse
from collections import Counter
import csv
import importlib.util
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np


ROOT = Path(__file__).resolve().parents[1]

# Brand palette matching docs/lab-day24.html
VIN_BLUE = "#2e548a"
VIN_DARK = "#1a3355"
VIN_RED = "#c83538"
LIGHT_BLUE = "#dce6f5"
SOFT_BG = "#f4f7fc"
OK_GREEN = "#2f8f5b"
AMBER = "#d98a1c"
MUTED = "#5c667a"
TEXT = "#1f2937"
LINE = "#cbd5e1"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def setup_fonts():
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
    plt.rcParams["axes.edgecolor"] = LINE
    plt.rcParams["axes.linewidth"] = 0.8


def new_slide(slide_num, title, subtitle, owner):
    fig = plt.figure(figsize=(13.333, 7.5), dpi=150, facecolor="white")
    # Header bar
    ax_bg = fig.add_axes([0, 0, 1, 1], zorder=0)
    ax_bg.set_xlim(0, 1)
    ax_bg.set_ylim(0, 1)
    ax_bg.axis("off")
    ax_bg.add_patch(FancyBboxPatch((0, 0.875), 1, 0.125, boxstyle="square,pad=0", fc=VIN_BLUE, ec="none"))
    ax_bg.add_patch(FancyBboxPatch((0, 0.867), 1, 0.008, boxstyle="square,pad=0", fc=VIN_RED, ec="none"))
    ax_bg.text(0.03, 0.948, f"SLIDE {slide_num}/5  ·  K5-L2-DAY24 · NHÓM P3RIOD", color="#cbdcf5",
               fontsize=9.5, fontweight="bold", va="center")
    ax_bg.text(0.03, 0.903, title, color="white", fontsize=19, fontweight="bold", va="center")
    ax_bg.text(0.97, 0.948, f"Phụ trách: {owner}", color="#e2ecfb", fontsize=10, ha="right", va="center")
    ax_bg.text(0.97, 0.903, subtitle, color="#dce6f5", fontsize=10, ha="right", va="center")
    # Footer
    ax_bg.plot([0.03, 0.97], [0.048, 0.048], color=LINE, lw=0.8)
    ax_bg.text(0.03, 0.024, "Lab Ngày 24 · Dây chuyền cuboid (CuboidChain) · Chỉ sử dụng bảng, biểu đồ và sơ đồ (Public repo)",
               color=MUTED, fontsize=8.5, va="center")
    ax_bg.text(0.97, 0.024, f"{slide_num} / 5", color=VIN_DARK, fontsize=9, fontweight="bold", ha="right", va="center")
    return fig, ax_bg


def draw_table(ax, headers, rows, col_widths=None, header_bg=VIN_BLUE, font_size=9.5, row_height=None):
    ax.axis("off")
    table = ax.table(
        cellText=rows,
        colLabels=headers,
        colWidths=col_widths,
        loc="center",
        cellLoc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(font_size)
    n_rows = len(rows) + 1
    scale_y = (row_height if row_height else min(2.0, 11.5 / max(n_rows, 4)))
    table.scale(1.0, scale_y)
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor(LINE)
        cell.set_linewidth(0.6)
        if r == 0:
            cell.set_facecolor(header_bg)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            is_total = (r == len(rows) and str(rows[-1][0]).startswith("Tổng"))
            cell.set_facecolor(LIGHT_BLUE if is_total else ("#ffffff" if r % 2 == 1 else SOFT_BG))
            cell.set_text_props(color=VIN_DARK if is_total else TEXT,
                                fontweight="bold" if is_total else "normal")
            if c == 0:
                cell.set_text_props(ha="left")
    return table


def compute_prelabel_costs(out_dir, prelabel_mod):
    snaps = out_dir / "snapshots"
    results = {}
    for part in ("L1", "L2", "L3", "L4"):
        r0 = snaps / f"r0_{part}.csv"
        final = snaps / f"r1_{part}_K2.csv"
        stage = "r1_K2"
        if not final.is_file():
            final = snaps / f"r1_{part}_K1.csv"
            stage = "r1_K1*"
        if not final.is_file():
            final = snaps / f"r1_{part}_T.csv"
            stage = "r1_T*"
        if not (r0.is_file() and final.is_file()):
            continue
        pred = prelabel_mod.read_snapshot(r0)
        fin = prelabel_mod.read_snapshot(final)
        frames = sorted({b["frame"] for b in fin} | {b["frame"] for b in pred})
        tot = dict(part=part, stage=stage, prelabel=0, final=0, kept=0, edited=0, deleted=0, added=0)
        for f in frames:
            p = [b for b in pred if b["frame"] == f]
            q = [b for b in fin if b["frame"] == f]
            pairs = prelabel_mod.match(p, q)
            edited = sum(prelabel_mod.is_edited(iou, a, b) for iou, a, b in pairs)
            tot["prelabel"] += len(p)
            tot["final"] += len(q)
            tot["edited"] += edited
            tot["kept"] += len(pairs) - edited
            tot["deleted"] += len(p) - len(pairs)
            tot["added"] += len(q) - len(pairs)
        tot["cost"] = round(0.3 * tot["deleted"] + tot["added"] + 0.5 * tot["edited"], 2)
        tot["saving"] = round(100 * (1 - tot["cost"] / tot["final"]), 1) if tot["final"] else 0.0
        results[part] = tot
    return results


def build_slide1(out_dir, prelabel_mod):
    costs = compute_prelabel_costs(out_dir, prelabel_mod)
    fig, ax_bg = new_slide(
        1,
        "Gói 24 frame & Hiệu quả Pre-label PointPillars",
        "So sánh r0 (PointPillars) → bản sau kiểm Vòng 1 (0,3×xóa + 1×thêm + 0,5×sửa)",
        "Tra (TV1)",
    )

    parts = [p for p in ("L1", "L2", "L3", "L4") if p in costs]
    total_pre = sum(costs[p]["prelabel"] for p in parts)
    total_fin = sum(costs[p]["final"] for p in parts)
    total_kept = sum(costs[p]["kept"] for p in parts)
    total_edit = sum(costs[p]["edited"] for p in parts)
    total_del = sum(costs[p]["deleted"] for p in parts)
    total_add = sum(costs[p]["added"] for p in parts)
    total_cost = round(sum(costs[p]["cost"] for p in parts), 1)
    total_sav = round(100 * (1 - total_cost / total_fin), 1) if total_fin else 0.0
    prelabel_classes = Counter()
    for part in parts:
        with (out_dir / "snapshots" / f"r0_{part}.csv").open(encoding="utf-8-sig", newline="") as handle:
            prelabel_classes.update(row["class"] for row in csv.DictReader(handle))
    class_summary = ", ".join(f"{prelabel_classes[name]} {name}" for name in ("Car", "Cyclist", "Pedestrian"))

    # KPI cards at top
    kpis = [
        ("Gói dữ liệu VF", "24 frame (6×4)", "SEED=202624 · 5 seq"),
        ("Pre-label r0", f"{total_pre} hộp", "1 best_config.json chung"),
        ("Sau vòng 1 (v0)", f"{total_fin} hộp", f"Giữ {total_kept} · Sửa {total_edit}"),
        ("Tiết kiệm công vẽ", f"{total_sav:.1f}%", f"Chi phí {total_cost} / {total_fin}"),
    ]
    for i, (k, v, sub) in enumerate(kpis):
        x0 = 0.03 + i * 0.24
        ax_bg.add_patch(FancyBboxPatch((x0, 0.725), 0.22, 0.115, boxstyle="round,pad=0.008",
                                       fc=SOFT_BG, ec=LINE, lw=1.0))
        ax_bg.text(x0 + 0.012, 0.812, k, color=MUTED, fontsize=9, fontweight="bold")
        ax_bg.text(x0 + 0.012, 0.772, v, color=VIN_DARK, fontsize=17, fontweight="bold")
        ax_bg.text(x0 + 0.012, 0.740, sub, color=OK_GREEN if i == 3 else MUTED, fontsize=8.5)

    # Left: Table
    ax_tbl = fig.add_axes([0.03, 0.18, 0.54, 0.49])
    headers = ["Phần", "Mốc", "r0", "Cuối", "Giữ", "Sửa", "Xóa", "Thêm", "Chi phí", "Tiết kiệm"]
    rows = []
    for p in parts:
        c = costs[p]
        rows.append([p, c["stage"], c["prelabel"], c["final"], c["kept"], c["edited"],
                     c["deleted"], c["added"], f"{c['cost']:.1f}", f"{c['saving']:.1f}%"])
    rows.append(["Tổng", "4 phần", total_pre, total_fin, total_kept, total_edit,
                 total_del, total_add, f"{total_cost:.1f}", f"{total_sav:.1f}%"])
    draw_table(ax_tbl, headers, rows, font_size=9.2, row_height=1.9)

    # Right: Stacked breakdown bar chart
    ax_ch = fig.add_axes([0.62, 0.23, 0.34, 0.44])
    x = np.arange(len(parts))
    kept = [costs[p]["kept"] for p in parts]
    edited = [costs[p]["edited"] for p in parts]
    added = [costs[p]["added"] for p in parts]
    deleted = [costs[p]["deleted"] for p in parts]
    w = 0.52
    ax_ch.bar(x, kept, w, label="Giữ nguyên (0)", color=OK_GREEN)
    ax_ch.bar(x, edited, w, bottom=kept, label="Sửa (0,5)", color=AMBER)
    ax_ch.bar(x, added, w, bottom=np.array(kept) + np.array(edited), label="Thêm mới (1,0)", color=VIN_BLUE)
    ax_ch.bar(x, [-d for d in deleted], w, label="Xóa theo ghép cặp (0,3)", color=VIN_RED, alpha=0.85)
    ax_ch.axhline(0, color=TEXT, lw=0.8)
    ax_ch.set_xticks(x)
    ax_ch.set_xticklabels([f"{p}\n({costs[p]['saving']:.0f}%)" for p in parts], fontsize=9.5, fontweight="bold")
    ax_ch.set_ylabel("Số cuboid", fontsize=9.5)
    ax_ch.set_title("Cơ cấu Accept / Edit / Add / Delete & % tiết kiệm", fontsize=10.5, fontweight="bold", color=VIN_DARK)
    ax_ch.legend(fontsize=8, loc="upper right", frameon=True)
    ax_ch.grid(axis="y", alpha=0.3)

    # Key takeaway box
    ax_bg.add_patch(FancyBboxPatch((0.03, 0.072), 0.94, 0.088, boxstyle="round,pad=0.008",
                                   fc="#eef4fc", ec=VIN_BLUE, lw=1.0))
    l1_txt = (f"Riêng L1: r0={costs['L1']['prelabel']} → cuối={costs['L1']['final']} "
              f"(giữ {costs['L1']['kept']}, sửa {costs['L1']['edited']}, xóa {costs['L1']['deleted']}, thêm {costs['L1']['added']}), "
              f"tiết kiệm {costs['L1']['saving']:.1f}%.") if "L1" in costs else ""
    ax_bg.text(0.045, 0.138, "Kết luận có số liệu:", color=VIN_DARK, fontsize=9.5, fontweight="bold")
    ax_bg.text(0.045, 0.112,
               f"• Pre-label PointPillars tiết kiệm {total_sav:.1f}% công vẽ toàn nhóm (chi phí {total_cost} so với {total_fin} vẽ tay). {l1_txt}\n"
               f"• r0 thực có {class_summary}; chưa có Truck/Bus. Phân bố này được đếm trực tiếp từ cả 4 snapshot r0.",
               color=TEXT, fontsize=8.8, va="top", linespacing=1.45)
    return fig


def build_slide2(out_dir):
    fig, ax_bg = new_slide(
        2,
        "Dây chuyền 4 người × 3 lượt & Phân vai cố định",
        "Đảo K1 ↔ K2 · Tự kiểm CSV + VF; khai báo cách làm trong hồ sơ",
        "Anh (TV2)",
    )

    # Top block diagram: V1 and V2 rings
    ax_bg.text(0.03, 0.825, "Sơ đồ chuyền tay Vòng 1 (T → K1 → K2) & Vòng 2 (đảo K1 ↔ K2 + cổng QC checks.py)",
               color=VIN_DARK, fontsize=11, fontweight="bold")
    stages = [
        ("r0 · Pre-label", "PointPillars\n4 phần × 6 frame", "#64748b"),
        ("Lượt 1 · T", "Tác giả sửa r0\nL1:Tra L2:Anh\nL3:Long L4:Chung", VIN_BLUE),
        ("Cổng QC (V2)", "ket-qua/checks.py\n7 luật bắt cờ\ntrước khi chuyền", VIN_RED),
        ("Lượt 2 · K1", "V1: Anh/Long/Chung/Tra\nV2: Long/Chung/Tra/Anh\nGhi audit (luot=2)", AMBER),
        ("Lượt 3 · K2", "V1: Long/Chung/Tra/Anh\nV2: Anh/Long/Chung/Tra\nSoi cả lỗi K1 (luot=3)", OK_GREEN),
        ("Khóa v1 → QC 5", "r2_L1..L4_K2.csv\nMẫu ≥60 hộp +\nQuét ≥4 frame E5", VIN_DARK),
    ]
    xs = np.linspace(0.03, 0.835, len(stages))
    bw, bh, y0 = 0.135, 0.21, 0.585
    for idx, (head, body, col) in enumerate(stages):
        x = xs[idx]
        ax_bg.add_patch(FancyBboxPatch((x, y0), bw, bh, boxstyle="round,pad=0.008", fc=col, ec="none"))
        ax_bg.text(x + bw / 2, y0 + bh - 0.038, head, color="white", fontsize=9.5, fontweight="bold", ha="center", va="center")
        ax_bg.text(x + bw / 2, y0 + 0.085, body, color="white", fontsize=8.0, ha="center", va="center", linespacing=1.35)
        if idx < len(stages) - 1:
            ax_bg.add_patch(FancyArrowPatch((x + bw + 0.004, y0 + bh / 2), (xs[idx + 1] - 0.004, y0 + bh / 2),
                                            arrowstyle="-|>", mutation_scale=13, color=VIN_DARK, lw=1.6))

    # Bottom-left: Role & Schedule table
    snaps = out_dir / "snapshots"
    r1_snaps = len(list(snaps.glob("r0_L*.csv"))) + len(list(snaps.glob("r1_L*.csv")))
    r2_snaps = len(list(snaps.glob("r2_L*.csv")))
    v1_boxes = 0
    for p in ("L1", "L2", "L3", "L4"):
        for cand in (snaps / f"r2_{p}_K2.csv", snaps / f"r1_{p}_K2.csv", snaps / f"r1_{p}_K1.csv", snaps / f"r1_{p}_T.csv"):
            if cand.is_file():
                with cand.open(encoding="utf-8-sig") as h:
                    v1_boxes += sum(1 for _ in csv.DictReader(h))
                break

    ax_tbl = fig.add_axes([0.03, 0.14, 0.65, 0.39])
    headers = ["TV", "Vai cố định", "T", "K1 (V1→V2)", "K2 (V1→V2)", "Sản phẩm chủ trì"]
    rows = [
        ["Tra (TV1)", "Guideline Owner", "L1", "L4 → L3", "L3 → L4", "guideline v0/v1, cr_form, rule_overlap"],
        ["Anh (TV2)", "Script Lead & ĐP", "L2", "L1 → L4", "L4 → L1", "checks.py (7 luật), script_report, labkit"],
        ["Long (TV3)", "Audit Lead", "L3", "L2 → L1", "L1 → L2", "audit_log r1/r2, member_report v0/v1, PCA"],
        ["Chung (TV4)", "QA Lead", "L4", "L3 → L2", "L2 → L3", "QC 5, gold_report, present.pdf, center_offset"],
    ]
    draw_table(ax_tbl, headers, rows, col_widths=[0.14, 0.17, 0.06, 0.13, 0.13, 0.37], font_size=8.8, row_height=2.2)

    # Bottom-right: Operational stats card
    ax_bg.add_patch(FancyBboxPatch((0.70, 0.14), 0.27, 0.39, boxstyle="round,pad=0.01",
                                   fc=SOFT_BG, ec=VIN_BLUE, lw=1.0))
    ax_bg.text(0.715, 0.495, "Chỉ số vận hành dây chuyền", color=VIN_DARK, fontsize=10.5, fontweight="bold")
    stats = [
        f"• Quy mô gói: 24 frame (4 × 6 frame)",
        f"• Snapshot hiện có: {r1_snaps}/16 V1 · {r2_snaps}/12 V2",
        f"• Tổng cuboid bản mới nhất: {v1_boxes} hộp",
        "• Trong 50 m: 308 hộp; ngoài 50 m: 3 hộp",
        "• Chưa có tổng phút thực tế của hai vòng:",
        "  chưa tính năng suất hộp/giờ.",
        "• Nối audit theo frame + ID; giữ dấu vết thêm/xóa.",
    ]
    ax_bg.text(0.715, 0.455, "\n".join(stats), color=TEXT, fontsize=8.8, va="top", linespacing=1.65)
    return fig


def build_slide3(out_dir, meta):
    fig, ax_bg = new_slide(
        3,
        "Điểm yếu → Hành động → Kết quả Vòng 2",
        "Phản hồi nghề nghiệp có số liệu · Không xếp hạng cá nhân · Đo cùng đơn vị",
        "Long (TV3)",
    )

    # Read audit_log_r1.csv if present for exact V1 T counts
    r1_log = out_dir / "audit_log_r1.csv"
    t_counts = Counter()
    total_r1_rows = 0
    if r1_log.is_file():
        with r1_log.open(encoding="utf-8-sig") as h:
            for r in csv.DictReader(h):
                total_r1_rows += 1
                if r.get("nguon_loi", "").strip() == "T":
                    t_counts[r.get("tac_gia", "").strip()] += 1

    # Read CR count
    cr_path = out_dir / "cr_form.csv"
    cr_total, cr_approved = 0, 0
    if cr_path.is_file():
        with cr_path.open(encoding="utf-8-sig") as h:
            for r in csv.DictReader(h):
                cr_total += 1
                if r.get("trang_thai", "").strip() == "da_duyet":
                    cr_approved += 1

    members = meta.get("members_improvement") or [
        {"name": "Tra (L1)", "weak": f"E3 nguồn T: {t_counts.get('Tra', 2)} lỗi / 75 hộp", "action": "Soi trần nóc/đáy trên Side+Front trước lưu", "v1": 0.27, "target": 0.0, "v2": None, "rate": None},
        {"name": "Anh (L2)", "weak": f"E2/E3 hộp mới: {t_counts.get('Anh', 3)} lỗi / 66 hộp", "action": "Kiểm đáy & kích thước vật che khuất bằng cổng QC", "v1": 0.45, "target": 0.0, "v2": None, "rate": None},
        {"name": "Long (L3)", "weak": f"E2 nguồn T: {t_counts.get('Long', 3)} lỗi / 74 hộp", "action": "Kiểm bottom=z−h/2 với nền cục bộ cho mọi hộp mới", "v1": 0.41, "target": 0.0, "v2": None, "rate": None},
        {"name": "Chung (L4)", "weak": f"E5 nguồn T: 5/21 lỗi (0,56/10 hộp)", "action": "Quét đủ 7 camera từng frame + chạy cổng QC checks.py", "v1": 0.56, "target": 0.0, "v2": None, "rate": None},
    ]

    ax_tbl = fig.add_axes([0.03, 0.43, 0.94, 0.40])
    headers = ["Thành viên", "Điểm yếu V1 (có số)", "Hành động đo được ở V2", "V1 (/10 hộp)", "Mục tiêu", "V2 (/10 hộp)", "% Đạt"]
    rows = []
    rates = []
    for m in members:
        v2_s = f"{m['v2']:.2f}" if m["v2"] is not None else "Chờ V2"
        r_s = f"{100 * m['rate']:.0f}%" if m["rate"] is not None else "Chờ phân xử"
        if m["rate"] is not None:
            rates.append(m["rate"])
        v1_s = f"{m['v1']:.2f}" if m["v1"] is not None else "Chờ phân xử"
        rows.append([m["name"], m["weak"], m["action"], v1_s, f"{m['target']:.2f}", v2_s, r_s])
    avg_rate = (sum(rates) / len(members)) if len(rates) == len(members) else None
    score_7 = round(7 * avg_rate, 2) if avg_rate is not None else None
    rows.append(["Tổng nhóm", f"Audit R1: {total_r1_rows} dòng · CR: {cr_approved}/{cr_total} nhóm chốt",
                 "Tự đánh giá: 7 × TB cả 4 thành viên", "—", "—",
                 f"{score_7:.2f}/7 (tạm)" if score_7 is not None else "Chờ phân xử",
                 f"{100 * avg_rate:.1f}%" if avg_rate is not None else "—"])
    draw_table(ax_tbl, headers, rows, col_widths=[0.11, 0.24, 0.29, 0.09, 0.09, 0.10, 0.08], font_size=8.6, row_height=2.0)

    # Bottom-left: V1 vs V2 comparison chart
    ax_ch = fig.add_axes([0.06, 0.11, 0.52, 0.27])
    names = [m["name"] for m in members]
    v1_vals = [m["v1"] if m["v1"] is not None else np.nan for m in members]
    v2_vals = [m["v2"] if m["v2"] is not None else 0.0 for m in members]
    x = np.arange(len(names))
    ax_ch.bar(x - 0.18, v1_vals, 0.34, label="Vòng 1 (lỗi / 10 hộp)", color=VIN_RED, alpha=0.85)
    ax_ch.bar(x + 0.18, v2_vals, 0.34, label="Vòng 2 (lỗi / 10 hộp)", color=OK_GREEN)
    ax_ch.set_xticks(x)
    ax_ch.set_xticklabels(names, fontsize=9, fontweight="bold")
    finite_vals = [v for v in v1_vals + v2_vals if np.isfinite(v)]
    ax_ch.set_ylim(0, max(max(finite_vals, default=1.0) * 1.35, 0.2))
    ax_ch.set_ylabel("Lỗi / 10 hộp", fontsize=8.5)
    ax_ch.set_title(meta.get('improvement_chart_title', "Lỗi đã đối soát / 10 hộp (Trà: chờ phân xử E3)"), fontsize=9.5, fontweight="bold", color=VIN_DARK)
    ax_ch.legend(fontsize=8, loc="upper right")
    ax_ch.grid(axis="y", alpha=0.3)

    # Bottom-right: CR & Guideline v1 box
    ax_bg.add_patch(FancyBboxPatch((0.62, 0.10), 0.35, 0.29, boxstyle="round,pad=0.01",
                                   fc=SOFT_BG, ec=VIN_BLUE, lw=1.0))
    ax_bg.text(0.635, 0.358, "Đề xuất đổi quy tắc (CR) & Guideline v1", color=VIN_DARK, fontsize=10, fontweight="bold")
    cr_lines = meta.get("cr_summary_lines") or [
        f"• Tổng CR đã lập: {cr_total} (đã duyệt: {cr_approved})",
        "• Chỉ áp dụng CR trạng thái da_duyet vào guideline_v1.md",
        "• Ghi rõ mọi vai đổi (K1↔K2) giữa V1 và V2",
        "• Không xếp hạng cá nhân — chỉ phản hồi thao tác",
    ]
    ax_bg.text(0.635, 0.320, "\n".join(cr_lines), color=TEXT, fontsize=8.6, va="top", linespacing=1.6)
    return fig


def build_slide4(out_dir, meta):
    fig, ax_bg = new_slide(
        4,
        "Sprint Script (7 luật checks.py) & Cổng QC Vòng 2",
        "Đo trên snapshot _T và _K1 (không đo trên _K2) · Giữ null khi mẫu số = 0 và giải thích",
        "Anh (TV2)",
    )

    eval_r1 = json.loads((ROOT / "local/submission_support/script_eval_r1.json").read_text(encoding="utf-8"))

    by_rule = eval_r1.get("theo_luat", {})
    by_code = eval_r1.get("theo_ma_loi", {})

    rule_specs = [
        ("R_DAY", "E2", "Starter (Anh)", "|bottom − ground_z| > 0,30 m"),
        ("R_SIZE", "E3", "Starter (Anh)", "l, w, h ngoài Bảng 4.3 ±15%"),
        ("R_PTS", "E6", "Starter (Anh)", "Điểm trong hộp < 5"),
        ("R_OVERLAP", "E6", "Mới #1 (Tra)", "BEV-IoU > 0,30 & giao z"),
        ("R_HEADING_PCA", "E1", "Mới #2 (Long)", "Trục PCA 2D lệch yaw > 30°"),
        ("R_CENTER_OFFSET", "E7", "Mới #3 (Chung)", "Lệch tâm view-aware > 0,35 m"),
        ("R_GROUND_GHOST", "E6", "Mới #4 (Anh)", "Điểm trên nền z>g+0,25 < 3"),
    ]

    ax_tbl = fig.add_axes([0.03, 0.24, 0.56, 0.58])
    headers = ["Luật (7 ≥ 6)", "Mã", "Tác giả", "Cờ", "Khớp", "Prec. tối thiểu"]
    rows = []
    for name, code, author, _ in rule_specs:
        st = by_rule.get(name)
        if st:
            prec = "null (0 cờ)" if st["precision_toi_thieu"] is None else f"{100 * st['precision_toi_thieu']:.1f}% ({st['khop']}/{st['co']})"
            rows.append([name, code, author, st["co"], st["khop"], prec])
        else:
            rows.append([name, code, author, "0", "0", "null (0 cờ)"])
    tot_co = eval_r1.get("co", "—")
    tot_khop = eval_r1.get("khop", "—")
    tot_rec = eval_r1.get("recall")
    tot_prec = eval_r1.get("precision_toi_thieu")
    rows.append([
        "Tổng R1", "E1–E8", "7 luật", tot_co, tot_khop,
        f"{100 * tot_prec:.1f}%" if isinstance(tot_prec, (int, float)) else "Chờ eval",
    ])
    draw_table(ax_tbl, headers, rows, col_widths=[0.24, 0.08, 0.21, 0.08, 0.09, 0.30], font_size=8.5, row_height=1.85)

    # Right: Bar chart by error code (Recall vs Min Precision)
    ax_ch = fig.add_axes([0.63, 0.37, 0.34, 0.43])
    codes = ["E1", "E2", "E3", "E6", "E7"]
    recalls = [100 * by_code[c]["recall"] if c in by_code and by_code[c].get("recall") is not None else 0 for c in codes]
    precs = [100 * by_code[c]["precision_toi_thieu"] if c in by_code and by_code[c].get("precision_toi_thieu") is not None else 0 for c in codes]
    x = np.arange(len(codes))
    ax_ch.bar(x - 0.18, recalls, 0.34, label="Recall (%)", color=VIN_BLUE)
    ax_ch.bar(x + 0.18, precs, 0.34, label="Precision tối thiểu (%)", color=AMBER)
    ax_ch.set_xticks(x)
    ax_ch.set_xticklabels(codes, fontsize=9.5, fontweight="bold")
    ax_ch.set_ylim(0, 115)
    ax_ch.set_ylabel("%", fontsize=9)
    ax_ch.set_title("Recall & Precision tối thiểu theo mã lỗi (V1)", fontsize=10, fontweight="bold", color=VIN_DARK)
    ax_ch.legend(fontsize=8, loc="upper right")
    ax_ch.grid(axis="y", alpha=0.3)

    # Bottom takeaway + V2 QC Gate summary
    ax_bg.add_patch(FancyBboxPatch((0.03, 0.068), 0.94, 0.148, boxstyle="round,pad=0.008",
                                   fc="#eef4fc", ec=VIN_BLUE, lw=1.0))
    rec_s = f"{100 * tot_rec:.1f}% ({tot_khop}/{eval_r1.get('audit_so_duoc', '?')})" if isinstance(tot_rec, (int, float)) else "chờ script_eval_r1.json"
    day = by_code.get("E2", {})
    day_s = f"{100 * day['recall']:.1f}% ({day['khop']}/{day['audit']})" if day.get("recall") is not None else "null"
    eval_r2 = json.loads((ROOT / "local/submission_support/script_eval_r2.json").read_text(encoding="utf-8"))
    v2_gate = meta.get("v2_qc_gate_note", "Cổng QC V2: mọi phần việc chạy checks.py trước khi chuyền, xử lý hoặc ghi rõ lý do cờ giả (bồn hoa/che khuất).")
    ax_bg.text(0.045, 0.193, "Nhận xét luật tốt nhất & nguyên nhân cờ nhầm / bỏ sót:", color=VIN_DARK, fontsize=9.5, fontweight="bold")
    ax_bg.text(0.045, 0.167,
               f"• Tổng R1: Recall = {rec_s}. R_DAY (E2): recall {day_s}; precision là cận dưới theo audit đã đối soát.\n"
               f"• PCA không phân biệt đầu/đuôi 180°. V2: {eval_r2['khop']}/{eval_r2['audit_so_duoc']} lỗi khớp; 12 tinh chỉnh tách riêng; không còn ca treo.\n"
               f"• {v2_gate}",
               color=TEXT, fontsize=8.4, va="top", linespacing=1.42)
    return fig


def build_slide5(out_dir, meta):
    qc_info = meta.get("qc5", {})
    status = qc_info.get("decision", "CHỜ T7 (QC 5)")
    fig, ax_bg = new_slide(
        5,
        "QC 5: Nhóm tự nghiệm thu & Đối chiếu dữ liệu",
        "Theo hướng dẫn Labcoach: tự làm · Số Gold chưa đo ghi N/A",
        "Chung (TV4 · QA Lead)",
    )

    status_color = OK_GREEN if status == "Release" else (VIN_RED if status == "Rework" else AMBER)

    # Top-left: QC 5 Decision Box
    ax_bg.add_patch(FancyBboxPatch((0.03, 0.44), 0.44, 0.39, boxstyle="round,pad=0.01",
                                   fc=SOFT_BG, ec=status_color, lw=2.0))
    ax_bg.add_patch(FancyBboxPatch((0.045, 0.745), 0.19, 0.065, boxstyle="round,pad=0.006",
                                   fc=status_color, ec="none"))
    ax_bg.text(0.14, 0.777, status.upper(), color="white", fontsize=13, fontweight="bold", ha="center", va="center")
    ax_bg.text(0.25, 0.777, "Quyết định QC 5 (v1)", color=VIN_DARK, fontsize=11, fontweight="bold", va="center")

    qc_lines = [
        f"• Mẫu cuboid ≤50 m: {qc_info.get('boxes', '≥60')} hộp (min/phần: {qc_info.get('minPart', '≥10')}, bẫy: {qc_info.get('traps', '≥6')})",
        f"• Lỗi nặng mẫu hộp: {qc_info.get('severeBoxes', '0')}  |  Chờ phân xử: {qc_info.get('pendingBoxes', '0')}",
        f"• Lỗi chính mẫu hộp: {qc_info.get('major_text', 'k/N (x%, Wilson 95%: lo–hi%)')}",
        f"• Quét frame E5: {qc_info.get('e5_frames_text', 'e5/scanned frame')} (E5 nặng ≤30 m: {qc_info.get('severeE5', '0')})",
        f"• Căn cứ: {qc_info.get('reason', 'Cập nhật trực tiếp từ docs/qc5.html & qc5_helper.py')}",
    ]
    ax_bg.text(0.045, 0.71, "\n".join(qc_lines), color=TEXT, fontsize=8.8, va="top", linespacing=1.65)

    # Top-right: Gold Benchmark Table
    gold = meta.get("gold", {})
    ax_tbl = fig.add_axes([0.50, 0.44, 0.47, 0.39])
    headers = ["Chỉ số Gold ẩn (bộ v1)", "Kết quả nhóm", "Mốc Rubric"]
    rows = [
        ["Weighted F1 (BEV-IoU ≥ 0,50)", gold.get("weighted_f1", "Chờ Coach mở Gold"), "≥ 0,85 (15/15đ)"],
        ["F1 lớp cao nhất / thấp nhất", gold.get("class_f1_range", "Chờ bảng Coach"), "5 lớp VF"],
        ["Ca ngược đầu (yaw > 90°)", gold.get("flipped_count", "Chờ bảng Coach"), "0 ca = 4đ"],
        ["Sai số đáy TB / kích thước TB", gold.get("geom_err", "Chờ bảng Coach"), "≤0,20m & ≤15% (4đ)"],
        ["Chuyển tiếp bắt thật / gây thêm", gold.get("transitions", "Chờ bảng Coach"), "Phân tích K1/K2"],
    ]
    draw_table(ax_tbl, headers, rows, col_widths=[0.42, 0.31, 0.27], font_size=8.6, row_height=2.0)

    # Bottom: Two key lessons
    ax_bg.add_patch(FancyBboxPatch((0.03, 0.085), 0.455, 0.31, boxstyle="round,pad=0.01",
                                   fc="#fff6f6", ec=VIN_RED, lw=1.2))
    ax_bg.text(0.045, 0.362, "Audit nội bộ · Kiểm nóc sau khi dời đáy", color=VIN_RED, fontsize=10, fontweight="bold")
    ax_bg.text(0.045, 0.325,
               gold.get("lesson_overedit",
                        "• Dẫn chứng có số từ bảng chuyển tiếp Gold / audit K1→K2\n"
                        "  (VD: 1 ca K1 tạo lỗi đáy ID 52038 ở L4 đã bị K2 Anh bắt lại).\n"
                        "• Phòng tránh: chỉ chỉnh đáy/tâm khi đối chiếu đủ Side view\n"
                        "  + ảnh camera, không sửa mù theo 1 cờ script đơn lẻ."),
               color=TEXT, fontsize=8.7, va="top", linespacing=1.55)

    ax_bg.add_patch(FancyBboxPatch((0.515, 0.085), 0.455, 0.31, boxstyle="round,pad=0.01",
                                   fc="#eef4fc", ec=VIN_BLUE, lw=1.2))
    ax_bg.text(0.53, 0.362, "Audit nội bộ · Lỗi lọt tới K2", color=VIN_DARK, fontsize=10, fontweight="bold")
    ax_bg.text(0.53, 0.325,
               gold.get("lesson_consensus",
                        "• Khi cả T và K1 cùng tin pre-label r0, lỗi lặp lại đi lọt không có\n"
                        "  dòng audit (VD: 3 ca ngược đầu 180° ở L2 chỉ phát hiện ở K2).\n"
                        "• Bài học cho Ngày 25: cần kiểm chéo độc lập kèm camera đầu/đuôi\n"
                        "  thay vì chỉ dựa vào nhật ký đồng thuận của dây chuyền."),
               color=TEXT, fontsize=8.7, va="top", linespacing=1.55)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ket-qua", type=Path, default=ROOT / "ket-qua")
    parser.add_argument("--meta", type=Path, help="Optional JSON overrides for V2/QC5/Gold numbers")
    parser.add_argument("--out", type=Path, default=ROOT / "local" / "present_draft.pdf")
    parser.add_argument("--preview-dir", type=Path, help="Optional folder to also save slide PNG previews (local only)")
    args = parser.parse_args()

    setup_fonts()
    prelabel_mod = load_module("day24_prelabel", ROOT / "scripts" / "prelabel.py")
    meta_path = args.meta or ROOT / "local/submission_support/presentation_meta.json"
    if not meta_path.is_file():
        raise SystemExit("PDF inputs are private in local/submission_support/; obtain them before rebuilding the finalized PDF.")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))

    builders = [
        lambda: build_slide1(args.ket_qua, prelabel_mod),
        lambda: build_slide2(args.ket_qua),
        lambda: build_slide3(args.ket_qua, meta),
        lambda: build_slide4(args.ket_qua, meta),
        lambda: build_slide5(args.ket_qua, meta),
    ]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.preview_dir:
        args.preview_dir.mkdir(parents=True, exist_ok=True)

    with PdfPages(args.out) as pdf:
        for idx, fn in enumerate(builders, 1):
            fig = fn()
            pdf.savefig(fig, dpi=150)
            if args.preview_dir:
                fig.savefig(args.preview_dir / f"slide_{idx}.png", dpi=120)
            plt.close(fig)

    print(f"Generated 5 slides -> {args.out}")


if __name__ == "__main__":
    main()
