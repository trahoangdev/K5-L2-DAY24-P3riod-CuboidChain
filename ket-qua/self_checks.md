# Các phần đã tự hoàn thiện

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguyên văn nguồn và replacement_row trong audit_corrections.json. Không còn ca treo; không giả chữ ký Coach.

| Frame hậu kiểm | r0 | Bản cuối | Camera | Cờ bản cuối |
| --- | --- | --- | --- | --- |
| s02f39 | 9 | 8 | 7 | 0 |
| s05f12 | 27 | 24 | 7 | {'R_HEADING_PCA': 2, 'R_CENTER_OFFSET': 2} |

Đã mở tổng quan 7 camera + Top của hai frame và camera/Top/Side/Front cho 8 ca audit. Ảnh chỉ giữ local/. Không đổi nhãn vào snapshot; các vấn đề đã được xử lý bằng phân loại đúng ngưỡng và ghi rõ số đo nguồn.

| Cấu hình thành viên | Chi phí pp_compare trên s02f39 |
| --- | --- |
| Tra | 2.1 |
| Anh | 2.1 |
| Long | 2.1 |
| Chung | 2.1 |

Đã chạy thật Day14 pp_compare trên frame đầu L1 được chọn trước khi xem điểm; reference là 8 hộp nhóm đã khóa, không phải Gold. Tra/Anh/Chung cùng cấu hình, Long khác min_points. Cả bốn đồng hạng 2,1 trên frame này; không suy tốt nhất trên toàn lô. Nguồn/hash cấu hình trong supplemental_checks.json.

| Mốc | Tổng hộp | ≤30 m | ≤50 m |
| --- | --- | --- | --- |
| r0 | 328 | 210 | 328 |
| r1 | 311 | 206 | 308 |
| r2 | 311 | 206 | 308 |

r0: 275 Car + 51 Cyclist + 2 Pedestrian, 0 Truck/Bus; đã sửa slide. Giảm 210→206 hộp trong 30 m không đồng nghĩa bốn vật bị bỏ lọt.

Tự tính điểm cải thiện: **5.25/7**, cả bốn thành viên trong mẫu số; Tra 0→0 được 0. Phân loại đã chốt, không còn baseline chưa quyết định. Điểm chính thức vẫn do lớp chấm.

Năng suất hộp/giờ N/A vì không có tổng phút làm việc thực tế cả hai vòng; không dùng thời gian commit thay thời gian hoạt động. Công thức khi có phút là số hộp v1×60/tổng phút.

Tái lập: merge_audit_r1/r2 → audit_report → script_eval đúng vòng/lịch → long_audit_status → submission_report → build_present. scripts/supplemental_checks.py tái lập số đo từ VF và pp_compare (ảnh/reference/cấu hình tải giữ local).
