# Gold report · nguồn Data-VF đã xác nhận

Theo người nộp, Labcoach xác nhận dùng lại Data-VF và yêu cầu tự làm. Nhóm đã tự kiểm trực tiếp với dữ liệu và ghi số đo; không tiếp tục chờ xác nhận nguồn.

Gói đã kiểm có 300 BIN, 2100 ảnh và 5 calib.json; không có annotation cuboid tham chiếu độc lập để ghép cặp. Vì vậy các chỉ số cần Gold dưới đây ghi **N/A**, không dùng nhãn nhóm tự so với chính nó để tạo F1.

| Chỉ số yêu cầu | Kết quả |
| --- | --- |
| TP/FP/FN, F1 từng lớp, Weighted F1 | N/A — thiếu annotation tham chiếu độc lập |
| Ca yaw >90° so Gold | N/A |
| Sai số đáy/kích thước trung bình so Gold | N/A |
| Chuyển tiếp đúng/sai theo Gold | N/A |

| Lớp | Hộp nhóm trong 50 m |
| --- | --- |
| Car | 238 |
| Truck | 22 |
| Bus | 4 |
| Pedestrian | 7 |
| Cyclist | 37 |

## Ba nhận xét có số từ tự kiểm dữ liệu (không phải số đo Gold)

1. Vòng 1 sau phân xử có 98 dòng lỗi, trong đó 16 E5; riêng L3 có 11 vật được thêm ở K2. Kiểm ngoài hộp là cần thiết, không suy thiếu vật từ riêng số hộp giảm.

2. s03f10/#9247 vòng 2 có h=2,386→1,958 m (21,86% theo hộp sau sửa), script không bắt; cần kiểm cả đáy và nóc khi dời z. Đây là số audit, chưa xác nhận chuyển tiếp so Gold.

3. r0 có 328 hộp, 210 hộp ≤30 m; v1 có 311 hộp tổng, 206 hộp ≤30 m. Tự kiểm QC lấy 60 hộp và quét 4 frame không phát hiện E5 theo nhật ký. Các số này không phải bằng chứng F1=1 hoặc toàn lô không còn lỗi.

Không có dữ liệu Gold ngoài buổi trong fork. File này hoàn tất phần khai báo nguồn, số tự kiểm và giới hạn; chưa tạo ra 23 điểm Gold khi không có cơ sở đo.
