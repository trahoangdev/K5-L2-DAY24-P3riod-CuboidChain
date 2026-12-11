> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Tiến độ và bàn giao của Trà

Cập nhật ngày 10/12/2026 trên `main` (sau `cfe8885`). **Trà đã hoàn tất 100% toàn bộ Vòng 1 và 100% cả 3 lượt Vòng 2 (`r2_L1_T.csv`, `r2_L3_K1.csv`, `r2_L4_K2.csv`), cùng `cr_form.csv`, `guideline_v1.md` và `slide1_Tra.md` chốt cuối.**

| Phần được phân công | Trạng thái và hồ sơ |
| --- | --- |
| Guideline v0, mã lỗi | **Đã xong v0** (`guideline_v0.md`: 7 Rule ID `R-P3RIOD-01..07`, E1–E8, đối chiếu Day 13). Chờ xác nhận chốt chung cả nhóm. |
| Luật overlap | **Đã xong** (`rule_overlap` tích hợp trong `ket-qua/checks.py` cùng 6 luật khác = tổng 7 luật; `rule_overlap_report.md`; 14/14 test overlap đạt). |
| Tác giả L1 (`r1_L1_T.csv`) | **Đã xong lượt T** trên CVAT Task #47 / Job #55, **75 hộp** (`r1_L1_T.csv`). **Anh đã hoàn tất K1** (`r1_L1_K1.csv`, 75 hộp + `audit_log_r1_L1_K1_Anh.csv`, 4 tinh chỉnh nhỏ) — chờ **Long kiểm K2**. |
| K1 L4 vòng 1 (`r1_L4_K1.csv`) | **Đã xong K1 từ xa** trên `r1_L4_T.csv` (91 hộp, Task 50 của Chung). Đã xuất `ket-qua/snapshots/r1_L4_K1.csv` (**86 hộp**, SHA256 `71237899d24f38b2cc475defa4dbf44bd08ce41c79085e34409fc22a0dc691e9`) và `ket-qua/audit_log_r1_L4_K1_Tra.csv` (**35 dòng lỗi**). **Anh đã hoàn tất K2 L4** (`093f323`, `r1_L4_K2.csv`, 86 hộp + `audit_log_r1_L4_K2_Anh.csv`, 3 tinh chỉnh nhỏ) — **L4 xong trọn Vòng 1**. |
| K2 L3 vòng 1 (`r1_L3_K2.csv`) | **Đã xong K2 từ xa** trên `r1_L3_K1.csv` (72 hộp của Chung, `20d8d9f`). Đã rà 100% 72 hộp (gồm đủ 12 hộp Chung sửa + 2 hộp ma Chung xóa `#7545`/`#7547`: **0 lỗi thoái lui K1**) và xuất `ket-qua/snapshots/r1_L3_K2.csv` (**83 hộp**, SHA256 `29d4ffdac00b68390f2e9b7fc662945ba3ec5779f98b70adb0a35e313eb8b428`) + `ket-qua/audit_log_r1_L3_K2_Tra.csv` (**22 dòng lỗi** đều có `[R-P3RIOD-0X]` + số đo, `nguon_loi=PL`: **4 E1 nặng ngược đầu 180°**, **1 E4 `Car→Cyclist`**, **3 E2 đáy**, **3 E8 che khuất**, **11 E5 vật thật bỏ sót** gồm 5 nặng ≤30m và 6 chính 30–45m). **L3 xong trọn Vòng 1** (chờ Long merge `r0_L3`/`r1_L3_T` vào `main`). |
| CR, guideline v1 | **Đã xong** (`ket-qua/cr_form.csv`: 4 CR `CR-01..CR-04` có bằng chứng 104 dòng V1; `ket-qua/guideline_v1.md` kèm changelog và quy trình cổng QC V2). |
| Slide 1 | **Đã chốt số cuối Vòng 1** trong `ket-qua/slide1_Tra.md` (`L1: 89→75, kept=46, edited=11, deleted=32, added=18, chi_phi_sua=33,1, tiet_kiem=55,9%`; tổng 4 lát `328→311`, tiết kiệm `61,9%`). |
| Vòng 2 (`r2_L1_T`, `r2_L3_K1`, `r2_L4_K2`) | **Đã xong 3/3 lượt V2 (100% phần Trà):** (1) `r2_L1_T.csv` (75 hộp, Long đã K1 xong → chờ Anh K2); (2) `r2_L3_K1.csv` (83 hộp) + `audit_log_r2_L3_K1_Tra.csv` (3 sửa biên dọc `#7544`, `#7589`, `#7595` theo `CR-02`, xác nhận 2 cờ `R_DAY` giả `#7587`/`#7590` → **chuyển Chung K2 chốt `r2_L3_K2.csv`**); (3) `r2_L4_K2.csv` (86 hộp) + `audit_log_r2_L4_K2_Tra.csv` (**L4 xong 100% V2**). Chi tiết cổng QC tại `ket-qua/Tra_r2_qc_gate.md`. |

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

## Tóm tắt hoàn tất lượt K2 L3 (`r1_L3_K1.csv` → `r1_L3_K2.csv`)

