# Guideline v0 · P3riod · Day 24

Bản rút gọn khi đối soát 11/12/2026; giữ ngưỡng gốc, không thay quy tắc hồi tố. Bản gốc: commit cf8de4f. Phạm vi vòng 1: 24 frame trong schedule.csv; Shape, 5 lớp Car/Truck/Bus/Pedestrian/Cyclist; tâm hộp sqrt(x²+y²) ≤50 m. Mét; yaw rad từ +x ngược kim đồng hồ; x trái, y sau, z lên.

| Rule ID | Tiêu chí đo và thao tác |
| --- | --- |
| R-P3RIOD-01 | occluded=1 khi bị vật khác che một phần; 0 khi không che. Ghi dấu hiệu vật che; ít điểm không tự chứng minh che khuất. Bao phần khuất suy luận được. |
| R-P3RIOD-02 | Thấy khoảng 15–20% thể tích thì vẽ; ít hơn cần camera/hình dạng đủ cơ sở. Hộp <5 điểm phải soi lại, không tự xóa. Không đủ bằng chứng: ghi vị trí, hỏi Coach. |
| R-P3RIOD-03 | +X theo đầu xe/hướng đi. d là góc lệch nhỏ nhất trong [0°,180°]: ≤30° đạt; (30°,90°] E1 chính; >90° E1 nặng. Xác minh bằng camera. |
| R-P3RIOD-04 | bottom=z−h/2; abs(bottom−ground_z)≤0,30 m. Nền phải được xác minh cục bộ; không tự lấy z=0. Chiều cao đúng thì dời cả hộp. |
| R-P3RIOD-05 | Car: xe chở người, SUV/minivan/van người. Truck: bán tải, van hàng, xe tải; rơ-moóc Truck riêng. Bus: buýt/khách/minibus. Ghi dấu hiệu cấu tạo khi phân van/bán tải. Cyclist bao xe+người; người dắt xe là Pedestrian; xe hai bánh không người không vẽ. |
| R-P3RIOD-06 | 6 mặt ôm vật, gồm gương/phần chìa/khuất suy luận được; l/w/h dương hữu hạn. Một chiều sai >15% so với vật hoặc ngoài dải Bảng 4.3: E3. Tâm lệch rõ, thường >0,30 m: soi E7. Kiểm Top/Side/Front + camera. |
| R-P3RIOD-07 | Quét vùng ngoài hộp ≤50 m để tìm E5; ≤30 m nặng, (30,50] m chính. Xóa hộp ma sau xác minh; hộp chồng phải kiểm có cùng vật. |

Mã/mức: E1 theo Rule 03; E2 sai đáy >0,30 m (chính); E3 theo Rule 06 (chính); E4 sai lớp (Pedestrian↔Cyclist nặng, còn lại chính); E5 theo Rule 07; E6 hộp ma (chính); E7 lệch tâm (chính; khi so Gold, cặp ghép có BEV-IoU [0,50;0,70)); E8 sai occluded (nhẹ). CSV dùng nang/chinh/nhe; chưa thêm E9/E10.

Audit: mỗi lỗi một dòng, frame+ID, Rule ID, số đo, mức, đã sửa co/khong và nguồn T/K1/PL. K1 luot=2, K2 luot=3; E5 chưa có hộp được để trống ID và ghi vị trí. Xuất ngay T/K1/K2; giữ r0. K2 soi lại ≥3 hộp, gồm hộp K1 sửa. Ca chưa rõ chuyển phân xử. Mọi thay đổi qua CR. Khi hoàn thiện hồ sơ, nhóm tự chốt CR theo hướng dẫn Labcoach do người nộp truyền đạt; giữ ngưỡng gốc và ROI 50 m khi chưa có đơn A/B cụ thể.

Nguồn: docs/lab-day24.html §4, §8; RUBRIC.md. Chưa có xác nhận lịch sử thử 2 frame/chốt T1. Đã kiểm bổ sung trước nộp ngày 11/12, ghi rõ tại session.md; không ghi hồi tố. Số liệu hiện hành: script_report.md, member_report_v1.md và decision.md.
