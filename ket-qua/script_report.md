# Báo cáo Sprint Script & Đánh giá Cổng QC · P3riod · Day 24

**Script Lead:** Dương Quốc Anh (`Anh`) · **Đồng đóng góp luật:** Hoàng Trọng Trà (`Tra` — `R_OVERLAP`), Đỗ Tuấn Long (`Long` — `R_HEADING_PCA`), Hoàng Quốc Chung (`Chung` — `R_CENTER_OFFSET`).
**Tệp nguồn:** `ket-qua/checks.py` (7 luật), `ket-qua/audit_log_r1.csv` (104 dòng Vòng 1 đủ cả 8 lượt K1/K2), `ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r1.csv`.

---

## 1. Danh sách 7 luật trong `ket-qua/checks.py` (yêu cầu ≥ 6 luật)

| STT | Tên hàm | Mã cờ | Mã lỗi | Nguồn / Tác giả | Logic & ngưỡng áp dụng |
| --- | --- | --- | --- | --- | --- |
| 1 | `rule_day` | `R_DAY` | `E2` | Starter (`Anh`) | `\|bottom - ground_z\| > 0,30 m` (ước lượng nền cục bộ 5th percentile trong vòng đệm +4 m) |
| 2 | `rule_size` | `R_SIZE` | `E3` | Starter (`Anh`) | `l`, `w`, hoặc `h` nằm ngoài dải Bảng 4.3 `±15%` theo lớp |
| 3 | `rule_pts` | `R_PTS` | `E6` | Starter (`Anh`) | `< 5` điểm LiDAR bên trong cuboid (gắn cờ để soi, không tự xóa) |
| 4 | `rule_overlap` | `R_OVERLAP` | `E6` | Mới #1 (`Tra`) | Hai hộp cùng frame giao nhau theo chiều cao `z` và có `BEV-IoU > 0,30` (hỗ trợ cả khác lớp) |
| 5 | `rule_heading_pca` | `R_HEADING_PCA` | `E1` | Mới #2 (`Long`) | Với vật thon dài `l/w ≥ 1,6`, `≥ 15` điểm trên nền (`z > ground + 0,25 m`), góc trục chính PCA 2D lệch `yaw` quá `30°` |
| 6 | `rule_center_offset` | `R_CENTER_OFFSET` | `E7` | Mới #3 (`Chung`) | Kiểm lệch tâm theo góc nhìn LiDAR (view-aware): phân bố điểm trên nền lệch khỏi tâm hộp quá ngưỡng trong hệ tọa độ cục bộ hộp |
| 7 | `rule_ground_ghost` | `R_GROUND_GHOST` | `E6` | Mới #4 (`Anh`) | Hộp có nền cục bộ xác định nhưng `< 3` điểm nằm phía trên `ground_z + 0,25 m` (hộp chỉ chứa mặt đường) |

- **Kiểm thử tự động:** Toàn bộ kiểm thử đơn vị (`tests/test_overlap.py`: 14 test, `tests/test_center_offset.py`: 11 test, `tests/test_heading_pca.py`, `tests/test_tools.py`) đều đạt.

---

## 2. Kết quả đo `script_eval.py` trên Vòng 1 (8 snapshot `_T` và `_K1`)

