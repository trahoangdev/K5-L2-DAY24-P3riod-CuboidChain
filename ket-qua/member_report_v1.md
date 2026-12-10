# Báo cáo cải thiện v1 · P3riod (Chốt cuối Vòng 2 · đủ 8/8 lượt)

**Người tổng hợp:** Long (cập nhật chốt đủ 8/8 lượt V2 ngày 10–11/12/2026 sau commit `9dfd6af`). Vòng 1 đủ **8/8 lượt** (`104` dòng trong `audit_log_r1.csv`). Vòng 2 đã hoàn tất **đủ 8/8 lượt kiểm** và **12/12 snapshot V2** (`28/28` snapshot toàn bộ 2 vòng trong `snapshot_inventory.csv` và `audit_status.json`), pass 100% cả 3 mốc `python -m labkit --checkpoint round-1`, `--checkpoint qc` và `--checkpoint submit`.

`audit_log_r2.csv` chuẩn 14 cột theo mẫu (gồm `co_bi_script_co`), gộp đủ **7 dòng từ 8/8 log thành viên** (`audit_merge_r2.json`: `missing_passes = []`, giảm **93,3%** số dòng lỗi so với 104 dòng Vòng 1). Bốn CR trong `cr_form.csv` (`CR-01..CR-04`) đã duyệt và áp dụng qua `guideline_v1.md`.

## Cơ sở so sánh và mức đạt mục tiêu (Chốt cuối theo Rubric)

Dùng đúng định nghĩa, đơn vị và phạm vi `≤ 50 m` đã chốt trước Vòng 2 trong `member_report_v0.md`: **số lỗi nguồn `T` trên 10 hộp** ở snapshot T cùng vòng (`10 × số lỗi / số hộp ≤ 50 m`). Tử số lấy từ đầy đủ cả hai lượt kiểm `K1` và `K2` của lô đó trong `audit_log_r2.csv` và `audit_report_r2.json`. Công thức theo `RUBRIC.md`: `mức_đạt = clamp((V2 − V1) / (mục_tiêu − V1), 0, 1)`.

| Thành viên | Chỉ số chính & đơn vị đã chốt | V1 (tử/mẫu ≤50m) | Mục tiêu V2 | V2 (tử/mẫu ≤50m) | Mức đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | ---: |
| Trà · L1 | `E3` nguồn `T` / 10 hộp | `2/75 = 0,27` | `0,00` | `0/75 = 0,00` *(đủ K1 Long + K2 Anh)* | **100%** (`1,00`) |
| Anh · L2 | `E2` nguồn `T` / 10 hộp | `3/66 = 0,45` | `0,00` | `0/66 = 0,00` *(đủ K1 Chung + K2 Long)* | **100%** (`1,00`) |
| Long · L3 | `E2` nguồn `T` / 10 hộp | `3/74 = 0,41` | `0,00` | `0/83 = 0,00` *(đủ K1 Trà + K2 Chung)* | **100%** (`1,00`) |
| Chung · L4 | `E5` nguồn `T` / 10 hộp | `5/89 = 0,56` | `0,00` | `0/84 = 0,00` *(đủ K1 Anh + K2 Trà)* | **100%** (`1,00`) |
| **Tổng nhóm** | **7 × trung bình mức đạt 4 thành viên** | — | — | **8/8 lượt V2 hoàn tất** | **100,0% (`7,00 / 7` đ)** |

