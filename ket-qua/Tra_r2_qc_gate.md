> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Cổng QC Vòng 2 · Trà (`TV1`) · `r2_L1_T.csv`

## Lượt 1 Vòng 2 (`T` cho `L1` → `ket-qua/snapshots/r2_L1_T.csv`)

- **Xuất phát từ:** `ket-qua/snapshots/r1_L1_K2.csv` (**75 hộp**, 75/75 hộp `≤ 50 m`, giữ nguyên toàn bộ 75 `box_id` `7561`–`7662`).
- **Hành động theo `guideline_v1.md` (`CR-01..CR-04`) và mục tiêu V2 của Trà:**
  - Rà soát 100% 75 hộp cặp biên dọc `(bottom vs ground_z, top vs z98)` trên Side/Front (ưu tiên 100% 10 hộp `Truck`/`Bus`/`Cyclist` — cả 10 hộp đều đạt `dg ∈ [-0,01; +0,04] m`, `0` điểm vượt nóc).
  - Tinh chỉnh **5 hộp `Car`** có biên đáy hoặc nóc còn chạm sát điểm vật theo `CR-02`:
    1. `s02f39/#7577`: hạ đáy `-1,81 → -1,95 m` (`g=-1,99`, `dg=+0,04 m`), giữ nóc `-0,29 m` (`z=-1,12, h=1,66`), ôm đủ 21 điểm bánh/gầm dưới đáy (`pts: 273 → 294`, `abvTop=0, blwBot=0`).
    2. `s02f39/#7581`: nâng nóc `+0,29 → +0,35 m` ôm đủ 13 điểm nóc (tới `+0,32 m`), giữ đáy `-1,39 m` (`z=-0,52, h=1,74`, `dg=+0,02 m`, `pts: 70 → 83`, `abvTop=0, blwBot=0`).
    3. `s03f44/#7587`: hạ đáy `-1,59 → -1,73 m` (`g=-1,77`, `dg=+0,04 m`) và nâng nóc `-0,25 → -0,21 m` (`z=-0,97, h=1,52`), ôm đủ 19 điểm thân dưới (`pts: 259 → 279`, `abvTop=0, blwBot=0`).
    4. `s05f12/#7610`: hạ đáy `-1,56 → -1,74 m` (`g=-1,78`, `dg=+0,04 m`) và nới nóc `0,00 → +0,02 m` (`z=-0,86, h=1,76`), ôm đủ 21 điểm bánh xe (`pts: 1517 → 1542`, `abvTop=0, blwBot=0`).
    5. `s05f12/#7617`: nâng nóc `+0,06 → +0,14 m` tạo khoảng thoáng cho 7 điểm nóc tại `+0,06 m`, giữ đáy `-1,64 m` (`z=-0,75, h=1,78`, `dg=+0,06 m`, `abvTop=0, blwBot=0`).
- **Kết quả Cổng QC `ket-qua/checks.py` trên `r2_L1_T.csv`:** **10 cờ giữ lại có căn cứ** (`0 R_DAY`, `0 R_SIZE`, `0 R_PTS`, `0 R_OVERLAP`, `0 R_GROUND_GHOST`):
  - **5 cờ `R_HEADING_PCA`** (`s02f02/#7563`, `s03f44/#7652`, `s03f50/#7654`, `s05f12/#7615`, `s05f12/#7634`): toàn bộ đều chỉ lộ 1 mặt đầu/đuôi phẳng hoặc bị che khuất (`occ=1` ở 4/5 hộp), hướng mặt trước `+X` đã xác minh đúng làn trên ảnh camera.
  - **5 cờ `R_CENTER_OFFSET`** (`s03f50/#7601`, `s05f12/#7628`, `s05f12/#7634`, `s05f44/#7645`, `s05f44/#7661`): toàn bộ là xe/Cyclist bị che 1 mặt (`occ=1` ở 4/5 hộp) hoặc chỉ quét mặt gần, 6 mặt cuboid ôm sát thân vật.
- **Bàn giao kế tiếp:** Sẵn sàng cho **Long (`K1` mới của `L1` ở V2)** kiểm ra `ket-qua/snapshots/r2_L1_K1.csv`, sau đó **Anh (`K2` mới của `L1` ở V2)** kiểm ra `r2_L1_K2.csv`.

## Lượt 3 Vòng 2 (`K2` mới cho `L4` → `ket-qua/snapshots/r2_L4_K2.csv` & `ket-qua/audit_log_r2_L4_K2_Tra.csv`)

