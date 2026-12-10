> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# L3 · Kiểm lại sau tự kiểm và bàn giao lượt T

**Tác giả:** Long · **Hỗ trợ kiểm lại:** AI theo yêu cầu của Long · **Task local:** [9 / job 9](http://localhost:8080/tasks/9/jobs/9).

## Đầu vào và phạm vi

Long xác nhận đã tự kiểm và lưu. Đọc lại từ API được **73 Shape**, đủ sáu frame, không có Track/Tag. So với r0: xóa 9 ID, thêm 3 ID và chỉnh 2 hộp. Bản trước khi AI sửa và annotation backup được giữ trong `local/`, không ghi đè r0.

Đã kiểm cấu trúc toàn bộ snapshot, chạy luật trên point cloud thật, tạo bộ chiếu camera theo calibration cho sáu frame; kiểm sâu 10 ID gồm các hộp mới/chỉnh, hai cờ PCA, hai ca nền mơ hồ và Pedestrian bổ sung. Đây là hỗ trợ hoàn tất lượt tác giả, **không đại diện Chung kiểm K1 hoặc Tra kiểm K2**, cũng không chứng nhận mọi hộp đều đúng.

## Các sửa đã áp dụng qua API

| Frame / ID | Kết quả kiểm lại | Đã lưu |
| --- | --- | --- |
| s01f28 / 7550 | Camera thấy đuôi xe nhưng mũi tên sau tự kiểm chỉ về biển số/đèn hậu | Yaw 86,04° → 268,68°, khôi phục hướng về đầu xe |
| s01f28 / 7561 | Hộp Truck cắt nóc cabin; cây phía trước che một phần bánh/thân dưới | Giữ đáy −1,68915 m; top +0,50 m, h 1,4531 → 2,18915 m, z −0,594575 m; occluded=1 |
| s04f20 / 7608 | Van thùng kín chở hàng, không có dãy cửa sổ hành khách; sedan che phần dưới | Car → Truck; occluded=1; giữ hình học |
| s04f43 / 7610 | Xe đỏ che một phần người lái/xe hai bánh | occluded=1; giữ hình học, đáy còn cần xác minh |
| s01f28 / 7611 | Người đứng/dắt xe cạnh dãy xe đạp, thấy trên cam07/cam08 và có cụm điểm tương ứng | Thêm Pedestrian ở (−8,95; 4,62; −0,485), l/w/h=0,70/0,65/1,73 m, yaw=0, occluded=1; tâm cách 10,072 m |

Vật màu xám bên cạnh người đi bộ là xe phủ áo, không thêm người thứ hai. Hộp người đi bộ bao người, không bao xe đạp. Phần chân bị cây/xe che được suy luận; K1 cần đối chiếu lại đáy và hướng mặt khi kiểm.

`L3_recheck_changes.csv` có **7 dòng sửa** trên 4 hộp hiện hữu và 1 hộp thêm mới. Không đưa các dòng hỗ trợ lượt T này vào `audit_log_r1.csv` như kết quả của người kiểm khác. Không xóa thêm hộp hoặc dịch đáy/tâm chỉ vì script gắn cờ.

## Snapshot tác giả đã xuất

`snapshots/r1_L3_T.csv`: **74 hộp**, 6 frame, ID thật CVAT; SHA256 **7ae1d3ec6371588e8044dc498248431d62563362ae4f46d2a7243c07db2179b7**.

| Frame | Hộp |
| --- | ---: |
| s01f25 | 20 |
| s01f28 | 13 |
| s02f48 | 4 |
| s03f36 | 4 |
| s04f20 | 25 |
| s04f43 | 8 |
| **Tổng** | **74** |

Theo lớp: **65 Car, 5 Cyclist, 2 Pedestrian, 2 Truck, 0 Bus**. So theo ID r0→T: 9 hộp xóa, 4 hộp thêm, 1 ID cũ thay đổi. Không đồng nhất đếm ID với ghép hình học trong công cụ chi phí.

## Cờ cần K1 kiểm tiếp

Sau ghép script của nhóm có **7 luật**. Chạy trên T tạo **25 cờ**: R_DAY 15, R_CENTER_OFFSET 8, R_HEADING_PCA 2; các luật còn lại 0. Trước khi ghép hai luật mới, cùng snapshot có 17 cờ; không dùng chênh lệch này làm số lỗi tăng/giảm.

`L3_review_queue_T.csv` gắn mọi cờ với đúng snapshot/ID và số đo. Hai cờ PCA ở `s02f48/7565,7567` đã xem camera và ba view: điểm tập trung ở mặt xe nhìn thấy; không thấy căn cứ xoay trục. Giữ nguyên yaw. Cờ đáy/tâm vẫn cần xác minh nền và phần che khuất trên task; chưa tuyên bố toàn bộ là cờ nhầm hoặc lỗi thật.

## Chi phí tạm, chưa phải kết quả cuối V1

`L3_cost_T.json` lưu kết quả công cụ trên **r0 so với T**: kept=69, edited=0, deleted=10, added=5, chi phí=8,0. Theo phép ghép BEV-IoU≥0,50, hộp Truck đã đổi lớp/nới rộng không ghép được với hộp Car nhỏ ban đầu nên được tính thành xóa+thêm, dù giữ ID 7561. Vì vậy số này khác nhật ký ID (xóa 9/thêm 4/sửa 1).

Chưa dùng tỷ lệ tiết kiệm này cho Slide 1 cuối, đánh giá chất lượng hoặc cải thiện V1/V2. Khi có `r1_L3_K2.csv`, phải tính lại r0→K2 theo quy trình.

## Bàn giao tiếp

L3 đã có bản T để **Chung kiểm K1 → Tra kiểm K2 trên máy Long**. Xuất ngay sau mỗi lượt và ghi audit thật. Long tiếp tục K1 của L2 trên máy Anh, sau đó K2 của L1 khi có bản K1 từ Anh. Các báo cáo thành viên và Slide 3 vẫn chờ audit đủ nhóm và V2.