- **Ghi chú trung thực về mục tiêu phụ (tổng lỗi nguồn `T` / 10 hộp) và lỗi nguồn `PL` còn lại ở V2:**
  - **Trà · L1:** Tổng lỗi nguồn `T` giảm `2/75 (0,27) → 0/75 (0,00)` (đạt đích `≤ 0,13`); lỗi nguồn `K1` ở vai K1 L3 = **`0`** (đạt đích `0`).
  - **Anh · L2:** Đạt `100%` mục tiêu chính `E2` (`3/66 → 0/66`), nhưng mục tiêu phụ tổng lỗi nguồn `T` còn `3/66 = 0,45` (chưa đạt đích phụ `≤ 0,15`) do phát sinh 3 lỗi `E3` cắt/dư nóc khi dời toàn hộp theo trục `z` (`#9286`, `#9267`, `#9247`).
  - **Long · L3:** Lỗi `E2` nguồn `T` = `0/83 (0,00)` (đạt đích `0,00`). Ba lỗi tinh chỉnh biên dọc K1 Trà ghi nhận ở L3 (`#7544`, `#7589` lỗi `E3`; `#7595` lỗi `E2`) đều thuộc `nguon_loi=PL` (hộp giữ nguyên từ pre-label chưa đụng ở T), không phải lỗi nguồn `T`.
  - **Chung · L4:** Đạt cả mục tiêu chính `E5` (`5/89 → 0/84 = 0,00`) lẫn mục tiêu phụ tổng lỗi nguồn `T` (`21/89 = 2,36 → 0/84 = 0,00 ≤ 0,50`). Ca sửa duy nhất ở L4 V2 (`s05f46/#52018`, `E3`) là nguồn `PL`.

## Vai và phần việc thay đổi

| Thành viên | T (giữ nguyên) | K1 V1 → V2 | K2 V1 → V2 |
| --- | --- | --- | --- |
| Tra | L1 | L4 → L3 | L3 → L4 |
| Anh | L2 | L1 → L4 | L4 → L1 |
| Long | L3 | L2 → L1 | L1 → L2 |
| Chung | L4 | L3 → L2 | L2 → L3 |

## Cổng QC `checks.py` và tác động của `CR-01..CR-04`

- Cả 12/12 snapshot V2 đều qua cổng QC `ket-qua/checks.py` (7 luật) trước khi chuyền và có biên bản giải trình cờ giả đi kèm (`Tra_r2_qc_gate.md`, `Long_r2_qc_gate.md`, `Long_r2_K1_L1_qc_gate.md`, `Long_r2_K2_L2_qc_gate.md`, `Chung_r2_qc_gate.md`). Số cờ giữ lại có căn cứ ở bản cuối `r2_L1..L4_K2.csv`: `L1: 10`, `L2: 7`, `L3: 13`, `L4: 13` (0 `R_SIZE`, 0 `R_PTS`, 0 `R_OVERLAP`, 0 `R_GROUND_GHOST`).
- Cả **7/7 dòng lỗi V2** đều có `co_bi_script_co = khong` (`script_eval_r2.json`: `6` ca `E3` cắt/dư nóc trong dải Bảng 4.3 `±15%` và `1` ca `E2` lệch `+0,22 m < 0,30 m`), chứng minh vì sao `CR-02` yêu cầu kiểm trực tiếp cặp biên `(bottom vs ground_z, top vs z98)` trên Side/Front thay vì chỉ dựa vào cờ tự động.

## Ba kết luận rút ra sau khi chốt đủ hai vòng

1. **Cải thiện rõ ở mọi chỉ số chính:** Cả 4 thành viên đều đưa chỉ số lỗi mục tiêu nguồn `T` về `0,00` lỗi/10 hộp (`Trà E3: 0,27→0,00`, `Anh E2: 0,45→0,00`, `Long E2: 0,41→0,00`, `Chung E5: 0,56→0,00`), tổng dòng audit giảm từ **104 dòng (V1)** xuống **7 dòng (V2, −93,3%)** và **0 lỗi `E1` ngược đầu / `E4` sai lớp / `E5` thiếu vật / `E6` hộp ma** phát sinh thêm.
2. **Tác dụng phụ cần chặn khi sửa đáy (`CR-02`):** 6/7 lỗi V2 là `E3` biên nóc (`3` ca nguồn `T` ở L2 khi dời nguyên hộp theo `z` để sửa đáy, `3` ca nguồn `PL` ở L3/L4), và không ca nào bị `R_SIZE` gắn cờ — cần giữ kỷ luật kiểm đồng thời đáy và nóc ở Side/Front.
3. **Khóa bộ nhãn `v1` nghiệm thu QC 5:** Bộ `r2_L1..L4_K2.csv` (`308` hộp `≤ 50 m`) đã đạt quyết định **`RELEASE`** ở QC 5 (`0/60` lỗi nặng/chính, `0/4` frame có E5, xem `ket-qua/decision.md`) và sẵn sàng để Coach đối chiếu Gold ẩn.