- **Đầu vào:** `ket-qua/snapshots/r2_L4_K1.csv` (**86 hộp**, 84 hộp `≤ 50 m`, sau lượt T của Chung và lượt K1 V2 của Anh `9e35b74`).
- **Kiểm tra chéo K1 V2 của Anh & T V2 của Chung (đạt yêu cầu K2 kiểm lại `≥ 3` hộp gồm hộp K1 sửa):**
  - Xác nhận hộp Anh sửa ở K1 (`s05f46/#52018`, `Car`, `r=37,2 m`) trên `cam08` + Top/Side/Front: mặt trước `+X` đúng đầu xe, đáy `-1,15 m` khớp nền `-1,19 m` (`dg=+0,04 m`), nóc `+0,42 m` bao hết điểm nóc (`z98=+0,39 m`, `abvTop=0`), `0` cờ script — **0 lỗi thoái lui `nguon_loi=K1`**.
  - Xác nhận 8 hộp Chung cập nhật `occluded: 0 → 1` ở `r2_L4_T.csv` (`#51943, #51947, #51964, #51965, #51981, #51982, #51992, #51995`) đều hợp lệ.
  - Soi lại các ca biên trên Side/Front (`s05f46/#52019` cờ `R_DAY` giả do bồn hoa nâng `ground_z=-1,44 m` trong khi mặt đường thực `-1,88 m` khớp đáy `-1,79 m`; `s05f43/#52006` chênh nóc 3 mm không lỗi `E3`).
- **Kết quả K2 V2 cho L4:** **0 lỗi mới phát sinh** (`ket-qua/audit_log_r2_L4_K2_Tra.csv` chuẩn 14 cột, 0 dòng lỗi; `ket-qua/snapshots/r2_L4_K2.csv` giữ nguyên 86 hộp chuẩn). Cổng QC `checks.py`: **13 cờ giả đã xác minh** (`0 R_SIZE`, `0 R_PTS`, `0 R_OVERLAP`, `0 R_GROUND_GHOST`). **L4 hoàn tất 100% trọn Vòng 1 + Vòng 2!**

## Lượt 2 Vòng 2 (`K1` mới cho `L3` → `ket-qua/snapshots/r2_L3_K1.csv` & `ket-qua/audit_log_r2_L3_K1_Tra.csv`)

- **Đầu vào:** `ket-qua/snapshots/r2_L3_T.csv` (**83 hộp**, giữ nguyên 83 ID từ `r1_L3_K2.csv`; Long chuyển giao 2 cờ `R_DAY` tại `s04f20/#7587, #7590` để Trà kiểm độc lập).
- **Xác minh độc lập 2 cờ `R_DAY` ưu tiên của Long:**
  - `s04f20/#7587` (`occ=1`): bị xe trước `#7586/#7589` che nên `ground_z=-1,21 m` bị kéo lên thân xe gần; mặt đường thực từ 4 xe lân cận (`#7586: -1,76 m`, `#7589: -1,73 m`, `#7593: -1,73 m`, `#7598: -1,72 m`) khớp đáy hộp `-1,79 m` (`|dg| ≤ 0,06 m`) → **xác nhận cờ giả, giữ nguyên**.
  - `s04f20/#7590` (`occ=1`): bị `#7581/#7586` che nên `ground_z=-0,88 m` bị nhiễu; mặt đường làn ngược chiều ngay cạnh tại `#7608` là `-2,09 m`, khớp đáy hộp `-1,94 m` (`dg=+0,15 m`) → **xác nhận cờ giả, giữ nguyên**.
- **3 lỗi biên dọc theo `CR-02` phát hiện & sửa ở K1 V2 (`audit_log_r2_L3_K1_Tra.csv`, `co_bi_script_co=khong`, `nguon_loi=PL`):**
  1. `s01f25/#7544` (`Car`, `E3`): minivan trắng cắt 32 điểm nóc (`-0,32 m > top=-0,36 m`) và đáy cách nền `+0,15 m` → nâng nóc `-0,26 m`, hạ đáy `-2,04 m` (`z=-1,15, h=1,78`, `dg=+0,04 m`, `pts: 290 → 322`, `abvTop=0, blwBot=0`).
  2. `s04f20/#7589` (`Car`, `E3`): taxi xanh-trắng cắt 10 điểm đèn mào nóc (`-0,12 m > top=-0,18 m`) → nâng nóc `-0,09 m`, giữ đáy `-1,65 m` (`z=-0,87, h=1,56`, `dg=+0,08 m`, `pts: 1245 → 1255`, `abvTop=0, blwBot=0`).
  3. `s04f20/#7595` (`Car`, `E2`): MPV đen có đáy `-1,42 m` cao hơn nền `-1,65 m` (`dg=+0,22 m`, bỏ sót 21 điểm bánh/gầm) → hạ đáy `-1,61 m`, giữ nóc `+0,34 m` (`z=-0,635, h=1,95`, `dg=+0,04 m`, `pts: 586 → 666`, `abvTop=0, blwBot=0`).
- **Kết quả Cổng QC `checks.py` trên `r2_L3_K1.csv`:** **13 cờ giả đã xác minh** (`0 R_SIZE`, `0 R_PTS`, `0 R_OVERLAP`, `0 R_GROUND_GHOST`). Sẵn sàng cho **Chung (`K2` V2 của `L3`)** chốt `r2_L3_K2.csv`!
