# Guideline v0 · P3riod · K5-L2 · Day 24

**Người soạn:** Hoàng Trọng Trà (`Tra`) · **Phạm vi:** vòng 1, trước CR/đơn đổi yêu cầu.

Dùng 24 frame trong `schedule.csv`, nhóm tự sinh từ ZIP BTC theo hướng dẫn BTC do Trà xác nhận; xem `session.md`. Xét tâm hộp với `sqrt(x²+y²) ≤ 50 m`. Năm lớp: **Car, Truck, Bus, Pedestrian, Cyclist**. Dùng cuboid **Shape**, mét và yaw radian từ +x ngược chiều kim đồng hồ; x trái, y sau, z lên. Cyclist bao xe và người lái/ngồi trên xe; người dắt xe là Pedestrian; xe hai bánh không người không vẽ.

**Quy tắc kiểm — áp dụng cho T, K1 và K2**

| Rule ID | Tiêu chí và thao tác bắt buộc |
| --- | --- |
| [R-P3RIOD-01] Che khuất | Đặt **occluded=1** khi vật bị vật khác che một phần, **0** khi không bị che; hộp bao cả phần khuất suy luận được. Ghi ≥1 dấu hiệu vật che/phần bị che; chỉ ít điểm không đủ kết luận che khuất. Chưa rõ: ghi `ATTRIBUTE_CHECK`, hỏi coach. |
| [R-P3RIOD-02] Thưa điểm | Thấy khoảng **15–20% thể tích** thì vẽ; ít hơn chỉ vẽ khi camera/hình dạng đủ cơ sở suy luận. Không đủ: ghi `LOW_VISIBILITY`, vị trí và hỏi coach. Hộp **<5 điểm** phải soi lại, không tự xóa theo R_PTS. 15–20% là phần quan sát được, **không phải ngưỡng occluded**. |
| [R-P3RIOD-03] Hướng đầu | +X hộp theo hướng xe chạy, về đầu xe khi đứng yên; người theo hướng đi/mặt. Đối chiếu camera. Góc lệch nhỏ nhất `d=min(a,360°−a)`, `a=abs(yaw−yaw_đúng) mod 360°` sau đổi sang độ. Đạt **d≤30°**; **30°<d≤90°**: E1 chính; **d>90°**: E1 nặng. |
| [R-P3RIOD-04] Đáy | Ở view bên, đo `bottom=z−h/2`; đạt khi **abs(bottom−ground_z)≤0,30 m** với nền cục bộ đã xác minh. Hộp lơ lửng/chìm mà chiều cao đúng: dời cả hộp; thiếu nền tin cậy: ghi chờ, không tự lấy z=0. |
| [R-P3RIOD-05] Ranh giới lớp | **Car:** xe chủ yếu chở người, gồm SUV/minivan/van chở người. **Truck:** bán tải, van chở hàng, xe tải; rơ-moóc là Truck, hộp riêng. **Bus:** xe buýt, xe khách lớn, minibus chở khách. Mỗi ca bán tải/van ghi ≥1 dấu hiệu cấu tạo từ camera; chưa rõ: `UNCERTAIN_CLASS`, hỏi coach. |
| [R-P3RIOD-06] Kích thước, tâm | Kiểm Top/Side/Front và camera; 6 mặt ôm vật, gồm gương/phần chìa và phần khuất suy luận được. l/w/h dương, hữu hạn; sai số mỗi chiều **≤15% theo Day24 v0**. Tra Bảng 4.3 Day13 theo kiểu vật; dải `SIZES` ±15% của starter chỉ gắn cờ. Tâm lệch rõ, thường **>0,30 m**, phải soi E7. |
| [R-P3RIOD-07] Đủ vật, không hộp ma | Quét cả vùng chưa có hộp trong mỗi frame **≤50 m**, đối chiếu camera. Vật đủ điều kiện phải có hộp; vật thiếu ở **≤30 m**: E5 nặng, **>30–50 m**: E5 chính. Xóa hộp ma sau xác minh; hộp chồng nhau phải kiểm có cùng một vật trước khi xóa. |

**Mã lỗi chung — mức CSV: `nang/chinh/nhe`; chưa thêm E9/E10**

| Mã | Lỗi / tiêu chí | Mức |
| --- | --- | --- |
| E1 | Sai hướng theo R-P3RIOD-03 | `nang` / `chinh` |
| E2 | Sai đáy >0,30 m so với nền | `chinh` |
| E3 | Một chiều sai >15% so với vật hoặc ngoài dải Bảng 4.3 | `chinh` |
| E4 | Sai lớp; Pedestrian ↔ Cyclist là nặng, các cặp còn lại mức chính | `nang` / `chinh` |
| E5 | Thiếu vật đủ điều kiện trong 50 m; chia mức tại 30 m | `nang` / `chinh` |
| E6 | Hộp không có vật thật | `chinh` |
| E7 | Tâm lệch rõ; khi so Gold: cặp đã ghép có BEV-IoU trong [0,50; 0,70) | `chinh` |
| E8 | Sai `occluded` theo quy ước che khuất Day13 | `nhe` |

**Audit và bàn giao.** Mỗi lỗi một dòng đúng mẫu `audit_log_r1.csv`; ghi `frame,box_id`, Rule ID, số đo/dấu hiệu trong `ghi_chu`, mức, đã sửa `co/khong`, nguồn `T/K1/PL`; K1 ghi `luot=2`, K2 ghi `luot=3`. Thiếu vật chưa có ID: ghi vị trí và bằng chứng, không bịa ID. Lưu và xuất `r1_L<n>_T/K1/K2.csv` ngay sau từng lượt; giữ nguyên `r0`. K2 kiểm lại ≥3 hộp, kể cả lỗi K1 có thể gây thêm.

**Chốt T1.** Thử 2 frame trước vòng 1, ghi ca mơ hồ và xác nhận nhóm vào `session.md` (chưa thực hiện). Ca chưa rõ phải ghi chờ phân xử. Sau khi chốt v0, chỉ đổi quy tắc qua `cr_form.csv` có trạng thái `da_duyet`, gắn mã CR vào changelog v1; chưa áp dụng Đơn A/B.

**Nguồn:** [Lab Day24 §4, T1, §8.1–8.4](../docs/lab-day24.html), [starter](../scripts/checks_starter.py), [rubric](../RUBRIC.md); Day13 `docs/GUIDELINE.md` §1–3 (đã đối chiếu bản cục bộ do Trà chỉ định).