- **Kiểm tra chéo K1 của Chung:** Đã rà toàn bộ 12 hộp Chung sửa (`7537`, `7543`, `7546`, `7561`, `7566`, `7589`, `7594`, `7596`, `7598`, `7600`, `7608`, `7610`) và 2 hộp ma Chung xóa (`7545` dải phân cách, `7547` nhà chờ xe buýt) trên ảnh camera + LiDAR — **0 lỗi thoái lui K1 (`nguon_loi=K1`: 0)**.
- **22 lỗi còn tồn sau K1 đã xử lý (`nguon_loi=PL`, 100% có bằng chứng camera + LiDAR):**
  - **4 E1 nặng ngược đầu 180°:** `s01f25/#7542` (`175.8° → 355.8°`, `cam07`), `s03f36/#7571` (`92.5° → 272.5°` + hạ đáy `-1.78 m`, `cam03`), `s04f20/#7580` (`90.4° → 270.4°`, sedan đen cách 6.2 m, 2.899 điểm, `cam07`/`cam08`), `s04f43/#7607` (`80.2° → 260.2°` + giảm nóc `h=1.77 → 1.54 m`, `cam03`).
  - **1 E4 sai lớp + tái khớp hình học:** `s01f25/#7540` (`Car → Cyclist`, người đi xe máy áo vàng 82 điểm trên `cam06`, loại bỏ 3.2 m đầu hộp rỗng, `yaw=90°`).
  - **3 E2 đáy:** `s01f25/#7533` (hạ đáy `-1.44 → -1.66 m`), `s02f48/#7567` (hạ đáy `-2.22 → -2.46 m`, hết cờ `R_DAY`), `s04f43/#7605` (nâng đáy chôn `-2.21 → -1.90 m`, hạ nóc `h=1.96 → 1.48 m`).
  - **3 E8 che khuất:** `s01f25/#7539`, `s04f20/#7587`, `s04f20/#7590` (`occluded 0 → 1`).
  - **11 E5 vật thật bỏ sót (ID `7612`–`7622`, đều đã kiểm ảnh xác nhận sau khi đặt):**
    - `s01f25`: `#7612` (`Bus`, `r=34.0 m`, 279 điểm, `cam09`), `#7613` (`Truck`, `r=44.4 m`, 109 điểm, `cam01`), `#7614`/`#7615`/`#7616` (3 `Cyclist` sau `#7546`, `r=11.9–15.5 m ≤ 30 m`, **nặng**, `cam08`), `#7617`/`#7618` (2 `Pedestrian` qua vạch kẻ đường, `r=12.5–13.1 m ≤ 30 m`, **nặng**, `cam08`).
    - `s02f48`: `#7619` (`Car` sau `#7568`, `r=37.0 m`, 41 điểm, `cam09`).
    - `s04f20`: `#7620` (`Car`, `r=40.1 m`, 73 điểm, `cam09`), `#7621` (`Car`, `r=30.9 m`, 45 điểm, `cam09`), `#7622` (`Car`, `r=37.0 m`, 34 điểm, `cam01`).
- **Kiểm chứng kỹ thuật trên `r1_L3_K2.csv`:**
  - `checks.py` (7 luật): **13 cờ / 83 hộp** (0 `R_SIZE`, 0 `R_PTS`, 0 `R_OVERLAP`, 0 `R_GROUND_GHOST`; 13 cờ còn lại đều là che khuất/1 mặt đã giải thích).
  - `prelabel.py cost r0_L3.csv r1_L3_K2.csv`: `prelabel=79`, `final=83`, `kept=51`, `edited=15`, `deleted=13`, `added=17`, `chi_phi_sua=28.4`, `tiet_kiem=0.658`.
  - `script_eval.py` (gộp L3 K1+K2 trên `r1_L3_T` & `r1_L3_K1`): `audit_so_duoc=27`, `E5=11`, `co=38`, `khop=12`, `recall=0.444`, `R_DAY` bắt 12/14 E2 (`recall=0.857`).
  - `labkit --checkpoint round-1`: `r1_L3_K2.csv` đạt 0 lỗi cấu trúc/phạm vi; `unittest`: **45/45 đạt**.

## Việc tiếp theo để thông dây chuyền (làm việc từ xa)

1. **Long (Audit Lead & K2 L1 / K1 L2):**
   - Merge `r0_L3.csv` và `r1_L3_T.csv` từ nhánh `codex/long-day24-audit` vào `main`.
   - Hoàn tất **K1 L2** (`r1_L2_K1.csv`) và **K2 L1** (`r1_L1_K2.csv` từ `r1_L1_K1.csv` của Anh).
   - Gom tất cả file `audit_log_r1_*` (gồm `L1_K1_Anh`, `L3_K1_Chung`, `L3_K2_Tra`, `L4_K1_Tra`, `L4_K2_Anh`, và phần của Long/Chung) vào `ket-qua/audit_log_r1.csv`, sau đó chạy `python -m labkit --checkpoint round-1` và `audit_report.py`.
2. **Chung (QA Lead & K2 L2):** Hoàn tất **K2 L2** (`r1_L2_K2.csv`) ngay sau khi Long xong `r1_L2_K1.csv`.
3. **Trà (Guideline Lead):** Chờ đủ `r1_L1_K2.csv` và `audit_log_r1.csv` để chốt số Slide 1 (`slide1_Tra.md`), viết `cr_form.csv` (≥3 CR có số liệu từ `script_eval`/`audit_report`), và chuẩn bị sang Vòng 2 (`schedule_r2.csv`).
4. Dọn file nháp `ket-qua/snapshots/L1_T_in_progress.csv` trước khi chốt commit nộp bài nếu không cần lưu lại.

> Tái kiểm trước hạn: snapshot nháp L1_T_in_progress.csv đã chuyển sang local/, không còn trong hồ sơ Public.
