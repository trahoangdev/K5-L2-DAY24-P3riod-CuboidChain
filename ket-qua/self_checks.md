# Các phần đã tự kiểm và hoàn thiện trước nộp

Lần kiểm bổ sung: `2026-12-11T08:00:24.747218+07:00`. Đây là hậu kiểm từ dữ liệu VF và snapshot đã khóa; không sửa nhãn gốc, không ghi hồi tố T1/T2 trước khi gán nhãn, không ký thay thành viên hay Coach.

## Kiểm bổ sung hai frame

| Frame | r0 | K2 vòng 2 | Camera có sẵn | Cờ trên bản cuối |
| --- | ---: | ---: | ---: | --- |
| s02f39 | 9 | 8 | 7 | 0 |
| s05f12 | 27 | 24 | 7 | {'R_HEADING_PCA': 2, 'R_CENTER_OFFSET': 2} |

Đã mở tổng quan 7 camera + Top của từng frame, đối chiếu vị trí hộp với vật và rà cờ. s02f39 còn 8 hộp, không cờ script; s05f12 còn 24 hộp, 2 cờ PCA và 2 cờ tâm. Các cờ này thuộc nhóm một mặt/che khuất đã có biên bản, không tự đổi hướng theo PCA. Đây là kiểm bổ sung, không chứng minh mọi nhãn đúng hoặc lịch sử thử guideline cùng cả nhóm ở T1. Ảnh camera và các góc nhìn chỉ giữ trong local/.

## So cấu hình thực bằng pp_compare

Dùng frame **s02f39**, lấy theo frame đầu L1 trong schedule trước khi xem điểm. Tham chiếu là **8 hộp của r2_L1_K2.csv**, nhãn nhóm, không phải Coach Gold. Đã chạy thật CLI Day14 `scripts/pp_compare.py`; kết quả:

| Thành viên | Chi phí sửa trên frame cố định |
| --- | ---: |
| Tra | 2.1 |
| Anh | 2.1 |
| Long | 2.1 |
| Chung | 2.1 |

Tra/Anh/Chung có cấu hình JSON tương đương; Long chỉ khác min_points=10 thay cho 0. Hai cấu hình duy nhất đã được chạy qua cùng CLI và cùng frame; cấu hình chung hiện dùng đồng hạng chi phí nhỏ nhất 2,1. Không suy ra nó tốt nhất trên cả 24 frame, không sửa cấu hình hay r0 đã dùng trong buổi. Chi phí ở đây theo định nghĩa Day14 (pp_compare), tách khỏi bảng chi phí Day24 trên slide 1.

- Anh: [d14_2A202603286/best_config.json](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json), blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`.
- Long: [d14_2A202604066/best_config.json](https://github.com/superuj-coder/K5-L2-Day14-DoTuanLong-2A202604066-PointPillars-Prelabel/blob/main/d14_2A202604066/best_config.json), blob `fae4f05caa101471bcc6015ee213f10227dbe243`.
- Chung: [d14_2A202604039/best_config.json](https://github.com/qchung2124/K5-L23-Day14-HoangQuocChung-2A202604039-PointPillars-Prelabel/blob/main/d14_2A202604039/best_config.json), blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`.
- Tra: [d14_2A202603342/best_config.json](https://github.com/trahoangdev/K5-L23-Day14-HoangTrongTra-2A202603342-PointPillarsPrelabel/blob/main/d14_2A202603342/best_config.json), blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`.

## Đã tính số có thể xác minh

| Mốc | Tổng hộp | ≤30 m | ≤50 m |
| --- | ---: | ---: | ---: |
| r0 | 328 | 210 | 328 |
| r1 | 311 | 206 | 308 |
| r2 | 311 | 206 | 308 |

r0 có **275 Car + 51 Cyclist + 2 Pedestrian**, 0 Truck/Bus; đã sửa câu cũ trên slide nói r0 chỉ có Car/Cyclist. Số hộp trong 30 m giảm 210→206 là thay đổi số hộp, không được gọi là 4 vật bỏ lọt khi chưa so Gold.

Điểm cải thiện tự đánh giá thận trọng: **5.25/7**. Có đủ 4 thành viên trong mẫu số; baseline Tra thiếu căn cứ phân loại thì đóng góp 0 theo rubric, không lấy trung bình riêng ba người còn lại. Xem member_improvement.json và member_report_v1.md. Điểm chính thức vẫn do Coach chấm.

Đã đo đủ 8 ca audit: h trước/sau, chênh lệch mỗi chiều, số điểm trong hộp, z98 footprint, số đo nền/nóc trích từ ghi chú nguồn và hash snapshot. Các phép tính đã hoàn thành; việc chọn tiêu chí E3 cũ hay tiêu chí CR-02 chưa duyệt được đưa riêng cho Coach. Bảng chi tiết: audit_review_measurements.csv.

Năng suất gán/kiểm toàn buổi: **N/A** vì không có tổng phút làm việc thực tế của cả hai vòng. Công thức sẵn sàng là số hộp v1 × 60 / tổng phút gán và kiểm hai vòng. Không dùng khoảng cách giữa commit làm số phút hoạt động.

## Tái lập bằng chứng bổ sung

Dữ liệu VF, cấu hình tải từ các nguồn trên, reference một frame từ CSV khóa và ảnh so sánh nằm trong local/. Chạy `python scripts/supplemental_checks.py --data-vf "DATA_VF" --day14 "REPO_DAY14" --pp-python "PYTHON_CO_TORCH" --config-dir "local/final_completion"`, rồi `python scripts/submission_report.py`. Tệp config_<bí danh>.json và config_sources.json ở config-dir ghi đúng blob nguồn; stdout/ảnh pp_compare không được đưa vào fork.

Các việc không thể tự xác nhận được tách ở coach_confirmations.md. Việc cá nhân còn lại: mỗi người nộp URL fork trên LMS trước 12:00 và làm exit ticket theo Coach; nếu có bảng thời lượng thực, người trong nhóm bổ sung số phút.