Lệnh chạy:
```sh
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "<DATA_VF>" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

- **Phạm vi đo:** Đủ 8 snapshot trước lượt kiểm (`r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`, `r1_L4_T`, `r1_L4_K1`); không đo trên `_K2` vì lỗi đã sửa.
- **Tổng hợp Vòng 1 (đủ 8/8 lượt kiểm):**
  - Số lỗi audit đối chiếu được: **`88`** (`16` dòng `E5` ngoài mẫu do vật thiếu chưa có `box_id` ở snapshot trước lượt kiểm).
  - Tổng số cờ duy nhất theo `(snapshot, frame, box_id, ma_loi)`: **`130`** · Số cờ khớp audit: **`32`**.
  - **Recall tổng:** `32 / 88` = **`36,4%`** (`0,364`).
  - **Precision tối thiểu tổng:** `32 / 130` = **`24,6%`** (`0,246`) *(cận dưới vì người kiểm có thể bỏ sót hoặc chỉ ghi ca đã sửa)*.

### 2.1. Theo mã lỗi

| Mã lỗi | Audit đối chiếu được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Giải thích |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | 13 | 34 | 1 | `1/13` (**7,7%**) | `1/34` (**2,9%**) | PCA 2D bất biến theo góc `180°` nên không bắt lỗi quay ngược đầu hoàn toàn; dễ báo nhầm khi chỉ thấy mặt đầu/đuôi phẳng |
| `E2` | 29 | 44 | 24 | `24/29` (**82,8%**) | `24/44` (**54,5%**) | **Luật bắt tốt nhất về Recall**: bắt gần hết hộp lơ lửng/chìm nền |
| `E3` | 7 | 6 | 4 | `4/7` (**57,1%**) | `4/6` (**66,7%**) | **Precision cao nhất**; chỉ bỏ sót các ca sai kích thước nằm trong dải Bảng 4.3 `±15%` |
| `E4` | 8 | 0 | 0 | `0/8` (**0,0%**) | **`null`** (`0/0`) | Không có luật script cho sai lớp (cần ảnh camera/ngữ nghĩa), mẫu số cờ = 0 |
| `E6` | 12 | 0 | 0 | `0/12` (**0,0%**) | **`null`** (`0/0`) | Hộp ma thực tế rơi vào cột đèn/cây/bụi có `≥ 5` điểm trên nền nên `R_PTS`/`R_GROUND_GHOST` không nổ; mẫu số cờ = 0 |
| `E7` | 4 | 46 | 3 | `3/4` (**75,0%**) | `3/46` (**6,5%**) | Recall cao (`75%`) nhưng nhiều cờ nhầm ở xe bị che 1 mặt (`occluded=1`) |
| `E8` | 15 | 0 | 0 | `0/15` (**0,0%**) | **`null`** (`0/0`) | Không có luật script cho thuộc tính `occluded`, mẫu số cờ = 0 |
| `E5` | *(16 ngoài mẫu)* | — | — | — | — | Vật thiếu chưa có `box_id` trong snapshot đầu vào nên không đối chiếu được bằng luật trên hộp |

### 2.2. Theo từng luật

| Luật | Mã lỗi | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Ghi chú |
| --- | --- | ---: | ---: | ---: | --- |
| `R_SIZE` | `E3` | 6 | 4 | `4/6` (**66,7%**) | Tín hiệu sạch nhất, ít gây nhiễu |
| `R_DAY` | `E2` | 44 | 24 | `24/44` (**54,5%**) | Chủ lực bắt lỗi đáy, hiệu quả cao nhất toàn bộ script |
| `R_CENTER_OFFSET` | `E7` | 46 | 3 | `3/46` (**6,5%**) | Bắt được 3/4 ca E7 thật nhưng cần lọc thêm các ca che khuất 1 mặt |
| `R_HEADING_PCA` | `E1` | 34 | 1 | `1/34` (**2,9%**) | Dễ cờ nhầm khi chỉ thấy 1 mặt phẳng (đầu/đuôi xe tải hoặc xe xa) |
| `R_PTS` | `E6` | 0 | 0 | **`null`** (`0/0`) | Không có hộp `< 5` điểm trong 8 snapshot Vòng 1 |
| `R_OVERLAP` | `E6` | 0 | 0 | **`null`** (`0/0`) | Không có cặp hộp chồng `BEV-IoU > 0,30` trong Vòng 1; đã minh họa & kiểm thử bằng 14 ca tự tạo trong `tests/test_overlap.py` và `ket-qua/rule_overlap_report.md` |
| `R_GROUND_GHOST` | `E6` | 0 | 0 | **`null`** (`0/0`) | Không có hộp `< 3` điểm trên nền trong 8 snapshot Vòng 1 (đã kiểm chứng trên bản nháp `L1_T_in_progress.csv` ca `s02f02/7574` trước khi tác giả xóa) |

---

## 3. Minh họa ví dụ thực tế (đã mở BEV bằng `scripts/bev_viz.py`)

### 3.1. Ba ví dụ cờ đúng (`khop_audit = 1`)
1. **`r1_L1_T.csv · s05f12 / 7634` (`Car`, `E7` / `R_CENTER_OFFSET`):** Ảnh BEV cho thấy cản trước xe ở `y = -29,2 m` nhưng hộp pre-label lệch tiến `~1,5 m` về phía trước (`y = -27,1..-31,1 m`); K1 (`Anh`) xác minh và dời tâm `y: -29,2 → -30,7 m`.
2. **`r1_L2_K1.csv · s03f10 / 9284` (`Cyclist`, `E2` / `R_DAY` & `E3` / `R_SIZE`):** Xe hai bánh khuất sau bụi cây có kích thước ngắn/thấp (`l = 1,18 m`, `h = 1,22 m`) và đáy nổi so với nền; K2 (`Chung`) xác minh và sửa cả đáy lẫn kích thước.
3. **`r1_L2_T.csv · s03f16 / 9256` (`Truck`, `E2` / `R_DAY`):** Xe tải thùng hở có `h = 1,41 m` và đáy lệch nền; K1 (`Long`) đối chiếu camera05/06 và chỉnh lại chiều cao + đáy.

### 3.2. Ba ví dụ cờ nhầm (`khop_audit = 0`, đã kiểm BEV trước khi kết luận)
1. **`r1_L4_K1.csv · s05f46 / 52019` (`Car`, `E2` / `R_DAY`):** Mặt đường thực ngay trước xe ở `-1,80 m` khớp đáy hộp `-1,79 m`, nhưng dải phân cách/bụi cây sát làn bên trái kéo đường nền ước lượng lên `-1,44 m` (`bot - g = -0,35 m`).
2. **`r1_L1_T.csv · s05f12 / 7657` (`Truck`, `E1` / `R_HEADING_PCA`):** Xe tải phía sau xe ego chỉ hiện rõ mặt đầu phẳng rộng `2,55 m` nên trục chính PCA quay `88,8°` vuông góc với thân xe, trong khi hộp và hướng `270°` hoàn toàn đúng làn.
3. **`r1_L1_T.csv · s03f50 / 7601` (`Car`, `E7` / `R_CENTER_OFFSET`):** Xe bị che một phần (`occ = 1`), LiDAR chỉ quét 1 mặt bên/đuôi làm phân bố điểm lệch tâm dù 6 mặt hộp trên BEV đã ôm sát thân xe.

---

## 4. Nhận xét & vận hành Cổng QC ở Vòng 2

- **Điểm mạnh của script (V1):** `R_DAY` (`82,8%` recall `24/29`, `54,5%` precision tối thiểu `24/44`) và `R_SIZE` (`57,1%` recall `4/7`, `66,7%` precision tối thiểu `4/6`) là bộ lọc tiền kiểm rất hiệu quả để tác giả xử lý lỗi đáy/kích thước trước khi chuyền cho K1.
- **Hạn chế cần người kiểm bổ trợ:** Script không thay được mắt người ở lỗi **ngược đầu `180°` (`E1`)**, **sai lớp (`E4`)**, **thiếu vật (`E5`)**, **hộp ma trên cột/cây (`E6`)**, và **`occluded` (`E8`)**.
- **Quy trình Cổng QC Vòng 2:** Trước khi chuyền máy sau mỗi lượt (`T`, `K1`, `K2`), chạy `python ket-qua/checks.py <snapshot> --data-vf "<DATA_VF>"`; xử lý toàn bộ cờ thật (`E2`/`E3`/`E7`) và ghi lý do giữ lại với các cờ nhầm đã xác minh vào biên bản QC (`*_r2_qc_gate.md`) và `ket-qua/audit_log_r2.csv` (cột `co_bi_script_co = co/khong`).

---

## 5. Kết quả đo `script_eval.py` trên Vòng 2 (`ket-qua/script_eval_r2.json`)

Lệnh chạy:
```sh
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "<DATA_VF>" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

