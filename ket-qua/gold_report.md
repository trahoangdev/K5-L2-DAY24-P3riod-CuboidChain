# Gold report · chưa có kết quả Coach

**Trạng thái: chờ Coach mở Gold.** Chưa hoàn thành phần 23 điểm đối chiếu Gold. Không lấy audit nội bộ thay Gold; không sử dụng Gold ngoài buổi.

Bộ khóa: snapshot_lock.json, commit `9dfd6af1e69069e2e72ffd19a88befef82b9c894`, 308 hộp trong 50 m.

| Lớp | Hộp v1 ≤50 m | Gold / TP / FP / FN / F1 |
| --- | ---: | --- |
| Car | 238 | Chờ bảng Coach |
| Truck | 22 | Chờ bảng Coach |
| Bus | 4 | Chờ bảng Coach |
| Pedestrian | 7 | Chờ bảng Coach |
| Cyclist | 37 | Chờ bảng Coach |

Chờ điền từ bảng Coach: F1 từng lớp và trọng số theo số hộp Gold; số ca yaw >90°; sai số đáy TB; sai số tương đối kích thước TB; chuyển tiếp bắt thật/gây thêm/bỏ lọt. Không điền 0 cho giá trị chưa biết.

## Ba nhận xét nội bộ để chuẩn bị đối chiếu (chưa phải nhận xét Gold)

1. Sau đối soát, vòng 1 ghi 13 E1, 24 E2, 16 E5; rủi ro thiếu vật cần kiểm độc lập ngoài hộp.

2. Ca s03f10/#9247 ở V2: T nâng hộp nhưng giữ h=2,386 m; K2 sửa h=1,958 m. Đây là audit nội bộ về sửa đáy ảnh hưởng nóc; Gold mới xác nhận đúng→sai/sai→đúng.

3. 11 vật E5 ở L3 chỉ được thêm tại K2 vòng 1. Cần dùng Gold để tìm ca cả chuỗi giữ nguyên mà vẫn sai; hiện chưa có ca Gold như vậy để kết luận.

Đã rút kết luận cũ '1 ca K1 gây E2 #52038' vì độ lệch 0,135 m chưa vượt ngưỡng. Toàn bộ ghi chép nguồn vẫn trong audit_corrections.json và log thành viên.
