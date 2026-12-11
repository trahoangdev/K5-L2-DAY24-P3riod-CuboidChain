"""Refresh submission reports from corrected audit, measurements and declared evidence.

Run the two merge scripts, audit_report.py and script_eval.py first. This script
does not change snapshots or invent Coach results. Evidence belongs in
ket-qua/submission_context.json; unresolved evidence keeps the decision on Hold.
"""

import csv
from collections import Counter
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.qc5_helper import cmd_decide, bundle_sha256
from scripts.improvement_score import group_score


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path, text):
    # Table rows must be adjacent in GFM. Keep distinct tables separated when
    # their column counts differ (error-code table followed by per-rule table).
    pattern = r"(?m)^(\|[^\n]*\|)\n(?:[ \t]*\n)+(?=(\|[^\n]*\|)$)"
    text = re.sub(pattern, lambda m: m[1] + ("\n" if m[1].count("|") == m[2].count("|") else "\n\n"), text.strip())
    path.write_text(text + "\n", encoding="utf-8")


def write_supplemental_reports(out, supplemental, measurements, score):
    comparison = supplemental['config_comparison']
    frame_table = ['| Frame | r0 | K2 vòng 2 | Camera có sẵn | Cờ trên bản cuối |',
                   '| --- | ---: | ---: | ---: | --- |']
    for item in supplemental['two_frame_recheck']:
        frame_table.append(f"| {item['frame']} | {item['r0_boxes']} | {item['r2_final_boxes']} | {item['cameras_available']} | {item['flags_on_final'] or '0'} |")
    scope_table = ['| Mốc | Tổng hộp | ≤30 m | ≤50 m |', '| --- | ---: | ---: | ---: |']
    for item in supplemental['snapshot_scope_counts']:
        scope_table.append(f"| {item['stage']} | {item['all_boxes']} | {item['boxes_le30m']} | {item['boxes_le50m']} |")
    config_table = ['| Thành viên | Chi phí sửa trên frame cố định |', '| --- | ---: |']
    for member, cost in comparison['cost_by_member'].items():
        config_table.append(f'| {member} | {cost:.1f} |')
    sources = [f"- {item['member']}: [{item['path']}](https://github.com/{item['repo']}/blob/main/{item['path']}), blob `{item['git_blob']}`."
               for item in comparison['config_sources']]
    self_text = '\n\n'.join([
        '# Các phần đã tự kiểm và hoàn thiện trước nộp',
        f"Lần kiểm bổ sung: `{supplemental['checked_at']}`. Đây là hậu kiểm từ dữ liệu VF và snapshot đã khóa; không sửa nhãn gốc, không ghi hồi tố T1/T2 trước khi gán nhãn, không ký thay thành viên hay Coach.",
        '## Kiểm bổ sung hai frame', '\n'.join(frame_table),
        'Đã mở tổng quan 7 camera + Top của từng frame, đối chiếu vị trí hộp với vật và rà cờ. s02f39 còn 8 hộp, không cờ script; s05f12 còn 24 hộp, 2 cờ PCA và 2 cờ tâm. Các cờ này thuộc nhóm một mặt/che khuất đã có biên bản, không tự đổi hướng theo PCA. Đây là kiểm bổ sung, không chứng minh mọi nhãn đúng hoặc lịch sử thử guideline cùng cả nhóm ở T1. Ảnh camera và các góc nhìn chỉ giữ trong local/.',
        '## So cấu hình thực bằng pp_compare',
        f"Dùng frame **{comparison['frame']}**, lấy theo frame đầu L1 trong schedule trước khi xem điểm. Tham chiếu là **8 hộp của r2_L1_K2.csv**, nhãn nhóm, không phải Coach Gold. Đã chạy thật CLI Day14 `scripts/pp_compare.py`; kết quả:",
        '\n'.join(config_table),
        'Tra/Anh/Chung có cấu hình JSON tương đương; Long chỉ khác min_points=10 thay cho 0. Hai cấu hình duy nhất đã được chạy qua cùng CLI và cùng frame; cấu hình chung hiện dùng đồng hạng chi phí nhỏ nhất 2,1. Không suy ra nó tốt nhất trên cả 24 frame, không sửa cấu hình hay r0 đã dùng trong buổi. Chi phí ở đây theo định nghĩa Day14 (pp_compare), tách khỏi bảng chi phí Day24 trên slide 1.',
        '\n'.join(sources),
        '## Đã tính số có thể xác minh', '\n'.join(scope_table),
        'r0 có **275 Car + 51 Cyclist + 2 Pedestrian**, 0 Truck/Bus; đã sửa câu cũ trên slide nói r0 chỉ có Car/Cyclist. Số hộp trong 30 m giảm 210→206 là thay đổi số hộp, không được gọi là 4 vật bỏ lọt khi chưa so Gold.',
        f"Điểm cải thiện tự đánh giá thận trọng: **{score['score_out_of_7']:.2f}/7**. Có đủ 4 thành viên trong mẫu số; baseline Tra thiếu căn cứ phân loại thì đóng góp 0 theo rubric, không lấy trung bình riêng ba người còn lại. Xem member_improvement.json và member_report_v1.md. Điểm chính thức vẫn do Coach chấm.",
        'Đã đo đủ 8 ca audit: h trước/sau, chênh lệch mỗi chiều, số điểm trong hộp, z98 footprint, số đo nền/nóc trích từ ghi chú nguồn và hash snapshot. Các phép tính đã hoàn thành; việc chọn tiêu chí E3 cũ hay tiêu chí CR-02 chưa duyệt được đưa riêng cho Coach. Bảng chi tiết: audit_review_measurements.csv.',
        'Năng suất gán/kiểm toàn buổi: **N/A** vì không có tổng phút làm việc thực tế của cả hai vòng. Công thức sẵn sàng là số hộp v1 × 60 / tổng phút gán và kiểm hai vòng. Không dùng khoảng cách giữa commit làm số phút hoạt động.',
        '## Tái lập bằng chứng bổ sung',
        'Dữ liệu VF, cấu hình tải từ các nguồn trên, reference một frame từ CSV khóa và ảnh so sánh nằm trong local/. Chạy `python scripts/supplemental_checks.py --data-vf "DATA_VF" --day14 "REPO_DAY14" --pp-python "PYTHON_CO_TORCH" --config-dir "local/final_completion"`, rồi `python scripts/submission_report.py`. Tệp config_<bí danh>.json và config_sources.json ở config-dir ghi đúng blob nguồn; stdout/ảnh pp_compare không được đưa vào fork.',
        'Các việc không thể tự xác nhận được tách ở coach_confirmations.md. Việc cá nhân còn lại: mỗi người nộp URL fork trên LMS trước 12:00 và làm exit ticket theo Coach; nếu có bảng thời lượng thực, người trong nhóm bổ sung số phút.'])
    write(out/'self_checks.md',self_text)

    audit_table = ['| Mã | Vòng / phần | Frame / ID | h trước → sau (m) | Chênh h so hộp sau | Sai h so số đo nguồn | Đề nghị để Coach quyết định |',
                   '| --- | --- | --- | --- | ---: | ---: | --- |']
    for item in measurements:
        proposal = 'E3 thay E2? Đáy lệch 0,287 m, chưa vượt 0,30 m' if item['correction_id']=='FIX-05' else 'Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02?'
        audit_table.append(f"| {item['correction_id']} | {item['round']} / {item['lat']} | {item['frame']} / {item['box_id']} | {float(item['h_before_m']):.4f} → {float(item['h_after_m']):.4f} | {float(item['max_dimension_change_pct']):.2f}% | {float(item['height_error_vs_source_pct']):.2f}% | {proposal} |")
    coach_text = '\n\n'.join([
        '# Những mục cần Coach xác nhận · P3riod',
        '**Chưa gửi tin cho Coach thay nhóm.** Tài liệu này gom đúng các quyết định cần người có thẩm quyền; số đo, so cấu hình và điểm tự đánh giá đã được tự hoàn thành trong self_checks.md. Nguồn Data-VF cho phần Gold đã được người nộp xác nhận, không hỏi lại nguồn.',
        '## Ba xác nhận được repo yêu cầu rõ',
        '1. **CR:** Coach duyệt ít nhất một trong CR-01..CR-04; ghi mã, người duyệt và thời điểm/phạm vi áp dụng. Hiện cả bốn đang cho_duyet trong cr_form.csv. CR-01: kiểm đầu +X; CR-02: kiểm đáy và nóc; CR-03: quét ngoài hộp; CR-04: occluded và giải trình cờ.',
        '2. **Đơn đổi yêu cầu:** xác nhận Đơn A, Đơn B hoặc miễn áp dụng. Hiện nhóm giữ 50 m và một hộp Cyclist. Nếu Đơn A áp dụng thì phạm vi 30 m và dung sai mới phải được áp dụng thật khi đo lại; nếu Đơn B thì cấu trúc Cyclist cần xử lý theo Coach, không chỉ sửa câu chữ báo cáo.',
        '3. **Frame bẫy QC5:** Coach chấp nhận bốn frame s01f25,s04f20,s05f12,s05f44 mà nhóm đã chọn hay cấp danh sách khác? Mẫu hiện có 14 hộp thuộc bốn frame này nhưng chưa tính vào hạn ngạch ≥6 khi chưa có xác nhận. Nếu đổi danh sách, lấy/kiểm bổ sung đúng mẫu rồi tính lại QC5.',
        '## Các trường hợp cần phân xử hoặc quyết định cách khắc phục',
        '**Quy trình:** lịch sử ghi kiểm CSV + VF từ xa và CVAT 2.74.1 trên máy Trà, khác RULES/README. Coach cần quyết định chấp nhận hồ sơ có khai báo ngoại lệ hay yêu cầu kiểm lại trên máy tác giả/môi trường được hỗ trợ. Việc nâng cấp sau buổi không chứng minh đã dùng đúng phiên bản trong lịch sử.',
        '**Tiêu chí audit:** theo v0, E2 phải >0,30 m, E3 phải sai chiều >15% hoặc ngoài dải lớp. Ghi chú cắt nóc có số đo nhưng CR-02 nghiêm hơn chưa có xác nhận duyệt. Xin quyết định dùng tiêu chí nào cho tám ca dưới đây; phép tính đã làm, không cần Coach tính lại.',
        '\n'.join(audit_table),
        'Cột “sai h so số đo nguồn” dùng chiều cao = top−ground từ ghi chú người kiểm; không coi đó là Gold độc lập. Chênh h giữa hai snapshot cũng không tự chứng minh sai số với vật thật. File audit_review_measurements.csv có đầy đủ nguồn và hash để mở lại đúng bản. FIX-05 có dấu hiệu đủ E3 (32,54% chênh h, 48,61% theo số đo nguồn) nhưng mã ghi ban đầu là E2; đề nghị phân xử mã thay vì tự ghi thành phê duyệt.',
        f"**Ảnh hưởng điểm:** hiện tự đánh giá **{score['score_out_of_7']:.2f}/7**, coi baseline Tra chưa đủ bằng chứng là đóng góp 0. Nếu Coach xác nhận hai E3 vòng 1 của Tra và định nghĩa so sánh phù hợp, cập nhật lại từ quyết định đó. Không tự chuyển thành 7/7.",
        '**Thời điểm T1/T2:** đã hoàn thành hậu kiểm hai frame và so bốn cấu hình bằng pp_compare trước nộp, không chứng minh đã làm ở đầu buổi. Nếu Coach chấm bắt buộc theo trình tự lịch sử, xin quyết định cách chấp nhận hoặc khắc phục phần bằng chứng bổ sung này.',
        '## Nội dung ngắn để nhóm tự gửi',
        '> Nhóm P3riod đã đủ hồ sơ và kiểm thử, đang giữ QC5 HOLD. Xin Coach xác nhận: CR nào được duyệt; đơn A/B hay miễn; bốn frame bẫy tự chọn có được tính không; cách xử lý kiểm CSV từ xa/CVAT cũ; tiêu chí E3 cho 8 ca đã có bảng số đo. Nhóm đã bổ sung kiểm hai frame và pp_compare trước nộp, không ghi hồi tố. Điểm cải thiện tự tính thận trọng là 5,25/7. Nguồn Gold Data-VF đã được xác nhận.',
        '## Sau khi có trả lời',
        'Ghi nguyên nội dung xác nhận có nguồn/thời điểm, cập nhật cr_form.csv và submission_context.json; nếu thay phạm vi/nhãn phải thực hiện thay đổi thật rồi chạy lại audit/eval/QC/PDF. Khi chưa có trả lời vẫn nộp link trước 12:00 với HOLD và ghi rõ điều còn chờ. Mỗi thành viên tự nộp LMS; exit ticket do Coach thu/chấm riêng.'])
    write(out/'coach_confirmations.md',coach_text)


