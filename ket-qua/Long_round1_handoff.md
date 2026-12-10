> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Bàn giao lượt kiểm Vòng 1 của Long · 10/12/2026

> **Cập nhật sau K2 L2:** Chung đã đẩy `r1_L2_K2.csv` (67 ID giữ nguyên) và `audit_log_r1_L2_K2_Chung.csv` (11 dòng). Audit gộp hiện 82 dòng từ 7 lượt; checkpoint vòng 1 chỉ còn thiếu `r1_L3_K2.csv` của Trà. Các mục dưới ghi lại trạng thái tại thời điểm Long bàn giao K1 L2.

## K2 L1 → Trà

Nguồn `snapshots/r1_L1_K1.csv` (75 hộp, sáu frame). Đã xem montage 7 camera + BEV cho sáu frame và sheet camera/LiDAR của **75/75 ID**, đối chiếu 10 cờ từ bảy luật. Kiểm lại bốn ca Anh sửa ở K1: `7573` Bus, `7585` Car, `7634` Car và `7648` Truck; cả bốn đều giữ được vật và ID, không thấy sửa K1 gây lỗi mới đủ cơ sở xác nhận. `7616` là Cyclist có người/xe thật ở phía sau người áo vàng trên cam06 và cụm LiDAR tại đáy đường, không xóa nhầm hộp này.

Xuất `snapshots/r1_L1_K2.csv` **75 hộp, byte giống K1** và `audit_log_r1_L1_K2_Long.csv` chỉ có header vì **0 lỗi mới được xác minh** trong lượt này. Còn 10 cờ tự động (5 PCA, 5 center offset) chủ yếu do chỉ thấy một mặt hoặc bị che; cờ không phải kết luận lỗi. Đây là lượt kiểm từ CSV + Data-VF tại máy Long, không phải bản xuất CVAT task #47 trên máy Trà.

## K1 L2 → Chung

Nguồn `snapshots/r1_L2_T.csv` 67 hộp; **66 hộp có tâm ≤50 m** được dựng sheet và rà qua sáu frame, một hộp `s04f54/9291` tâm 54,331 m nằm ngoài vùng đánh giá, giữ nguyên. `snapshots/r1_L2_K1.csv` giữ **67 ID gốc**, sửa đáy/chiều cao ở 6 ID và `occluded` ở 6 ID; một số ID có cả hai loại sửa. `audit_log_r1_L2_K1_Long.csv` có **13 dòng**: E2 ×6, E3 ×1, E8 ×6. Mỗi dòng ghi số đo hoặc vật che và Rule ID. Nguồn PL/T được đối chiếu với `r0_L2.csv`; riêng `9287` là hộp tác giả mới thêm.

| Frame / ID | Sửa có bằng chứng |
| --- | --- |
| s02f18 / 9223, 9224 | Hạ đáy SUV đen/trắng tới sát nền phía bên kia rào; đặt `occluded=1` do rào che bánh/thân dưới. |
| s03f16 / 9252 | Hạ đáy sedan đen từ −1,171 m xuống −1,52 m, giữ mặt nóc gần +0,28 m. |
| s03f16 / 9256 | Xe tải thùng hở: đáy −1,397→−1,70 m, cabin cao đến khoảng +0,3 m; `h` 1,4104→2,02 m, `z` −0,69 m. |
| s03f16 / 9287 | Cyclist qua vạch: đáy −0,772→−1,13 m, `h` 1,99 m. |
| s04f54 / 9279 | SUV xám sau sedan đỏ: đáy −1,382→−1,80 m, đặt `occluded=1`. |
| s02f18 / 9219, 9222, 9227 | Đặt `occluded=1` vì rào chắn ngang phần dưới vật. |

Đã chiếu lại sáu hình học đã sửa vào camera và ba mặt LiDAR. Bảy luật trên K1 còn **14 cờ / 66 hộp trong vùng**: R_DAY 6, R_CENTER_OFFSET 5, R_HEADING_PCA 2, R_SIZE 1. Không tự biến các cờ khó thành lỗi: `9284` Cyclist khuất sau bụi chưa đủ chứng cứ quyết định lớp/chiều dài; `9212` nằm sau bụi nên ground estimate trúng bụi; `9233` chỉ thấy phần trên ô tô sau xe Mercedes; `9244` ảnh cho thấy hộp khít van dù nền heuristic lệch; `9261`, `9289` bị che/xa. Chuyển các ca chưa rõ cho Chung/Coach khi K2. Đây là lượt kiểm cục bộ trên CSV + Data-VF, không phải xuất từ CVAT task #53 máy Anh.

## Audit Lead

`scripts/merge_audit_r1.py` đã nối nguyên văn các dòng từ 6 log thành viên vào `audit_log_r1.csv` theo lịch, kiểm header, vai, mã, trùng ID/lỗi. **71/71 dòng đủ mã, mức, ghi chú**; manifest `audit_merge_r1.json` lưu hash và số dòng từng nguồn. Còn **L2_K2 của Chung** và **L3_K2 của Trà** chưa có, vì vậy `audit_report_r1.json` và `member_report_v0.md` chỉ là số tạm tính. Ba mã trong log K1 L1 cần Anh/nhóm xác minh lại ngưỡng E2/E3, đã ghi cụ thể trong báo cáo v0; không sửa log nguồn của Anh.

Không đưa dữ liệu Data-VF, ảnh camera, BEV hay token vào Git. Hình kiểm chi tiết chỉ ở `local/` bị ignore.
