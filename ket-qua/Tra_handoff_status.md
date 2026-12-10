# Tiến độ và bàn giao của Trà

Cập nhật ngày 10/12/2026 trên `main` (sau `874c4d6`). **Lượt Tác giả (T) của L1 đã hoàn tất trên CVAT Task #47 / Job #55 và xuất `ket-qua/snapshots/r1_L1_T.csv` (75 hộp) — sẵn sàng bàn giao cho Anh (K1) sang máy Trà kiểm.**

| Phần được phân công | Trạng thái và hồ sơ |
| --- | --- |
| Guideline v0, mã lỗi | **Đã xong v0** (`guideline_v0.md`: 7 Rule ID `R-P3RIOD-01..07`, E1–E8, đối chiếu Day 13). Chờ xác nhận chốt chung cả nhóm. |
| Luật overlap | **Đã xong** (`rule_overlap` tích hợp trong `ket-qua/checks.py` cùng 6 luật khác = tổng 7 luật; `rule_overlap_report.md`; 14/14 test overlap đạt). |
| Tác giả L1 (`r1_L1_T.csv`) | **Đã xong lượt T** trên CVAT Task #47 / Job #55, **75 hộp** (`r1_L1_T.csv`). **Anh đã hoàn tất K1** (`r1_L1_K1.csv`, 75 hộp + `audit_log_r1_L1_K1_Anh.csv`, 4 tinh chỉnh nhỏ) — chờ **Long kiểm K2**. |
| K1 L4 vòng 1 (`r1_L4_K1.csv`) | **Đã xong K1 từ xa** trên `r1_L4_T.csv` (91 hộp, Task 50 của Chung). Đã xuất `ket-qua/snapshots/r1_L4_K1.csv` (**86 hộp**, SHA256 `71237899d24f38b2cc475defa4dbf44bd08ce41c79085e34409fc22a0dc691e9`) và `ket-qua/audit_log_r1_L4_K1_Tra.csv` (**35 dòng lỗi** có `[R-P3RIOD-0X]` + bằng chứng số đo: 3 E1 nặng ngược đầu 180°, 1 E1 chính, 1 E2, 3 E3, 5 E4, 5 E5 gồm 4 nặng ≤30m, 10 E6 hộp ma, 2 E7, 5 E8). Sẵn sàng bàn giao **Anh kiểm K2**. |
| K2 L3 vòng 1 | Chờ Chung hoàn tất K1 cho L3 trên máy Long rồi Trà sang máy Long kiểm K2 (`luot=3`). |
| CR, guideline v1 | Chưa nhận CR được duyệt / Đơn đổi yêu cầu 145′ từ Coach; giữ nguyên v0. |
| Slide 1 | Có bản nháp `slide1_Tra.md`; đã có số chênh lệch tạm `r0 → r1_L1_T`, số cuối của Slide 1 sẽ chốt khi có `r1_L1_K2.csv`. |
| Vòng 2 | Đã có `schedule_r2.csv` (Trà: T L1, K1 L3, K2 L4); chưa thực hiện. |

## Tóm tắt hoàn tất lượt Tác giả L1 (`r0_L1.csv` → `r1_L1_T.csv`)

Toàn bộ chỉnh sửa đã được lưu vào CVAT Task #47 / Job #55 qua serializer nội bộ CVAT và đọc lại tươi sau khi lưu; `r0_L1.csv` (89 hộp) được giữ nguyên trạng.

- **Phân bố theo frame (75 hộp):** `s02f02` (8), `s02f39` (8), `s03f44` (7), `s03f50` (9), `s05f12` (24), `s05f44` (19).
- **Xóa hộp ma (tổng 27 ID từ `r0`):** 7 ID đã xóa trước đó (`s02f39`: 7582, 7583; `s05f12`: 7623, 7629, 7630, 7632, 7633) + 20 ID hộp ma trên cây/cột đèn/dải phân cách/mảnh vỡ trong xe buýt (`s02f02`: 7566–7570, 7574, 7575; `s03f44`: 7589, 7590, 7592–7596; `s03f50`: 7602, 7603, 7605–7607; `s05f44`: 7649).
- **Chỉnh sửa hình học / lớp / hướng / che khuất chính trên ID sẵn có:**
  - `s02f02/7573`: `Car → Bus`, căn lại trục xe buýt đỏ cạnh xe ego (`yaw 301,1° → 270,0°`, `11,60 × 2,58 × 3,05 m`, chạm mặt đường).
  - `s05f44/7648`: `Car → Truck`, đảo hướng ngược đầu **180°** (`yaw 194,2° → 14,2°`, xử lý E1 nặng) và mở rộng đủ thùng xe tải xanh (`6,90 × 2,25 × 2,85 m`, chạm nền `-1,47 m`).
  - `s05f12/7628`, `7631`: `Car → Cyclist`, xoay đúng hướng di chuyển từ `203,4°`/`177,6°` về `270,0°` và căn khít 2 xe giao hàng.
  - `s05f12/7622`: `Car → Cyclist` (người đi xe hai bánh qua vạch kẻ đường, chạm nền, không còn lơ lửng `dg=+0,67 m`).
  - `s05f12/7627`: `Car → Truck` (xe chở hàng điện 3 bánh kín thùng màu xanh đậm, hạ đáy chạm nền `-2,17 m`, căn dài `3,16 m`).
  - `s02f39/7581`: hạ đáy chạm nền (`z=-0,55`, `h=1,68`, `occ=1`); `s05f44/7637`: nới chiều dài `3,05 → 3,55 m` ôm cản trước (hết E3); `s02f02/7571`, `s02f39/7584`, `s03f50/7601`, `s05f12/7624`, `s05f44/7645`: căn khít tâm/kích thước và đặt `occluded=1` với các xe bị che.
