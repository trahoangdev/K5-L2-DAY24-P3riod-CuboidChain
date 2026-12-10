> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Cổng QC Vòng 2 · Chung (`TV4`) · `r2_L4_T.csv` & `r2_L2_K1.csv`

## 1. Lượt 1 Vòng 2 (`T` cho `L4` → `ket-qua/snapshots/r2_L4_T.csv`)
- **Xuất phát từ:** `ket-qua/snapshots/r1_L4_K2.csv` (86 hộp, 84 hộp ≤ 50 m).
- **Hành động theo mục tiêu V2 của Chung:** Soát toàn bộ 13 cờ từ `ket-qua/checks.py` (7 luật) đối chiếu 7 camera + Side/BEV trên `Data-VF`, xác nhận không còn vật thiếu `E5` hay hộp ma `E6` trong các ca kiểm, đồng thời cập nhật `occluded: 0 → 1` cho **8 hộp** bị xe trước / hàng rào vàng / bụi dải phân cách che rõ trên camera (`s01f44/#51943, #51947`; `s01f47/#51964, #51965`; `s01f56/#51981, #51982`; `s04f10/#51992, #51995`).
- **Kết quả Cổng QC `checks.py` trên `r2_L4_T.csv`:** **13 cờ giữ lại có căn cứ** (`0 R_SIZE`, `0 R_PTS`, `0 R_OVERLAP`, `0 R_GROUND_GHOST`):
  - `1 R_DAY` (`s05f46/#52019`): mặt đường thật `-1,85 m` khớp đáy hộp `-1,79 m`; cờ `-0,35 m` do bồn hoa/bụi ven đường kéo `ground_z = -1,44 m` (cờ nhầm đã xác minh trên `cam06`).
  - `5 R_CENTER_OFFSET` (`s01f44/#51940, #51947, #51948`; `s01f47/#51965`; `s01f56/#51973`): đều là xe/Cyclist chỉ thấy 1 mặt hoặc che khuất phần dưới bởi bụi cây, 6 mặt ôm sát vật.
  - `7 R_HEADING_PCA` (`s01f44/#51943`; `s01f47/#51964`; `s01f56/#51981, #51982`; `s04f10/#51992, #51995`; `s05f43/#52012`): toàn bộ chỉ quét thấy 1 mặt cản trước/sau phẳng hoặc bị che (`occ=1`), hướng đầu trên camera khớp làn xe.

## 2. Lượt 2 Vòng 2 (`K1` mới cho `L2` → `ket-qua/snapshots/r2_L2_K1.csv` & `ket-qua/audit_log_r2_L2_K1_Chung.csv`)
- **Đầu vào:** `ket-qua/snapshots/r2_L2_T.csv` (67 hộp, 66 hộp ≤ 50 m; Anh chỉnh 4 hộp `#9247, #9290, #9286, #9267` so với `r1_L2_K2.csv`).
- **Phát hiện xác minh ở K1 V2 (2 dòng trong `audit_log_r2_L2_K1_Chung.csv`, `co_bi_script_co=khong`):**
  1. `s03f16/#9286` (`Cyclist`, `E3`, `nguon_loi=T`): hạ cả hộp `-0,25 m` làm `top=+0,19 m` cắt mất 8 điểm đỉnh vật lên tới `+0,46 m` → nâng `top=+0,46 m`, giữ đáy `-1,35 m` (`z=-0,445`, `h=1,81`).
  2. `s04f45/#9267` (`Car`, `E3`, `nguon_loi=T`): hạ cả hộp `-0,25 m` làm `top=-0,29 m` cắt mất 16 điểm nóc SUV tại `-0,16 m` → nâng `top=-0,12 m`, giữ đáy `-1,84 m` (`z=-0,98`, `h=1,72`).
- **Xác nhận 2 hộp còn lại Anh sửa (`s03f10/#9247`, `s04f54/#9290`) đều đạt chuẩn (`dg = -0,02 m` và `+0,04 m`).**
- **Kết quả Cổng QC `checks.py` trên `r2_L2_K1.csv`:** **7 cờ giữ lại có căn cứ** (`s02f00/#9212` bụi cây nâng nền; `#9216, #9248` PCA 1 mặt; `#9233, #9242, #9254` che khuất/1 mặt; `0 R_SIZE`, `0 R_PTS`, `0 R_OVERLAP`, `0 R_GROUND_GHOST`).
