# Báo cáo điểm yếu v0 · P3riod · Vòng 1 (đủ 8/8 lượt)

**Người tổng hợp:** Long (cập nhật bổ sung K2 L3 & mục tiêu V2 Trà ngày 10/12/2026). Đã gộp đủ **104 dòng** từ **8/8 lượt K1/K2** vào `audit_log_r1.csv` (`pass 100% labkit --checkpoint round-1`); 104/104 dòng có mã, mức và ghi chú. `audit_merge_r1.json` ghi hash từng log nguồn; không sửa lịch sử đồng đội. Các lượt kiểm từ xa được hỗ trợ phân tích camera/LiDAR từ CSV trên `Data-VF`.

## Bảng 1 · Lỗi theo tác giả, chỉ tính `nguon_loi=T`

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng đang ghi nhận |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trà · L1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Anh · L2 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| Long · L3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Chung · L4 | 3 | 1 | 3 | 4 | 5 | 0 | 3 | 2 | 21 |

Số 0 nghĩa là **chưa có dòng tương ứng** trong các lượt đã nhận, không chứng minh không còn lỗi. L1/L2/L4 đã có K2; L3 chưa có K2. Không quy lỗi nguồn `PL` hoặc `K1` cho tác giả. Theo `audit_report.py`, các lỗi nguồn T được gộp theo round/lat/frame/ID/mã/nguồn trước khi đếm.

## Bảng 2 · K1 bỏ lọt và gây thêm

| K1 | Phần việc | Bỏ lọt `T/PL` xác nhận ở K2 | Lỗi nguồn `K1` gây thêm | Độ phủ |
| --- | --- | --- | --- | --- |
| Trà | L4 | 2: E2 ×1, E7 ×1 | 1: E2 ×1, ID 52038 | Đã có K2 Anh |
| Anh | L1 | 0 dòng mới | 0 dòng mới | Đã có K2 Long, 75 hộp giữ nguyên |
| Long | L2 | 11: E1 ×3, E2 ×5, E3 ×1, E4 ×2 | 0 dòng nguồn K1 | Đã có K2 Chung, 67 ID giữ nguyên |
| Chung | L3 | 22: E1 ×4, E2 ×3, E4 ×1, E5 ×11, E8 ×3 | 0 dòng nguồn K1 | Đã có K2 Trà, 83 hộp (72 ID gốc + 11 E5) |

## Điểm yếu và hành động V2

Lượt T của Long đã ghi nhận **3 E2 nguồn T** trong log K1 L3 của Chung; đây là điểm yếu hiện có bằng chứng. Long sẽ kiểm `bottom=z−h/2` với nền cục bộ trên LiDAR Side/Front và camera cho từng vật trong sáu frame L3 ở V2, đặt mục tiêu **0 E2 nguồn T**. Số V2 và tỷ lệ trên số hộp V2 sẽ điền sau khi có snapshot/audit V2.

**Chung đã chốt mục tiêu V2:** Điểm yếu là thiếu vật E5 nguồn T: **5/21 lỗi nguồn T**, tương đương `10 × 5 / 89 = 0,56` lỗi E5 trên 10 hộp trong 89 hộp ≤50 m của `r1_L4_T.csv` (91 hộp tổng). Ở V2, Chung quét đủ **7 ảnh camera mỗi frame L4** và chạy cổng QC `checks.py` trước khi lưu `r2_L4_T.csv`. Mục tiêu: **0,00 lỗi E5/10 hộp**; tổng lỗi nguồn T từ `10 × 21 / 89 = 2,36` xuống **≤0,50 lỗi/10 hộp**. Mẫu số V2 sẽ dùng số hộp ≤50 m của snapshot T V2 thực tế, không mặc định là 89.