def main():
    out = ROOT / "ket-qua"
    context = json.loads((out / "submission_context.json").read_text(encoding="utf-8"))
    if context.get('decision_authority', {}).get('mode') == 'group_self_decision':
        from scripts.final_submission_report import generate
        return generate(ROOT, context)
    supplemental = json.loads((out / "supplemental_checks.json").read_text(encoding="utf-8"))
    measurements = rows(out / "audit_review_measurements.csv")
    verified_tests = context.get("verification", {}).get("tests_run", 64)
    if context["gold_results"] is not None:
        raise ValueError("Gold mới cần được đối chiếu và viết báo cáo riêng trước khi refresh")
    guidance = context.get("gold_source_guidance")
    gold_guidance = ("Chưa có hướng dẫn bổ sung về nguồn nhãn Gold." if not guidance else
                    ("Người nộp đã xác nhận Labcoach chỉ định Data-VF cho phần Gold. " if guidance.get("source_confirmed") else "") +
                    "Ảnh trao đổi Labcoach do người nộp cung cấp ghi: “" + guidance["coach_reply"] + "”. "
                    f"Đã kiểm gói Data-VF.zip: {guidance['lidar_bin_files']} BIN LiDAR, "
                    f"{guidance['camera_image_files']} ảnh camera và {len(guidance['other_files'])} calib.json; "
                    "không có file annotation cuboid Gold trong gói đã kiểm. Nguồn Data-VF đã được ghi nhận theo xác nhận của người nộp; "
                    "các chỉ số F1/TP/FP/FN chỉ điền khi có kết quả đo, không tự suy từ dữ liệu cảm biến. "
                    "không coi pre-label r0 hoặc nhãn của nhóm là Gold. Không đưa ảnh hội thoại lên fork.")
    logs = {r: rows(out / f"audit_log_r{r}.csv") for r in (1, 2)}
    evals = {r: json.loads((out / f"script_eval_r{r}.json").read_text(encoding="utf-8")) for r in (1, 2)}
    corrections = json.loads((out / "audit_corrections.json").read_text(encoding="utf-8"))["entries"]
    correction_counts = Counter(entry["classification"] for entry in corrections)
    raw_counts = {r: json.loads((out / f"audit_merge_r{r}.json").read_text(encoding="utf-8"))["source_rows"] for r in (1, 2)}
    count = {r: Counter(row["ma_loi"] for row in logs[r]) for r in (1, 2)}
    traps = context["coach_trap_frames"] if context["trap_frame_evidence"] else []
    approved = set(context["coach_approved_cr_ids"])
    if approved and not context["coach_approval_evidence"]:
        raise ValueError("Không ghi CR đã duyệt khi thiếu bằng chứng Coach")
    cr = rows(out / "cr_form.csv")
    if {row["de_xuat_id"] for row in cr if row["trang_thai"] == "da_duyet"} != approved:
        raise ValueError("Trạng thái CR không khớp submission_context.json")
    scope_ok = bool(context["change_order_or_waiver"] and approved)
    capture = io.StringIO()
    with redirect_stdout(capture):
        cmd_decide(SimpleNamespace(schedule=out / "schedule_r2.csv", qc5=out / "qc5.csv",
                                  qc5_frames=out / "qc5-frames.csv", trap_frames=",".join(traps),
                                  traps_count=0, scope="yes" if scope_ok else "no", coverage="yes", logs="yes"))
    qc = json.loads(capture.getvalue())
    blockers = []
    for ok, message in [
        (bool(approved), "Chưa có bằng chứng Coach duyệt CR."),
        (bool(context["change_order_or_waiver"]), "Chưa có đơn A/B hoặc xác nhận miễn áp dụng."),
        (bool(traps), "Chưa có frame bẫy được Coach chỉ định/chấp nhận."),
        (context["remote_csv_review_accepted"] is True, "Kiểm CSV từ xa: chờ chấp nhận ngoại lệ hoặc kiểm lại trên máy tác giả."),
        (context["cvat_274_exception_accepted"] is True, "CVAT 2.74.1 ở máy Trà: chờ chấp nhận ngoại lệ hoặc xác nhận môi trường được hỗ trợ."),
    ]:
        if not ok:
            blockers.append(message)
    # A process exception cannot be treated as verified scope for delivery.
    if blockers and qc["decision"] == "Release":
        qc["decision"] = "Hold"
        qc["reason"] = "Chưa đủ xác nhận quy trình bàn giao."
    qc["evidence_blockers"] = blockers
    qc["self_selected_trap_boxes_not_counted"] = 14
    (out / "qc5_summary.json").write_text(json.dumps(qc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lock_path = out / "snapshot_lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    paths = [out / f"snapshots/r2_L{i}_K2.csv" for i in range(1, 5)]
    lock["snapshot_bundle_sha256"] = bundle_sha256(paths)
    lock["guideline_sha256"] = hashlib.sha256((out / "guideline_v1.md").read_text(encoding="utf-8-sig").encode()).hexdigest()
    # Verify the frozen source commit holds exactly the same label contents.
    for path in paths:
        name = str(path.relative_to(ROOT)).replace("\\", "/")
        frozen = subprocess.check_output(["git", "show", lock["snapshot_source_commit"] + ":" + name])
        if frozen.decode("utf-8-sig").replace("\r\n", "\n") != path.read_text(encoding="utf-8-sig"):
            raise ValueError("Snapshot khác commit đã khóa: " + name)
    lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n1, n2 = len(logs[1]), len(logs[2])
    reduction = 100 * (1 - n2 / n1)
    author = {r: Counter((row["tac_gia"], row["ma_loi"]) for row in logs[r] if row["nguon_loi"] == "T") for r in (1, 2)}
    specs = [("Tra", "L1", "E3", "Kiểm bottom & top/z98; CR-02 chờ duyệt"),
             ("Anh", "L2", "E2", "Đo nền cục bộ + cổng QC"),
             ("Long", "L3", "E2", "Kiểm đáy từng vật trên Side/Front"),
             ("Chung", "L4", "E5", "Quét 7 camera/frame + cổng QC")]
    improvement = []
    for name, part, code, action in specs:
        denominators = {r: sum(float(b["x"])**2+float(b["y"])**2<=2500 for b in rows(out/f"snapshots/r{r}_{part}_T.csv")) for r in (1,2)}
        pending = [entry['correction_id'] for entry in corrections if entry['classification']=='pending_classification'
                   and all(entry['original_row'][k]==v for k,v in {'round':'1','tac_gia':name,'ma_loi':code,'nguon_loi':'T'}.items())]
        before = None if pending else 10*author[1][name,code]/denominators[1]
        after = 10*author[2][name,code]/denominators[2]
        improvement.append({'member':name,'part':part,'metric':code,'unit':'confirmed T-source errors per 10 boxes <=50m',
                            'before':before,'target':0.0,'after':after,'before_boxes':denominators[1],'after_boxes':denominators[2],
                            'before_confirmed_errors':author[1][name,code],'after_confirmed_errors':author[2][name,code],
                            'pending_baseline_cases':pending,'action':action})
    score = group_score(improvement)
    for member, rate in zip(improvement,score['rates']):
        member['rate'] = rate
    score['members_detail'] = improvement
    score['status'] = 'conservative self-assessment; Coach awards official points'
    score['missing_baseline_policy'] = '0 contribution, retain all four members in denominator, per RUBRIC.md'
    (out/'member_improvement.json').write_text(json.dumps(score,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    e1, e2 = evals[1], evals[2]
    intro = (f"Hậu kiểm ngày 11/12/2026: log nguồn giữ nguyên {raw_counts[1]} dòng vòng 1 và {raw_counts[2]} dòng vòng 2. "
             f"Sau đối soát: **{n1} / {n2} dòng** dùng đo; **{correction_counts['refinement']} tinh chỉnh** và "
             f"**{correction_counts['pending_classification']} ca chờ phân xử** nằm trong `audit_corrections.json`. "
             "Không coi cờ script, số dòng audit hoặc việc giữ nguyên nhãn là kết quả Gold.")

    report = ["# Script report · P3riod · bản đối soát", intro,
              "## Giữ riêng phép đo trên log thô",
              "`script_eval_r1_raw.json` và `script_eval_r2_raw.json` giữ nguyên kết quả tại commit cf8de4f. "
              "R1 thô: recall 32/88 = 36,4%, precision 32/130 = 24,6%. R2 thô: 0/7 và 0/86. "
              "Số sau đối soát bên dưới dùng mẫu audit hẹp hơn; recall thay đổi vì phân xử mẫu đo, không phải script được cải thiện. "
              "Các ca chờ có thể đổi mẫu số khi Coach kết luận.",
              "## Luật và minh họa", "`checks.py` có 7 luật: R_DAY/E2, R_SIZE/E3, R_PTS/E6, R_OVERLAP/E6, R_HEADING_PCA/E1, R_CENTER_OFFSET/E7, R_GROUND_GHOST/E6. "
              "Bốn luật mới có minh họa trong `rule_overlap_report.md`, `rule_heading_pca_report.md`, `rule_center_offset_report.md`; R_GROUND_GHOST dùng ca nháp s02f02/7574 trong `local/L1_T_in_progress.csv`, không đưa vào mẫu đo chính hoặc hồ sơ Public.",
              "Cờ khớp: r1_L1_T s05f12/7634 (E7), r1_L2_K1 s03f10/9284 (E2/E3), r1_L2_T s03f16/9256 (E2). "
              "Ví dụ cờ không khớp đã được nhóm ghi nhận xem BEV: r1_L4_K1 s05f46/52019 (nền ven đường), r1_L1_T s05f12/7657 (PCA một mặt), s03f50/7601 (che khuất). "
              "Ảnh chỉ giữ local; AI hỗ trợ luật được kiểm bằng ca tự tạo và chạy lại dữ liệu VF."]
    for rd in (1, 2):
        e = evals[rd]
        report += [f"## Vòng {rd}", f"Chạy đủ 8 snapshot `_T`/`_K1` theo schedule đúng vòng. "
                   f"Recall: **{e['khop']}/{e['audit_so_duoc']} = {100*e['recall']:.1f}%**. "
                   f"Precision tối thiểu: **{e['khop']}/{e['co']} = {100*e['precision_toi_thieu']:.1f}%**. "
                   f"Ngoài mẫu: `{e['audit_ngoai_mau']}`. Mẫu đo đã loại ca trong sổ hiệu chỉnh; vì vậy không so trực tiếp với số đo cũ.",
                   "| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |", "| --- | ---: | ---: | ---: | --- | --- |"]
        for code, v in e["theo_ma_loi"].items():
            rec = f"{v['khop']}/{v['audit']} ({100*v['recall']:.1f}%)" if v["recall"] is not None else "null (0/0, không có audit)"
            prec = f"{v['khop']}/{v['co']} ({100*v['precision_toi_thieu']:.1f}%)" if v["precision_toi_thieu"] is not None else "null (0/0, không có cờ)"
            report.append(f"| {code} | {v['audit']} | {v['co']} | {v['khop']} | {rec} | {prec} |")
        report += ["", "| Luật | Cờ | Khớp | Precision tối thiểu |", "| --- | ---: | ---: | --- |"]
        for rule in ["R_DAY", "R_SIZE", "R_PTS", "R_OVERLAP", "R_HEADING_PCA", "R_CENTER_OFFSET", "R_GROUND_GHOST"]:
            v = e["theo_luat"].get(rule, {"co": 0, "khop": 0, "precision_toi_thieu": None})
            prec = f"{v['khop']}/{v['co']} ({100*v['precision_toi_thieu']:.1f}%)" if v["co"] else "null (0/0, không có cờ)"
            report.append(f"| {rule} | {v['co']} | {v['khop']} | {prec} |")
    report += ["## Giới hạn và chạy lại", "PCA không phân biệt 180°. Script không phát hiện vật chưa có hộp (E5), sai lớp E4 hoặc occluded E8. "
               "R_SIZE kiểm dải kích thước theo lớp; không đo được sai số với vật thật/Gold. Precision là cận dưới theo audit đã đối soát.",
               "Bản cuối V2 giữ 10/7/13/13 cờ ở L1/L2/L3/L4; biên bản gốc giải thích lý do giữ. Chưa coi các ngoại lệ quy trình là được Coach chấp nhận.",
               "```powershell\n$env:PYTHONUTF8 = '1'\npython scripts/merge_audit_r1.py\npython scripts/merge_audit_r2.py\n# DATA_VF: thư mục chứa sequence_01..05, giữ ngoài Git\npython scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf \"DUONG_DAN_DATA_VF\" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json\npython scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf \"DUONG_DAN_DATA_VF\" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json\npython scripts/submission_report.py\npython scripts/build_present.py --out ket-qua/present.pdf\n```"]
    write(out / "script_report.md", "\n\n".join(report))

    table = ["| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for name in ["Tra", "Anh", "Long", "Chung"]:
        vals = [author[1][name, f"E{i}"] for i in range(1, 9)]
        table.append("| " + " | ".join([name] + [str(v) for v in vals] + [str(sum(vals))]) + " |")
    # Keep original pre-round goals as dated history, not a fabricated new baseline.
    goals = ("| Thành viên | Điểm yếu/mục tiêu đã ghi trước V2 | Trạng thái hậu kiểm |\n"
             "| --- | --- | --- |\n| Tra | 2 E3/75 hộp; đích 0 E3/10 hộp | 2 ca E3 chờ phân xử; tạm tính đóng góp 0 theo mục thiếu số liệu của rubric |\n"
             "| Anh | 3 E2/66 hộp; đích 0 E2/10 hộp | Baseline 0,4545 lỗi/10 hộp |\n"
             "| Long | 3 E2/74 hộp; đích 0 E2/10 hộp | Baseline 0,4054 lỗi/10 hộp |\n"
             "| Chung | 5 E5/89 hộp; đích 0 E5/10 hộp | Baseline 0,5618 lỗi/10 hộp |")
    missed = json.loads((out / "audit_report_r1.json").read_text(encoding="utf-8"))["loi_con_ton_sau_k1"]
    misses = ["| K1 | Mã lỗi lọt tới K2 | Số lỗi |", "| --- | --- | ---: |"] + [f"| {r['k1']} | {r['ma_loi']} | {r['so_loi']} |" for r in missed]
    write(out / "member_report_v0.md", "\n\n".join(["# Điểm yếu v0 · số vòng 1 sau đối soát", intro,
          "Đủ 8/8 log và 16/16 snapshot vòng 1. Số 0 chỉ là không có dòng lỗi trong mẫu đã đối soát; không chứng minh nhãn đúng.",
          "## Lỗi nguồn T", "\n".join(table), "## Lỗi bỏ lọt theo K1", "\n".join(misses),
          "Không còn tính #52038 là K1 gây E2: độ lệch đáy 0,135 m chưa vượt 0,30 m. Thao tác tinh chỉnh và dấu vết K1/K2 vẫn giữ trong nguồn.",
          "## Điểm yếu và hành động V2", goals,
          "Hành động đã ghi: Tra kiểm bottom/top-z98 trên Side/Front; Anh kiểm nền cục bộ và cổng QC; Long đo đáy từng vật; Chung quét 7 camera/frame và cổng QC. "
          "Đây là mục tiêu nhóm ghi trong lịch sử Git trước V2; số của Tra còn chờ phân xử, không tạo lại mục tiêu để tăng điểm.",
          "## Ca cần xác minh", "Xem `audit_corrections.json` và `submission_status.md`. Các ca chờ không bị xóa khỏi log gốc, không tính như lỗi đã xác nhận."]))

    members = []
    comparison = ["| Thành viên | Chỉ số | V1 (lỗi/10 hộp) | V2 (lỗi/10 hộp) | Đóng góp tự đánh giá |", "| --- | --- | --- | --- | --- |"]
    for m in improvement:
        weak = f"{len(m['pending_baseline_cases'])} E3/75: chờ phân xử" if m['pending_baseline_cases'] else f"{m['metric']} nguồn T: {m['before_confirmed_errors']}/{m['before_boxes']} hộp"
        members.append({'name':f"{m['member']} ({m['part']})",'weak':weak,'action':m['action'],'v1':m['before'],'target':m['target'],'v2':m['after'],'rate':m['rate']})
        before_text = 'Chờ phân xử; tạm tính 0 đóng góp' if m['before'] is None else f"{m['before_confirmed_errors']}/{m['before_boxes']} × 10 = {m['before']:.4f}"
        comparison.append(f"| {m['member']} | {m['metric']} nguồn T | {before_text} | {m['after_confirmed_errors']}/{m['after_boxes']} = {m['after']:.2f} | {100*m['rate']:.0f}% |")
    v1text = "\n\n".join(["# Cải thiện v1 · sau đối soát", intro,
              f"Đủ 8/8 log mỗi vòng và 28/28 snapshot. Audit dùng đo giảm {n1}→{n2} dòng ({reduction:.1f}%). "
              "Đây là số dòng ghi nhận sau đối soát, không phải tỷ lệ lỗi toàn lô hoặc kết quả Gold.",
              "\n".join(comparison), "Cùng định nghĩa: lỗi nguồn T / 10 hộp ≤50 m ở snapshot T cùng vòng. Mức đạt = clamp((V2−V1)/(mục tiêu−V1),0,1). "
              f"**Điểm tự đánh giá thận trọng: {score['score_out_of_7']:.2f}/7** = 7 × (0 + 1 + 1 + 1) / 4. "
              "Baseline Tra chưa xác nhận nên tạm tính đóng góp 0 theo rubric thiếu số liệu, không loại người đó khỏi mẫu số. "
              "Đây không phải điểm Coach đã chấm. Nếu Coach công nhận hai E3 baseline thì tính lại theo kết luận đó; không tạo mục tiêu mới hồi tố.",
              f"Vòng 2 còn {n2} lỗi dùng đo: s03f10/#9247, E3 nguồn T, lượt K2 Long. "
              "Hộp cao 2,386→1,958 m (chênh 21,86% so với hộp sau sửa), script không cờ; đây là ca cần kiểm nóc khi dời đáy. "
              "Hai ca E3 khác nguồn T ở L2 đang chờ phân xử; mục tiêu phụ tổng lỗi của Anh chưa thể chốt từ riêng một dòng đã xác nhận.",
              "Đổi vai: Tra K1 L4→L3, K2 L3→L4; Anh K1 L1→L4, K2 L4→L1; Long K1 L2→L1, K2 L1→L2; Chung K1 L3→L2, K2 L2→L3.",
              "V2 đã có ghi chép chạy checks.py trước chuyền; bản cuối L1/L2/L3/L4 giữ 10/7/13/13 cờ có giải trình. "
              "Các ghi chép này không xác nhận Coach đã chấp thuận kiểm CSV từ xa, CVAT cũ hoặc CR. QC5 hiện HOLD; xem decision.md."])
    write(out / "member_report_v1.md", v1text)
    write(out / "slide3_Long.md", v1text)
    write(out / "slide4_Anh.md", "# Slide 4 · số đối soát\n\n" + f"R1: recall {e1['khop']}/{e1['audit_so_duoc']}; precision tối thiểu {e1['khop']}/{e1['co']}. "
          f"R2: recall {e2['khop']}/{e2['audit_so_duoc']}; precision tối thiểu {e2['khop']}/{e2['co']}.\n\n"
          "Bảng mã lỗi/luật, null và ví dụ nằm trong script_report.md. PDF được tái tạo từ presentation_meta.json và các JSON đo, không dùng số hardcode cũ.")

    decision = f"""# QC 5 · P3riod · quyết định sau đối soát

**Quyết định hiện tại: {qc['decision'].upper()}**. Không còn dùng RELEASE của memo cũ làm kết luận nghiệm thu.

Bản sửa hồ sơ ngày 11/12/2026; không ký thay QA Lead và không lùi thời gian về lượt kiểm 23:57 ngày 10/12. Kết quả quan sát trong hai CSV QC giữ nguyên; chưa có lượt kiểm bằng mắt mới.

## Bộ nhãn khóa để đối soát
- Snapshot: r2_L1_K2.csv, r2_L2_K2.csv, r2_L3_K2.csv, r2_L4_K2.csv.
- Commit chứa nguyên bộ nhãn: `{lock['snapshot_source_commit']}`; khóa này dùng cho lần đối soát hiện tại, không chứng minh đã commit trước QC gốc.
- SHA256 chuẩn UTF-8/LF: `{lock['snapshot_bundle_sha256']}`; thuật toán và hash từng file trong snapshot_lock.json.
- 311 hộp tổng; 308 hộp ≤50 m. Guideline v1 là bản nhóm đã thử, CR chưa có bằng chứng Coach duyệt. Đơn A/B chưa xác nhận.

## Quan sát đã lưu và hạn ngạch
| Mục | Giá trị | Đối chiếu |
| --- | --- | --- |
| Hộp duy nhất ≤50 m | 60 | ≥60, đạt |
| L1/L2/L3/L4 | 16/16/12/16 | ≥10 mỗi phần, đạt |
| Truck/Bus | 5 trong mẫu; 26 trong lô | Có phủ |
| Dải >30–50 m | 20 trong mẫu; 102 trong lô | Có phủ |
| Lỗi nặng/chính/nhẹ theo CSV | 0/0/0 | Theo quan sát nhóm đã ghi, chưa phải Gold |
| Lỗi chính | 0/60 = 0%; Wilson 95% 0–6,0% | Không chứng minh toàn lô không lỗi |
| Frame bẫy Coach xác nhận | {qc['qc5_html_inputs']['traps']} hộp | Chưa đủ ≥6 |
| Frame tự chọn, chưa tính hạn ngạch Coach | 14 hộp tại s01f25,s04f20,s05f12,s05f44 | Giữ dấu vết lấy mẫu seed=202624 |
| Quét E5 | 4/4 frame; 0/4 có E5 theo nhật ký | L1:s03f44, L2:s02f00, L3:s03f36, L4:s05f46 |

## Căn cứ HOLD và việc cần làm
{chr(10).join('- '+b for b in blockers)}

Tái tính bằng `python scripts/submission_report.py`; qc5_summary.json lưu đầy đủ input/decision của helper. Không đánh ambiguous_pending=yes cho hộp chỉ vì thiếu phê duyệt hành chính: ca mơ hồ về nhãn và thiếu xác nhận quy trình được ghi riêng.

Khi Coach xác nhận phạm vi/guideline và frame bẫy, kiểm lại mẫu nếu có thay đổi; cập nhật context, khóa lại đúng bộ CSV rồi mới tính lại quyết định. Nếu phát hiện lỗi nặng, thực hiện Rework theo luật QC5. Gold chưa mở không tự tạo TP/FP/FN.
"""
    write(out / "decision.md", decision)
    classes = Counter(row["class"] for p in paths for row in rows(p) if float(row["x"])**2 + float(row["y"])**2 <= 2500)
    gold_table = ["| Lớp | Hộp v1 ≤50 m | Gold / TP / FP / FN / F1 |", "| --- | ---: | --- |"] + [f"| {k} | {classes[k]} | Chờ bảng Coach |" for k in ["Car", "Truck", "Bus", "Pedestrian", "Cyclist"]]
    write(out / "gold_report.md", "\n\n".join(["# Gold report · chờ nhãn tham chiếu hoặc kết quả Coach", "**Trạng thái: chưa nhận được annotation Gold hoặc bảng kết quả đối chiếu.** Chưa hoàn thành phần 23 điểm Gold. Không lấy audit nội bộ thay Gold; không sử dụng Gold ngoài buổi.",
          "## Hướng dẫn nguồn dữ liệu đã nhận", gold_guidance,
          f"Bộ khóa: snapshot_lock.json, commit `{lock['snapshot_source_commit']}`, 308 hộp trong 50 m.", "\n".join(gold_table),
          "Chờ điền từ bảng Coach: F1 từng lớp và trọng số theo số hộp Gold; số ca yaw >90°; sai số đáy TB; sai số tương đối kích thước TB; chuyển tiếp bắt thật/gây thêm/bỏ lọt. Không điền 0 cho giá trị chưa biết.",
          "## Ba nhận xét nội bộ để chuẩn bị đối chiếu (chưa phải nhận xét Gold)",
          f"1. Sau đối soát, vòng 1 ghi {count[1]['E1']} E1, {count[1]['E2']} E2, {count[1]['E5']} E5; rủi ro thiếu vật cần kiểm độc lập ngoài hộp.",
          "2. Ca s03f10/#9247 ở V2: T nâng hộp nhưng giữ h=2,386 m; K2 sửa h=1,958 m. Đây là audit nội bộ về sửa đáy ảnh hưởng nóc; Gold mới xác nhận đúng→sai/sai→đúng.",
          "3. 11 vật E5 ở L3 chỉ được thêm tại K2 vòng 1. Cần dùng Gold để tìm ca cả chuỗi giữ nguyên mà vẫn sai; hiện chưa có ca Gold như vậy để kết luận.",
          "Đã rút kết luận cũ '1 ca K1 gây E2 #52038' vì độ lệch 0,135 m chưa vượt ngưỡng. Toàn bộ ghi chép nguồn vẫn trong audit_corrections.json và log thành viên."]))

    status_text = f"""# Trạng thái hồ sơ nộp · P3riod · 11/12/2026

**Đủ cấu trúc; chưa đủ xác nhận để nghiệm thu. QC5: HOLD.** Đây là bản sửa báo cáo, không phải xác nhận Coach đã chấm hoặc nhóm đã nộp LMS.

## Hạn nộp
**12:00 trưa 11/12/2026 (UTC+7)**, theo người nộp xác nhận trong chat: “được gia hạn vào 12h trưa nay”. Hạn này thay hạn mặc định 23:59 ngày lab. Commit 9dfd6af lúc 00:00:12 và cf8de4f lúc 00:28:17 ngày 11/12 nằm trước hạn gia hạn. Bản sửa phải có trên fork và mỗi người nộp URL trước 12:00; lịch sử Git/GitHub là bằng chứng commit/push, không thay thao tác nộp LMS.

## Đã sửa và kiểm lại
- 28/28 snapshot; không thay hình học, ID, lớp hoặc occluded trong bất kỳ snapshot nào.
- Log nguồn {raw_counts[1]} / {raw_counts[2]} dòng giữ nguyên. Audit dùng đo: {n1} / {n2}; tách {correction_counts['refinement']} tinh chỉnh và {correction_counts['pending_classification']} ca chờ theo sổ hiệu chỉnh từng dòng.
- Chạy lại script_eval hai vòng trên VF; tự tính thận trọng {score['score_out_of_7']:.2f}/7 điểm cải thiện, baseline thiếu đóng góp 0. Điểm chính thức do Coach chấm.
- Hash khóa chuẩn hóa UTF-8/LF; bản ghi commit khóa có thật, không lùi thời gian.
- Mẫu 60 hộp duy nhất và 4 frame quét giữ nguyên; 14 hộp ở frame tự chọn chưa tính vào hạn ngạch Coach.
- PDF đủ 5 slide, bảng Gold chỉ ghi giá trị chưa biết; năng suất hộp/giờ chưa tính do thiếu tổng phút thực tế hai vòng.
- Tái kiểm sáng 11/12: 18 tài liệu bắt buộc và 28 snapshot; đúng lịch/vai, 7 luật, 60 mẫu QC duy nhất; cả 3 checkpoint và {verified_tests}/{verified_tests} kiểm thử đạt. Bảng Markdown đã sửa; snapshot nháp chỉ giữ trong local/.
- Đã kiểm bổ sung 2 frame với đủ 7 camera; chạy thật pp_compare trên frame cố định, cả 4 cấu hình có chi phí 2,1. Đây là hậu kiểm, không ghi thành T1/T2 đã hoàn tất từ đầu buổi; xem self_checks.md.
- Đã đo đủ 8 ca chờ: bảng h trước/sau, sai số với số đo nguồn và hash snapshot nằm trong audit_review_measurements.csv. Yêu cầu phân xử đã gom riêng ở coach_confirmations.md.

## Xác minh hướng dẫn về Gold

{gold_guidance}

## Những quyết định cần Coach
Xem **coach_confirmations.md**: duyệt CR, đơn A/B/miễn áp dụng, frame bẫy, xử lý ngoại lệ kiểm CSV/CVAT và tiêu chí phân loại 8 ca đã có số đo. Không gộp các việc này với các phép tính đã tự hoàn thành.

## Việc từng thành viên cần tự làm
Bốn thành viên nộp URL fork Public trên LMS trước 12:00 và hoàn thành exit ticket Coach thu riêng. Nếu có số phút gán/kiểm thực tế của cả hai vòng, bổ sung để tính năng suất; hiện để N/A, không suy thời gian làm việc từ commit.

Nguồn Gold đã được người nộp xác nhận là Data-VF; phần rà soát còn thiếu ở trên tập trung vào các mục khác. Kết quả đo Gold chưa có số vẫn ghi chờ trong gold_report.md, không tạo số thay Coach.

**Nộp link fork trên LMS trước 12:00; không chờ các mục phân xử làm lỡ hạn.** HOLD là một quyết định QC hợp lệ, không đồng nghĩa thiếu file hoặc không thể gửi bài. Coach chấm nội dung theo commit cuối trước hạn; các xác nhận/bổ sung cần hoàn tất và push trước hạn nếu muốn được tính ở lần chấm này.

## Lệnh kiểm cuối
```powershell
$env:PYTHONUTF8 = '1'
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
python -m unittest discover -s tests -q
```

Labkit chỉ kiểm hình thức. Bài vẫn có thể được bàn giao với trạng thái HOLD/chờ Coach theo bằng chứng hiện có; không đổi thông số/đánh dấu duyệt để làm cho bộ kiểm báo đạt.

Các ghi chú handoff và báo cáo riêng cũ phản ánh thời điểm làm bài; số hiện hành lấy từ audit gộp sau hiệu chỉnh, script_report.md, member_report_v1.md, decision.md và tệp này.
"""
    write(out / "submission_status.md", status_text)
    write_supplemental_reports(out, supplemental, measurements, score)
    meta = {"members_improvement": members,
            "cr_summary_lines": ["• CR: 4 đề xuất, 0 có bằng chứng Coach duyệt", "• CR-01: camera +X; CR-02: kiểm đáy và nóc", "• CR-03: quét ngoài hộp; CR-04: occluded/cờ giả", "• 8 ca đã có bảng số đo; chờ Coach phân loại", f"• Tự đánh giá {score['score_out_of_7']:.2f}/7; baseline thiếu đóng góp 0"],
            "v2_qc_gate_note": "R1 log thô: 32/88 (36,4%). Recall đổi do mẫu audit, không do sửa script. Ngoại lệ quy trình chờ Coach.",
            "qc5": {"decision": qc["decision"], "boxes": 60, "minPart": 12, "traps": qc["qc5_html_inputs"]["traps"],
                    "severeBoxes": 0, "pendingBoxes": 0, "major_text": "0/60; Wilson 95%: 0–6,0% (theo CSV)", "e5_frames_text": "0/4 frame theo nhật ký", "severeE5": 0,
                    "reason": "Chờ xác nhận phạm vi/CR và frame bẫy."},
            "gold": {"weighted_f1": "Chờ bảng Coach", "class_f1_range": "Chờ F1 từng lớp", "flipped_count": "Chờ bảng Coach", "geom_err": "Chờ bảng Coach", "transitions": "Chờ so với Gold",
                     "lesson_overedit": "• V2: s03f10/#9247 (E3 nguồn T) giữ h=2,386 m khi nâng đáy.\n• K2 sửa h=1,958 m (chênh 21,86%); script không cờ.\n• Đây là số audit nội bộ; cần Gold để xác nhận chuyển tiếp.\n• Kiểm cả bottom và top/z98 khi dời hộp.",
                     "lesson_consensus": "• 11 vật E5 ở L3 được thêm tại K2 vòng 1.\n• PCA không phân biệt hướng 180°; cần camera độc lập.\n• Chưa có bằng chứng Gold cho ca cả chuỗi giữ nguyên mà sai.\n• Phần nhận xét Gold sẽ bổ sung sau bảng Coach."}}
    (out / "presentation_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Refreshed reports: audit {n1}/{n2}, QC {qc['decision']}, Coach evidence pending")


if __name__ == "__main__":
    main()
