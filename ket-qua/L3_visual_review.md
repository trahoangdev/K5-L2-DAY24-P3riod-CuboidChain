> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# L3 · Ghi chú xem sơ bộ camera và LiDAR

**Long · Mốc lịch sử trước tự kiểm:** sàng lọc ca cần kiểm, không phải nhật ký K1/K2. Bản T hiện đã xuất sau tự kiểm và AI kiểm lại; xem `L3_recheck_report.md` để biết các sửa đã lưu và việc còn lại.

Đã tạo 6 sheet bằng `scripts/vf_qa.py` của Day14: 7 ảnh camera đã chiếu cuboid theo calibration + BEV cho từng frame. Dùng ID thật từ `r0_L3.csv`. Tất cả **79/79 hộp** chiếu được lên ít nhất một camera. Đã xem tổng quan cả sáu sheet; các quan sát dưới đây còn cần phóng to ảnh và kiểm vị trí/độ xa trong cloud. Không suy ra độ đúng chỉ từ việc chiếu được.

| Frame | Camera ưu tiên | Ca cần kiểm tiếp | Liên hệ guideline |
| --- | --- | --- | --- |
| s04f43 | cam03, cam07 | Có người trên xe hai bánh sát xe đỏ bên phải; cần đối chiếu cloud xem thuộc vùng ≤50 m và đã được bao hộp chưa. Snapshot chỉ có Car | R-P3RIOD-07: quét E5, không suy số vật từ số hộp máy sinh |
| s04f20 | cam09 | Người trên xe hai bánh ở phần giữa ảnh phía sau xe thu thập chưa thấy hộp riêng trong sheet tổng quan; cần chốt khoảng cách và phạm vi quan sát | E5 chỉ xác nhận sau kiểm camera/cloud; chưa chốt mức nặng/chính |
| s03f36 | cam05, cam06; cam08, cam09 | Một số hộp Cyclist chiếu vào khu vực hàng rào/cây, trong khi có người đi xe thật phía sau. Cần xem riêng từng ID, xác minh vật thật và quét vùng chưa có hộp | R-P3RIOD-02/07: không tự xóa chỉ vì ít điểm; phân biệt hộp ma với vật bị che |
| s01f25 | cam08, cam09 | Có người đi xe hai bánh cạnh các xe ô tô; cần đối chiếu với Cyclist/Pedestrian đã có, không gộp các vật sát nhau hoặc tính trùng vật xuất hiện ở hai camera | R-P3RIOD-05/07: kiểm lớp và đủ vật |
| s02f48 | cam01, cam03, cam06 | Có hộp Car nhỏ chiếu vào khu vực cây bên làn đối diện, nghi gắn nhầm vật nền; các cờ PCA có thể lấy trục của mặt xe nhìn thấy | R-P3RIOD-03/07: xác minh E1/E6 bằng ảnh gốc và cloud, không xoay theo PCA |
| s01f28 | cam05, cam06; cam07 | Xe tải thùng hở phía bên kia đường nằm gần các hộp Car/Cyclist; cần kiểm gán lớp và hộp tách sai. Có người/bicycle trên vỉa hè ở cam07 chưa thấy hộp trong ảnh tổng quan | R-P3RIOD-05: Truck cho xe chở hàng; người dắt xe là Pedestrian; xác minh E4/E5/E6 theo từng vật |

Những dòng trên **không phải lỗi đã xác minh**, không được chép thẳng thành audit, không tự coi là frame bẫy QC5. Chưa có số đo vị trí/khoảng cách của vật chưa có hộp nên chưa xác định mức E5 hoặc tạo ID giả.

## Cách hoàn tất lượt T của Long

1. Mở [job 9](http://localhost:8080/tasks/9/jobs/9). Đối chiếu từng mã frame, từng ID với các sheet cục bộ; xem Top/Side/Front và ảnh gốc, cả vùng có hộp và vùng chưa có hộp trong 50 m.
2. Dùng `L3_review_queue.csv` cho 16 cờ có số đo. Ca PCA nhìn thấy một mặt ngắn phải xác minh trục thân; yaw+180° luôn cần dấu hiệu đầu/đuôi từ camera.
3. Xóa/thêm/sửa chỉ khi xác minh được vật và hình học. Ca chưa rõ ghi vị trí, Rule ID, quan sát và chờ phân xử. Chưa sửa nhãn từ các ảnh tổng quan này, r0 giữ nguyên.
4. Sau khi kiểm đủ sáu frame và lưu, xuất `r1_L3_T.csv` với ID thực, rồi Chung kiểm K1 và Tra kiểm K2. Không sao chép r0 để đại diện lượt T đã hoàn tất.

Ảnh camera/BEV và công cụ chạy token chỉ lưu trong `local/` bị ignore. Hồ sơ Public chỉ có bảng nhãn và ghi chú này.
