# Báo cáo cải thiện v1 · P3riod

**Người tổng hợp:** Long · **Trạng thái ngày 10/12/2026:** Vòng 1 đủ 8/8 lượt, 104 dòng audit. Vòng 2 hiện có 5/8 log kiểm và 9/12 snapshot; ba lượt còn thiếu là K2 L1 (Anh), K1 L3 (Trà), K2 L3 (Chung). Các số V2 dưới đây là tạm thời; thiếu lượt kiểm không được coi là 0 lỗi.

`audit_log_r2.csv` có 14 cột theo mẫu, gồm `co_bi_script_co`, hiện gộp 4 dòng từ 5 log thành viên. `audit_merge_r2.json` ghi nguồn và lượt thiếu. Bốn CR trong `cr_form.csv` đã duyệt và áp dụng qua `guideline_v1.md`.

## Cơ sở so sánh và mức đạt mục tiêu

Dùng định nghĩa và phạm vi ≤50 m đã chốt trong `member_report_v0.md`. Đơn vị là lỗi nguồn `T` trên 10 hộp ở snapshot T cùng vòng: `10 × số lỗi / số hộp`. Tử số lấy từ audit K1 và K2 của đúng lô; lô thiếu K2 chưa được chốt.

| Thành viên | Chỉ số & đơn vị đã chốt | V1 (tử/mẫu) | Mục tiêu V2 chốt trước vòng 2 | V2 (tử/mẫu) | Mức đạt mục tiêu |
| --- | --- | --- | --- | --- | --- |
| Trà · L1 | E3 nguồn T / 10 hộp | 2/75 = 0,27 | 0,00 | 0/75 ở K1; chờ K2 Anh | Chưa chốt |
| Anh · L2 | E2 nguồn T / 10 hộp | 3/66 = 0,45 | 0,00 | 0/66 sau đủ K1+K2 | Đạt mục tiêu E2 |
| Long · L3 | E2 nguồn T / 10 hộp | 3/74 = 0,41 | 0,00 | Chờ K1 Trà và K2 Chung; mẫu số 83 | Chưa chốt |
| Chung · L4 | E5 nguồn T / 10 hộp | 5/89 = 0,56 | 0,00 | 0/84 sau đủ K1+K2 | Đạt mục tiêu E5 |

Mục tiêu phụ tổng lỗi nguồn T/10 hộp: Trà V1 `2/75=0,27`, đích `≤0,13`, chờ K2; Anh V1 `4/66=0,61`, đích `≤0,15`, V2 `3/66=0,45` nên chưa đạt; Chung V1 `21/89=2,36`, đích `≤0,50`, V2 `0/84=0,00` nên đạt. Long ưu tiên E2=0, chưa có log L3 để chấm. Theo rubric: `mức_đạt = clamp((V2 − V1)/(mục_tiêu − V1), 0, 1)`. Điểm nhóm là `7 × trung bình mức_đạt của cả 4 người`; chưa báo điểm khi thiếu K2 L1/L3.

## Vai và phần việc thay đổi

| Thành viên | T (giữ nguyên) | K1 V1 → V2 | K2 V1 → V2 |
| --- | --- | --- | --- |
| Tra | L1 | L4 → L3 | L3 → L4 |
| Anh | L2 | L1 → L4 | L4 → L1 |
| Long | L3 | L2 → L1 | L1 → L2 |
| Chung | L4 | L3 → L2 | L2 → L3 |

## Cổng QC và CR

L2 K1 phát hiện hai lỗi `E3` nguồn T khi Anh hạ hộp `#9286,#9267` mà cắt nóc. K2 Long phát hiện thêm một `E3` nguồn T ở `#9247`: lượt T nâng toàn hộp 0,25 m khiến nóc vượt cụm điểm LiDAR khoảng 0,53 m; K2 giữ đáy sát nền và hạ nóc. Cả ba lỗi không được script cờ (`co_bi_script_co=khong`). Đây là bằng chứng cần kiểm cả đáy và nóc theo `CR-02`: E2 giảm về 0 nhưng tổng lỗi nguồn T vẫn `3/66`.

L3 T của Long giữ 83 ID từ cuối Vòng 1, quét 7 camera và BEV sáu frame; `checks.py` báo 13 cờ. Hai cờ `R_DAY` ở `s04f20/#7587,#7590` được nêu rõ để Trà kiểm độc lập. L1 K1 có 10 cờ như lượt T của Trà. L2 K2 có 7 cờ; lỗi `#9247` không được script phát hiện. Biên bản QC gắn từng snapshot chứa chi tiết; một cờ không tự trở thành một dòng lỗi audit.

## Ba kết luận cần điền sau khi đo

1. E2 nguồn T của Anh đã giảm từ 3/66 xuống 0/66; E5 nguồn T của Chung giảm từ 5/89 xuống 0/84. Tổng lỗi nguồn T của Anh còn 3/66 do E3.
2. L4 K1/K2 có 1 lỗi `E3` nguồn `PL` ở K1, 0 lỗi K2. L2 K1/K2 có 3 lỗi `E3` nguồn T, trong đó một ca K2 phát hiện sau K1. L1 mới có K1 Long (0 dòng); L3 chờ cả hai lượt kiểm. Không so số lỗi K1 thô giữa lô khác nhau.
3. `CR-01..CR-04` đã duyệt; `CR-02` cần thực thi kỹ hơn ở L2 vì script không phát hiện ba lỗi E3. Tác động của CR đối với Trà/Long chỉ kết luận sau K2 L1/L3.

```powershell
$env:PYTHONUTF8 = '1'
./.venv/Scripts/python.exe scripts/merge_audit_r2.py
./.venv/Scripts/python.exe scripts/long_audit_status.py
./.venv/Scripts/python.exe scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
```

Chỉ khóa v1 sau khi đủ `r2_L1..L4_K2.csv` và chạy `scripts/script_eval.py --round 2`; dùng cùng bộ đó cho QC5 và Gold.
