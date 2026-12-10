# Slide 1 · Gói frame và pre-label

**Người chuẩn bị:** Trà · **Bản nháp**, chờ L1 qua K2 để chốt số.

- P3riod: 4 người × 6 frame = 24 frame, 5 sequence; SEED 202624, dùng danh sách Quốc Anh đã chốt từ data BTC.
- Phần minh họa L1: s02f39, s05f12, s05f44, s03f44, s03f50, s02f02.
- PointPillars dùng cấu hình chung Quốc Anh; r0 L1 có **89 hộp: 73 Car + 16 Cyclist**. Đây là phân bố dự đoán, không phải phân bố vật thật.

| Chỉ số bắt buộc trên L1 | Số cuối |
| --- | --- |
| Accept / giữ | Chờ r1_L1_K2 |
| Edit / sửa | Chờ r1_L1_K2 |
| Delete / xóa | Chờ r1_L1_K2 |
| Missed / thêm vật thiếu | Chờ r1_L1_K2 |
| Chi phí sửa | Chờ chạy `scripts/prelabel.py cost` với r0 và K2 |

Không đưa số của `L1_T_in_progress.csv` vào các ô kết quả cuối. Slide công khai chỉ dùng bảng/biểu đồ; ảnh camera, CVAT và BEV giữ local. Nguồn: `session.md`, `L1_prelabel_report.md`, snapshot r0 và snapshot K2 sau khi có.
