# Hồ sơ nộp · P3riod · Day 24

Đối chiếu [SUBMISSION](../SUBMISSION.md), [CHECKPOINTS](../CHECKPOINTS.md), [RULES](../RULES.md) và [RUBRIC](../RUBRIC.md). Hạn được người nộp xác nhận: **12:00 trưa 11/12/2026 (UTC+7)**. Nộp LMS bằng URL [trang chính fork Public](https://github.com/trahoangdev/K5-L2-DAY24-P3riod-CuboidChain), mỗi người nộp riêng.

## Hồ sơ bắt buộc

| Mốc | Tệp nộp |
| --- | --- |
| Nhóm / phiên | [TEAM.md](TEAM.md), [session.md](session.md) |
| Vòng 1 | [schedule.csv](schedule.csv), [guideline_v0.md](guideline_v0.md), [audit_log_r1.csv](audit_log_r1.csv) |
| Vòng 2 / QC5 | [schedule_r2.csv](schedule_r2.csv), [guideline_v1.md](guideline_v1.md), [audit_log_r2.csv](audit_log_r2.csv), [qc5.csv](qc5.csv), [qc5-frames.csv](qc5-frames.csv), [decision.md](decision.md) |
| Tổng kết | [checks.py](checks.py), [script_report.md](script_report.md), [member_report_v0.md](member_report_v0.md), [member_report_v1.md](member_report_v1.md), [cr_form.csv](cr_form.csv), [gold_report.md](gold_report.md), [present.pdf](present.pdf) |
| Snapshot | [snapshots/](snapshots/): r0 + r1 T/K1/K2 + r2 T/K1/K2 cho L1–L4, đủ 28 tệp |

Có 18 tài liệu bắt buộc và 28 snapshot. PDF có 5 slide bảng/biểu đồ; không chứa ảnh dữ liệu. Chi phí thêm/xóa trên slide 1 theo phép ghép BEV-IoU, có thể bao gồm đổi lớp/tách ghép; không đồng nhất mọi dòng xóa với hộp ma hay mọi dòng thêm với E5. `decision.md` đáp ứng lựa chọn decision.md hoặc qc5.pdf, vì vậy không cần tạo thêm qc5.pdf.

## Kết quả và giới hạn theo rubric

| Mục | Kết quả có thể kiểm tra | Giới hạn còn lại |
| --- | --- | --- |
| Guideline / CR | 7 Rule ID; 4 CR nhóm tự duyệt, changelog dẫn mã | Thẩm quyền nhóm theo lời Labcoach do người nộp truyền đạt, không giả chữ ký Coach |
| Audit | Nguồn gốc 104/7 dòng; sau đối soát 98/1; 100% mã/mức/bằng chứng | 12 tinh chỉnh tách riêng, 1 đổi E2→E3 có sổ gốc |
| Script / cổng QC | 7 luật; có tử/mẫu số và ví dụ; biên bản V2 | Precision là cận dưới theo audit; cờ không khớp audit không tự là lỗi giả |
| Cải thiện | Tự tính 5,25/7 với cả 4 thành viên | Tra 0→0 được 0; điểm chính thức do lớp chấm |
| QC5 | Nhóm RELEASE; 60 mẫu duy nhất; 16/16/12/16; 14 hộp frame khó; 5 Truck/Bus; 20 hộp xa; quét 4/4 | Frame khó do nhóm chọn; 0 lỗi/ca chờ theo nhật ký mẫu không chứng minh cả lô không lỗi |
| Gold (23 điểm rubric) | Nguồn Data-VF đã xác nhận, kiểm kê gói đã thực hiện | **Thiếu annotation độc lập nên các chỉ số so Gold N/A; chưa đủ bằng chứng chấm mục này**. Đã kiểm lại toàn bộ 2.405 tệp ZIP/giải nén và 5 JSON calibration; [bằng chứng](source_inventory.json) |
| Trình bày | present.pdf đủ 5 slide, số từ CSV/JSON | Năng suất N/A vì thiếu tổng phút thực tế |
| Quy trình | Khai báo môi trường/cách kiểm trong session.md | CVAT 2.74.1 máy Trà, kiểm CSV từ xa và T1/T2 hậu kiểm khác trình tự/điều kiện repo; không thể sửa lịch sử bằng lời khai tuân thủ |
| Nộp cá nhân / exit ticket | Link fork sẵn để nộp | Chưa có xác nhận 4 người đã nộp LMS/làm exit ticket |

Không kết luận hồ sơ đã đạt 100% nội dung/rubric chỉ từ việc đủ tệp và labkit đạt. [submission_status.md](submission_status.md) ghi trạng thái hiện hành; [group_decisions.md](group_decisions.md) ghi thẩm quyền và quyết định nhóm.

## Tệp bổ trợ được giữ để kiểm chứng

- `audit_log_r1/r2_L*_K*_*.csv`: 16 log nguồn giữ nguyên, kể cả lượt không có lỗi; `audit_merge_r*.json` ghi hash/đối soát. `audit_corrections.json` giữ nguyên dòng nguồn và quyết định phân loại; `audit_review_measurements.csv` có số đo.
- `script_eval_r*.json`, `flags_eval_r*.csv`: phép đo hiện hành; `script_eval_r*_raw.json`: mẫu số trước đối soát để tránh che thay đổi. `audit_report_r*.json`, `member_improvement.json`: bảng tính báo cáo.
- `*_r2_*qc_gate.md`: biên bản cổng QC theo lượt lúc thực hiện. Chúng ghi cả các tinh chỉnh ban đầu gắn E3; phân loại hiện hành ưu tiên audit_corrections.json và audit gộp. Các câu bàn giao trong biên bản là mốc theo lượt, không phải thiếu snapshot hiện tại.
- `rule_*_report.md`: giải thích luật và ví dụ; `L1_prelabel_report.md`, `L3_prelabel_report.md`: nguồn gốc r0/import và môi trường.
- `frame_manifest.csv`, `snapshot_inventory.csv`, `audit_status.json`, `snapshot_lock.json`, `qc5_summary.json`: phạm vi, kiểm kê và khóa. `submission_context.json`, `supplemental_checks.json`, `presentation_meta.json`: nguồn/tính toán tái lập. [self_checks.md](self_checks.md) giải thích các phép kiểm bổ sung.

Các tệp này hỗ trợ tiêu chí có bằng chứng, không phải bản nháp nộp thêm. 14 tệp slide nháp/queue/handoff/ghi chú chờ Coach cũ được chuyển ra local/ bị Git ignore. Log nguồn và 28 snapshot vẫn nguyên trạng; ảnh camera/CVAT/BEV, BIN/PCD, Gold tham chiếu và thông tin đăng nhập không nằm trong hồ sơ Public.
