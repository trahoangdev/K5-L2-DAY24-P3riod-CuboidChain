# Gold report · nguồn Data-VF đã xác nhận

Theo người nộp, Labcoach xác nhận dùng lại Data-VF và yêu cầu tự làm. Nhóm đã tự kiểm trực tiếp với dữ liệu và ghi số đo; không tiếp tục chờ xác nhận nguồn.

Gói đã kiểm có 300 BIN, 2100 ảnh và 5 calib.json; không có annotation cuboid tham chiếu độc lập để ghép cặp. Vì vậy các chỉ số cần Gold dưới đây ghi **N/A**, không dùng nhãn nhóm tự so với chính nó để tạo F1.

## Kiểm tra lại khả năng tự làm từ Data-VF · 11/12/2026

Đã kiểm toàn bộ ZIP và cây thư mục giải nén, không chỉ danh sách phần mở rộng: **2.405/2.405 tệp khớp dung lượng và CRC32**, không có tệp bổ sung; 5 JSON chỉ có meta_info, calib, note và ma trận camera, không chứa danh sách vật/cuboid. SHA256 ZIP: `d480cecea787435bc5abd904ae653447d811ff64b68bd637f72555d52410ca6f`. Metadata kiểm nguồn lưu riêng trong local/, không thuộc bộ nộp. Không đưa nội dung ảnh/BIN hay annotation riêng lên fork.

Căn cứ yêu cầu: [SUBMISSION.md](../SUBMISSION.md) quy định gold_report chỉ ghi số từ bảng Coach chiếu; [T8 của hướng dẫn lab](../docs/lab-day24.html#kich-ban) và [T7–T9](../ngay-24/lab-24.md#t7t9--nghiệm-thu-và-bàn-giao) mô tả Coach so bộ K2 vòng 2 đã khóa rồi công bố F1/hình học/chuyển tiếp. Lời xác nhận dùng Data-VF và tự làm đã được ghi nhận; chưa có chỉ dẫn cụ thể thay bảng Coach bằng bộ nhãn tự dựng.

Có thể tạo một bộ nhãn tham chiếu mới bằng gán nhãn độc lập và kiểm định trên toàn bộ 24 frame. Tuy nhiên đó là sản phẩm cần làm/kiểm riêng, không tự trở thành Gold của Coach. r0 là dự đoán máy; r2_K2 là nhãn đang được chấm; ref_one.json dùng để so cấu hình lấy từ chính r2_K2. Không nguồn nào cung cấp mẫu số số vật thật, FN hay kích thước/hướng chuẩn độc lập để điền điểm Gold.

| Chỉ số yêu cầu | Kết quả |
| --- | --- |
| TP/FP/FN, F1 từng lớp, Weighted F1 | N/A — thiếu annotation tham chiếu độc lập |
| Ca yaw >90° so Gold | N/A |
| Sai số đáy/kích thước trung bình so Gold | N/A |
| Chuyển tiếp đúng/sai theo Gold | N/A |

N/A nghĩa là **chưa đo được**, không phải 0 lỗi hay F1=0. Không dùng ground heuristic/z98 để thay sai số với Gold vì điểm nền/vật che không cung cấp đầy đủ biên vật thật.

## Phương pháp khi có dữ liệu đo đủ

Giữ nguyên bộ r2_L1..L4_K2 đã khóa (khóa ghi tại decision.md), ROI ≤50 m. Theo [RUBRIC](../RUBRIC.md#đối-chiếu-gold): ghép một-một đúng frame/lớp ở BEV-IoU ≥0,50; TP là cặp ghép, FP là nhãn dư, FN là vật tham chiếu chưa ghép. F1=2TP/(2TP+FP+FN); Weighted F1 cân theo số vật Gold từng lớp. Cặp IoU [0,50;0,70) vẫn tính TP cho F1 và ghi E7 khi đánh giá hình học. Đếm góc lệch yaw >90°; trung bình sai đáy và trung bình sai tương đối lớn nhất của l/w/h. Chuyển tiếp T→K1 và K1→K2 phải đo từng bản với cùng reference, không dùng thay đổi ID/số hộp làm đúng/sai. Hiện không có reference hoặc bảng kết quả đủ để thực hiện bước này.

Tái lập kiểm nguồn: `python scripts/gold_source_audit.py --archive "Data-VF.zip" --data-vf "THU_MUC_DATA_VF" --out local/submission_support/source_inventory.json`. Công cụ chỉ đọc, kiểm size/CRC, ghi metadata và đánh dấu tệp không phân loại để kiểm tiếp; không trích dữ liệu hay sinh nhãn Gold.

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
