# Điểm yếu v0 · số vòng 1 sau đối soát

Hậu kiểm ngày 11/12/2026: log nguồn giữ nguyên 104 dòng vòng 1 và 7 dòng vòng 2. Sau đối soát: **97 / 1 dòng** dùng đo; **5 tinh chỉnh** và **8 ca chờ phân xử** nằm trong `audit_corrections.json`. Không coi cờ script, số dòng audit hoặc việc giữ nguyên nhãn là kết quả Gold.

Đủ 8/8 log và 16/16 snapshot vòng 1. Số 0 chỉ là không có dòng lỗi trong mẫu đã đối soát; không chứng minh nhãn đúng.

## Lỗi nguồn T

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tra | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Anh | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| Long | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Chung | 3 | 1 | 3 | 4 | 5 | 0 | 3 | 2 | 21 |

## Lỗi bỏ lọt theo K1

| K1 | Mã lỗi lọt tới K2 | Số lỗi |
| --- | --- | ---: |
| Chung | E1 | 4 |
| Chung | E2 | 1 |
| Chung | E4 | 1 |
| Chung | E5 | 11 |
| Chung | E8 | 3 |
| Long | E1 | 3 |
| Long | E2 | 5 |
| Long | E3 | 1 |
| Long | E4 | 2 |
| Tra | E7 | 1 |

Không còn tính #52038 là K1 gây E2: độ lệch đáy 0,135 m chưa vượt 0,30 m. Thao tác tinh chỉnh và dấu vết K1/K2 vẫn giữ trong nguồn.

## Điểm yếu và hành động V2

| Thành viên | Điểm yếu/mục tiêu đã ghi trước V2 | Trạng thái hậu kiểm |
| --- | --- | --- |
| Tra | 2 E3/75 hộp; đích 0 E3/10 hộp | 2 ca E3 chờ phân xử; tạm tính đóng góp 0 theo mục thiếu số liệu của rubric |
| Anh | 3 E2/66 hộp; đích 0 E2/10 hộp | Baseline 0,4545 lỗi/10 hộp |
| Long | 3 E2/74 hộp; đích 0 E2/10 hộp | Baseline 0,4054 lỗi/10 hộp |
| Chung | 5 E5/89 hộp; đích 0 E5/10 hộp | Baseline 0,5618 lỗi/10 hộp |

Hành động đã ghi: Tra kiểm bottom/top-z98 trên Side/Front; Anh kiểm nền cục bộ và cổng QC; Long đo đáy từng vật; Chung quét 7 camera/frame và cổng QC. Đây là mục tiêu nhóm ghi trong lịch sử Git trước V2; số của Tra còn chờ phân xử, không tạo lại mục tiêu để tăng điểm.

## Ca cần xác minh

Xem `audit_corrections.json` và `submission_status.md`. Các ca chờ không bị xóa khỏi log gốc, không tính như lỗi đã xác nhận.
