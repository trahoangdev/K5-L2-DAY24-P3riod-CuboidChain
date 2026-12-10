# Báo cáo điểm yếu v0 · P3riod · tạm tính Vòng 1

**Người tổng hợp:** Long · **Ngày:** 10/12/2026. Đã gộp 71 dòng từ 6 lượt K1/K2 vào `audit_log_r1.csv`; 71/71 dòng có mã, mức và ghi chú. Còn thiếu K2 L2 (Chung) và K2 L3 (Trà), nên đây là số đã ghi nhận, **chưa phải kết quả vòng 1 cuối**. `audit_merge_r1.json` ghi hash từng log nguồn; không sửa lịch sử đồng đội. Các lượt kiểm Long được hỗ trợ phân tích camera/LiDAR từ CSV ở máy Long, không được xuất từ task CVAT máy thành viên khác.

## Bảng 1 · Lỗi theo tác giả, chỉ tính `nguon_loi=T`

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng đang ghi nhận |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trà · L1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Anh · L2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Long · L3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Chung · L4 | 3 | 1 | 3 | 4 | 5 | 0 | 3 | 2 | 21 |

Số 0 nghĩa là **chưa có dòng tương ứng** trong các lượt đã nhận, không chứng minh không còn lỗi. L1/L4 đã có K2; L2/L3 chưa có K2. Không quy lỗi nguồn `PL` hoặc `K1` cho tác giả. Theo `audit_report.py`, các lỗi nguồn T được gộp theo round/lat/frame/ID/mã/nguồn trước khi đếm.

## Bảng 2 · K1 bỏ lọt và gây thêm

| K1 | Phần việc | Bỏ lọt `T/PL` xác nhận ở K2 | Lỗi nguồn `K1` gây thêm | Độ phủ |
| --- | --- | --- | --- | --- |
| Trà | L4 | 2: E2 ×1, E7 ×1 | 1: E2 ×1, ID 52038 | Đã có K2 Anh |
| Anh | L1 | 0 dòng mới | 0 dòng mới | Đã có K2 Long, 75 hộp giữ nguyên |
| Long | L2 | Chưa đo | Chưa đo | Chờ K2 Chung |
| Chung | L3 | Chưa đo | Chưa đo | Chờ K2 Trà |

## Điểm yếu và hành động V2

Lượt T của Long đã ghi nhận **3 E2 nguồn T** trong log K1 L3 của Chung; đây là điểm yếu hiện có bằng chứng. Long sẽ kiểm `bottom=z−h/2` với nền cục bộ trên LiDAR Side/Front và camera cho từng vật trong sáu frame L3 ở V2, đặt mục tiêu **0 E2 nguồn T**. Số V2 và tỷ lệ trên số hộp V2 sẽ điền sau khi có snapshot/audit V2.

Trà, Anh và Chung cần tự chốt hành động cùng mục tiêu theo lỗi V1 của mình. Không tự chọn thay người khác; bảng trên cung cấp số làm cơ sở thảo luận. Chưa có CR được duyệt; giữ nguyên guideline v0.

## Ca cần xác minh trước khi dùng bảng làm kết luận chất lượng

- Log K1 L1 của Anh có `s03f44/7585` mã E2 nhưng ghi chênh đáy **0,24 m**, dưới ngưỡng **>0,30 m** của guideline. Đây là tinh chỉnh hình học có bằng chứng, mã lỗi cần người ghi xác nhận.
- Cùng log có `s05f44/7648` và `s02f02/7573` mã E3: mức chỉnh `h` lần lượt 2,85→3,25 m và 3,05→3,20 m. Chỉ từ các con số này chưa chứng minh sai chiều **>15%**; cần so kích thước vật hoặc Bảng 4.3. Giữ nguyên ba dòng nguồn trong audit gộp để không làm mất lịch sử.
- K1 L2 còn cờ `s03f10/9284` (Cyclist khuất sau bụi, chưa chắc lớp/kích thước) và các cờ nền ở vật bị che. Không biến cờ script thành lỗi xác minh. `s04f54/9291` có tâm 54,331 m, ngoài phạm vi ≤50 m, vẫn giữ nguyên snapshot tác giả.

Nguồn số: `audit_log_r1.csv`, `audit_report_r1.json`, `audit_status.json`, `Long_round1_handoff.md`. Báo cáo này chỉ là phản hồi theo bằng chứng, không xếp hạng thành viên.