- **Thêm 13 vật thật bị thiếu (E5, nhận ID CVAT thật `7650`–`7662`):**
  - `s02f39`: `7650` (`Car` minivan trắng, `r=34,6 m`).
  - `s03f44`: `7651` (`Cyclist` cạnh rào trắng, `r=12,8 m`, `occ=1`), `7652` (`Car` bị che phía trước xe Mercedes, `r=18,8 m`, `occ=1`).
  - `s03f50`: `7653` (`Cyclist` áo trắng cạnh rào, `r=7,5 m`, `occ=1`), `7654` (`Car` phía trước Mercedes, `r=18,8 m`, `occ=1`), `7655` (`Car` bạc bị che, `r=29,1 m`, `occ=1`).
  - `s05f12`: `7656` (`Car` van chở người màu trắng có 2 ô cửa kính hông theo `R-P3RIOD-05`, `r=18,9 m`), `7657` (`Truck` xe tải ben xanh phía sau xe ego, `r=27,9 m`).
  - `s05f44`: `7658` (`Truck` van chở hàng màu xanh cửa sau kín, `r=15,1 m`), `7659` (`Truck` van chở hàng màu trắng hông kín, `r=27,0 m`), `7660` (`Truck` xe tải ben xanh lớn bị che bởi `7638`, `r=36,2 m`, `occ=1`), `7661` & `7662` (2 `Cyclist` chờ sau rào trắng, `r=33,8 m`, `occ=1`).

### Số đo tự kiểm trên `r1_L1_T.csv` (không thay cho audit K1/K2)
- **`ket-qua/checks.py` (7 luật trên Data-VF):** **10 cờ / 75 hộp** (giảm từ 24 cờ ở `r0` và 33 cờ ở bản nháp trước): **0 `R_DAY`**, **0 `R_SIZE`**, **0 `R_PTS`**, **0 `R_OVERLAP`**, **0 `R_GROUND_GHOST`**. Toàn bộ 10 cờ còn lại là cờ dự kiến do chỉ thấy 1 mặt hoặc che khuất (`R_HEADING_PCA`: `7563`, `7634`, `7652`, `7654`, `7657`; `R_CENTER_OFFSET`: `7601`, `7628`, `7634`, `7645`, `7661`).
- **`scripts/prelabel.py cost r0_L1.csv r1_L1_T.csv` (chênh lệch tạm `r0 → T`, chưa phải số cuối Slide 1):** `prelabel=89`, `final=75`, `kept=47`, `edited=11`, `deleted=31`, `added=17`, `chi_phi_sua=31,8`, `tiet_kiem=0,576`.
- **`python -m labkit --checkpoint round-1`:** `r0_L1.csv`, `r1_L1_T.csv`, `guideline_v0.md`, `schedule.csv`, `session.md` đều **đạt kiểm tra cấu trúc và phạm vi frame** (chỉ còn thiếu các file K1/K2, L3 và `audit_log_r1.csv` của dây chuyền).
- **Unit test (`python -m unittest discover tests -v`):** **40/40 đạt** (bao gồm 14 test overlap, 11 test center_offset, 11 test tools và 4 test check_setup).

## Việc tiếp theo để thông dây chuyền (làm việc từ xa)

1. **Anh (K1) kiểm L1 từ xa trên `ket-qua/snapshots/r1_L1_T.csv` (75 hộp, KHÔNG dùng `L1_T_in_progress.csv`):**
   - **Cách nhanh 1 (đẩy lên CVAT local máy Anh):** tạo task CVAT 3D trống gồm 6 frame L1 (`s02f39 s05f12 s05f44 s03f44 s03f50 s02f02`), chạy `python scripts/prelabel.py push ket-qua/snapshots/r1_L1_T.csv --host http://localhost:8080 --user <USER> --task <TASK_ID>`, kiểm & sửa trong CVAT rồi xuất `ket-qua/snapshots/r1_L1_K1.csv`. *Lưu ý:* khi ghi `audit_log_r1.csv` (`luot=2`), dùng đúng `box_id` của `r1_L1_T.csv` (`7561`–`7662`) để `script_eval.py` nối đúng snapshot `_T`.
   - **Cách nhanh 2 (kiểm cục bộ không cần dựng task CVAT mới):** chạy `python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "<DATA_VF>" --out local/flags_L1.csv` và `python scripts/bev_viz.py local/flags_L1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf "<DATA_VF>" --checks ket-qua/checks.py --out local/bev_L1` kết hợp chiếu camera trên `Data-VF`, ghi `audit_log_r1.csv` (`luot=2`) và cập nhật `ket-qua/snapshots/r1_L1_K1.csv` giữ nguyên ID `7561`–`7662`.
2. **Anh (K2) kiểm L4 từ xa trên `ket-qua/snapshots/r1_L4_K1.csv`** (86 hộp, đã xóa 10 hộp ma, đảo 3 xe ngược đầu 180°, sửa 5 ca sai lớp/hình học và thêm 5 vật E5 ID `52038`–`52042`), ghi `audit_log_r1` (`luot=3`) và xuất `ket-qua/snapshots/r1_L4_K2.csv`. **Long (Audit Lead)** gộp `audit_log_r1_L4_K1_Tra.csv` (35 dòng) và `audit_log_r1_L1_K1_Anh.csv` (4 dòng) vào `ket-qua/audit_log_r1.csv`.
3. **Sau khi Chung xong K1 L3**, Trà kiểm K2 cho L3 (`luot=3`, kiểm cả lỗi K1 có thể gây thêm) và xuất `ket-qua/snapshots/r1_L3_K2.csv`.
4. Dọn file nháp `ket-qua/snapshots/L1_T_in_progress.csv` trước khi chốt commit nộp bài nếu không cần lưu lại.
