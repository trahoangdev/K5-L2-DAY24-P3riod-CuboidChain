# Điểm yếu v0 · bản tự phân xử

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguyên văn nguồn và replacement_row trong audit_corrections.json. Không còn ca treo; không giả chữ ký Coach.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tra | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Anh | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| Long | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Chung | 3 | 1 | 3 | 4 | 5 | 0 | 3 | 2 | 21 |

Mục tiêu ghi trước V2 vẫn giữ nguyên: Tra E3→0, Anh E2→0, Long E2→0, Chung E5→0 lỗi/10 hộp. Không tạo mục tiêu mới hồi tố. Hai ca cắt nóc L1 không vượt ngưỡng E3 gốc nên baseline Tra sau phân xử bằng 0; giữ nguyên mục tiêu 0, đóng góp cải thiện bằng 0 theo rubric.

Hành động: kiểm đồng thời đáy/nóc; đo nền cục bộ; kiểm Side/Front; quét 7 camera và chạy cổng QC. Tất cả đã có đủ 8/8 log và snapshot. Số 0 chỉ là không có lỗi theo định nghĩa và nhật ký đã đối soát, không chứng minh toàn lô đúng.

| K1 | Mã lọt tới K2 | Số lỗi |
| --- | --- | --- |
| Chung | E1 | 4 |
| Chung | E2 | 1 |
| Chung | E3 | 1 |
| Chung | E4 | 1 |
| Chung | E5 | 11 |
| Chung | E8 | 3 |
| Long | E1 | 3 |
| Long | E2 | 5 |
| Long | E3 | 1 |
| Long | E4 | 2 |
| Tra | E7 | 1 |

Nguồn PL/K1 không quy thành lỗi do tác giả. #52038 chỉ là tinh chỉnh dưới ngưỡng E2; #7605 đổi E2 thành E3 có số đo; log riêng của đồng đội không bị sửa.
