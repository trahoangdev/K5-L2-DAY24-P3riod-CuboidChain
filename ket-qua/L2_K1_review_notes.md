> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# L2 · Chuẩn bị kiểm K1 cho Long từ snapshot tác giả

> **Cập nhật 10/12/2026:** K1 đã được thực hiện từ CSV + Data-VF local, xuất `snapshots/r1_L2_K1.csv` (67 hộp) và `audit_log_r1_L2_K1_Long.csv` (13 dòng). Phần dưới là **ghi chú tiền kiểm trước khi sửa**, giữ để đối chiếu lịch sử; kết quả bàn giao mới nhất ở `Long_round1_handoff.md`.

**Tác giả L2:** Anh · **K1 theo lịch:** Long · **Task:** 53 trên CVAT máy Anh.

Đã nhận `snapshots/r1_L2_T.csv` qua Git, SHA256 **ddc52a82ea2bdf73805c2312d828f99db0ded6e3a5690cf09caec5da356559e5**. Có **67 dòng**, gồm 66 hộp tâm trong 50 m; `s04f54/9291` ở 54,331 m nên không nằm trong tập chạy luật ≤50 m. Giữ nguyên snapshot nguồn.

Đã dựng bộ chiếu 7 camera + BEV cho đủ sáu frame tại `local/camera_L2_T/`, kiểm sâu 10 ID trên camera và ba view LiDAR. Có **21 cờ** trên 66 hộp: R_DAY 12, R_CENTER_OFFSET 6, R_HEADING_PCA 2, R_SIZE 1; xem `L2_K1_flags.csv`. Đây là kiểm từ bản xuất, **chưa sửa/lưu task 53 và chưa xuất r1_L2_K1.csv**. Không tạo task L2 khác trên máy Long.

## Các ca Long cần mở trên máy Anh

| Frame / ID | Quan sát đã kiểm | Việc cần làm ở task |
| --- | --- | --- |
| s03f16 / 9256 · Truck | Camera05/06 thấy xe tải thùng hở thật. Hộp hiện h≈1,41 m; các điểm cabin vươn lên khoảng z≈+0,2 đến +0,3 m và bánh xuống gần −1,6 m, vượt mặt trên/dưới hộp | Ưu tiên căn lại h/z bằng Side/Front và camera, bao cả cabin/bánh. Đừng chỉ dời cả hộp: chiều cao hiện có dấu hiệu thiếu. Xác minh nền tại xe trước khi chốt E2/E3 |
| s03f10 / 9284 · Cyclist | Hộp tác giả thêm mới l≈1,181 m, h≈1,224 m. Script gắn R_SIZE; phần dưới vật bị cây che, đáy −1,195 m so với nền ước lượng khoảng −1,80 m | Kiểm có đủ xe+người hay chỉ phần nhìn thấy; suy phần bị che có căn cứ, xác minh lớp và nền/vỉa hè. Không hạ theo ground_estimate một cách tự động |
| s03f16 / 9287 · Cyclist | Đáy ≈−0,772 m, nền ước lượng ≈−1,14 m; camera cho thấy bánh ở sát mép dưới hộp. Hướng đầu sau chỉnh có căn cứ từ đầu xe/chiều người lái | So đáy với mặt nền trực tiếp; nếu cần nới xuống thì giữ mặt trên đã khớp đầu người. Không tự đảo yaw thêm 180° |
| s02f00 / 9216 · Car | R_HEADING_PCA/R_CENTER_OFFSET; điểm chủ yếu trên mặt sau, camera cho thấy xe đi theo làn, một phần bị xe gần hơn che | Không xoay/dịch tâm để ép đám điểm vào giữa; kiểm trục toàn xe và phần khuất trước khi quyết định E1/E7 |
| s03f10 / 9248 · Car | Cờ PCA/offset, cloud chỉ có ít điểm vùng cao; ảnh camera có xe gần che hộp phía sau. occluded=1 đã có | Xác định đúng vật theo khoảng cách LiDAR, không dùng mép xe gần trong ảnh làm ranh giới của hộp xa |
| s04f45 / 9289 · Car | Tâm cách khoảng 41,46 m; ít hàng điểm, phần dưới bị dải phân cách che; cờ đáy cần xác minh nền đúng làn | Giữ ghi chú che khuất, kiểm lại z/h khi có đủ dấu hiệu; chưa kết luận E2 chỉ từ một đường nền ước lượng |

## Các chỉnh hướng đã kiểm, không đảo lại theo PCA

- `s02f18/9229`: scooter và người lái có đầu xe/bánh trước phù hợp yaw≈26,72° sau tác giả sửa.
- `s03f16/9263`: hướng mũi xe đạp phù hợp yaw≈337,30°; cần đối chiếu tư thế ngồi/đứng nếu phân vân Cyclist với người dắt xe, không đổi lớp chỉ vì một ảnh nhỏ.
- `s03f10/9247`: camera xác nhận xe tải chở hàng; giữ nhận diện Truck, kiểm tiếp sáu mặt và che khuất.

Các ghi chú trên chưa phải log lỗi đã chốt. Khi Long mở task trên máy Anh: xác minh từng ca, sửa/lưu; ghi `luot=2`, `nguoi_kiem=Long`, `tac_gia=Anh`, `da_sua=co/khong`, mã/mức/bằng chứng và nguồn `T/PL` theo đối chiếu r0. Với lỗi còn mơ hồ về nguồn, chưa tự quy cho tác giả. Xuất `r1_L2_K1.csv` sau khi hoàn tất, trước khi Chung kiểm K2.