**Anh đã chốt mục tiêu V2:** Điểm yếu là sai đáy `E2` nguồn `T`: **3/4 lỗi nguồn `T`** (cộng 1 `E3`), tương đương `10 × 3 / 66 = 0,45` lỗi `E2` trên 10 hộp (tổng lỗi nguồn `T`: `10 × 4 / 66 = 0,61` lỗi/10 hộp trong 66 hộp ≤50 m của `r1_L2_T.csv`; `s04f54/9291` ở 54,331 m ngoài phạm vi). Ở V2, Anh chạy bắt buộc cổng QC `ket-qua/checks.py` trước khi lưu `r2_L2_T.csv`, đối chiếu trực tiếp `bottom = z − h/2` với hàng điểm nền cục bộ ở view Side cho toàn bộ hộp bị cờ `R_DAY`/`R_SIZE` (ưu tiên Cyclist và xe xa/che khuất). Mục tiêu: giảm `E2` nguồn `T` từ `0,45` xuống **`0,00` lỗi `E2`/10 hộp** (tổng lỗi nguồn `T` từ `0,61` xuống **`≤0,15` lỗi/10 hộp**; mẫu số V2 dùng số hộp ≤50 m thực tế của `r2_L2_T.csv`).

**Trà đã chốt mục tiêu V2:** Điểm yếu ở lượt T là lỗi kích thước chiều cao/cắt nóc `E3` trên xe lớn (`Truck`/`Bus`) nguồn `T`: **2/2 lỗi nguồn `T`** (`s05f44/#7648` thiếu `+0,40 m` nóc thùng xe tải và `s02f02/#7573` thiếu `+0,15 m` nóc xe buýt), tương đương `10 × 2 / 75 = 0,27` lỗi `E3`/10 hộp (tổng lỗi nguồn `T`: `0,27` lỗi/10 hộp trên 75 hộp `≤ 50 m` của `r1_L1_T.csv`); đồng thời ở vai K1 L4 phát sinh `1` lỗi `E2` nguồn `K1` trên hộp mới thêm (`s01f44/#52038` chìm đáy `-0,135 m` và cắt đỉnh đầu). Ở V2, Trà áp dụng `CR-02` và `CR-03`: chạy bắt buộc cổng QC `ket-qua/checks.py` trước khi lưu `r2_L1_T.csv` (và mọi lượt K1 L3 / K2 L4), đồng thời đo đồng thời cặp biên `(bottom vs ground_z, top vs z98)` trên Side/Front cho 100% hộp `Truck`/`Bus`/`Cyclist` và hộp mới thêm. Mục tiêu: giảm `E3` nguồn `T` từ `0,27` xuống **`0,00` lỗi `E3`/10 hộp** (tổng lỗi nguồn `T` từ `0,27` xuống **`≤ 0,13` lỗi/10 hộp**, mẫu số dùng số hộp `≤ 50 m` thực tế của `r2_L1_T.csv`) và **`0` lỗi nguồn `K1`** ở lượt K1 V2 cho L3. Đã lập `ket-qua/cr_form.csv` (4 CR `CR-01..CR-04`) và `ket-qua/guideline_v1.md` cho toàn đội chạy V2.

## Ca cần xác minh trước khi dùng bảng làm kết luận chất lượng

- Log K1 L1 của Anh có `s03f44/7585` mã E2 nhưng ghi chênh đáy **0,24 m**, dưới ngưỡng **>0,30 m** của guideline. Đây là tinh chỉnh hình học có bằng chứng, mã lỗi cần người ghi xác nhận.
- Cùng log có `s05f44/7648` và `s02f02/7573` mã E3: mức chỉnh `h` lần lượt 2,85→3,25 m và 3,05→3,20 m. Chỉ từ các con số này chưa chứng minh sai chiều **>15%**; cần so kích thước vật hoặc Bảng 4.3. Giữ nguyên ba dòng nguồn trong audit gộp để không làm mất lịch sử.
- K2 L2 của Chung đã xác minh và sửa `s03f10/9284` (Cyclist khuất sau bụi: E2/E3), cùng 9 dòng lỗi khác; `r1_L2_K2.csv` giữ đủ 67 ID. `s04f54/9291` có tâm 54,331 m, ngoài phạm vi ≤50 m, vẫn giữ nguyên snapshot tác giả. Không biến các cờ script chưa được xác minh thành lỗi.

Nguồn số: `audit_log_r1.csv`, `audit_report_r1.json`, `audit_status.json`, `Long_round1_handoff.md`. Báo cáo này chỉ là phản hồi theo bằng chứng, không xếp hạng thành viên.