- **Phạm vi đo:** Đủ 8 snapshot trước lượt kiểm Vòng 2 (`r2_L1_T/K1`, `r2_L2_T/K1`, `r2_L3_T/K1`, `r2_L4_T/K1`), đối chiếu với đủ 8/8 log Vòng 2 (`7` dòng lỗi trong `ket-qua/audit_log_r2.csv`, `0` dòng ngoài mẫu).
- **Tổng hợp Vòng 2:** `audit_so_duoc = 7`, tổng số cờ = **`86`** (giảm từ `130` ở V1 xuống `86`, tương ứng chỉ còn cờ giả che khuất/1 mặt cố định trên 8 snapshot), `khop = 0`, `recall = 0/7 (0,0%)`, `precision_toi_thieu = 0/86 (0,0%)`.

| Mã lỗi | Audit V2 | Số cờ V2 | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Giải thích kết quả V2 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` (`R_HEADING_PCA`) | 0 | 32 | 0 | **`null`** (`0/0`) | `0/32` (`0,0%`) | 0 lỗi hướng ở V2; 32 cờ đều là xe chỉ thấy 1 mặt đầu/đuôi phẳng đã xác minh |
| `E2` (`R_DAY`) | 1 | 8 | 0 | `0/1` (`0,0%`) | `0/8` (`0,0%`) | Ca duy nhất (`s04f20/#7595`) lệch đáy `+0,22 m` (nhỏ hơn ngưỡng cờ `0,30 m`); 8 cờ `R_DAY` là cờ giả do bồn hoa/xe trước che (`#52019`, `#7587`, `#7590`, `#9212`) |
| `E3` (`R_SIZE`) | 6 | 0 | 0 | `0/6` (`0,0%`) | **`null`** (`0/0`) | Cả 6 ca cắt/dư nóc vẫn nằm trong dải Bảng 4.3 `±15%` nên `R_SIZE` không nổ; được bắt bằng quy tắc `CR-02` kiểm `top` vs `z98` trên Side/Front |
| `E7` (`R_CENTER_OFFSET`) | 0 | 46 | 0 | **`null`** (`0/0`) | `0/46` (`0,0%`) | 0 lỗi lệch tâm ở V2; 46 cờ là hộp `occluded=1` hoặc chỉ quét 1 mặt gần |

- **Kết luận V1 → V2:** Nhờ đã làm sạch hầu hết lỗi vượt ngưỡng thô (`E2 > 0,30 m`, `E3` ngoài ±15%, `E6` hộp ma) từ V1 và cổng QC trước lượt T V2, lỗi còn lại ở V2 chỉ còn các tinh chỉnh biên nóc/đáy dưới ngưỡng script (`co_bi_script_co = khong` ở `7/7` dòng). Điều này khẳng định vai trò bổ trợ hai chiều: `checks.py` chặn lỗi thô nhanh ở đầu chuỗi, còn mắt người + `CR-02` chốt độ chính xác tinh ở cuối chuỗi.
