# L1 · Chuẩn bị pre-label · Tra · Day24

## Bộ frame đã chốt

Theo thông báo Quốc Anh được Trà xác nhận, **SEED=202624**. Sáu frame L1 theo đúng thứ tự: `s02f39`, `s05f12`, `s05f44`, `s03f44`, `s03f50`, `s02f02`.

Đã đối chiếu danh sách 24 frame ở Downloads, `schedule.csv` và `session.md`: khớp thứ tự; SHA256 nội dung chuẩn hóa là `1d5f9f4e89fbd9ecadfbd66118761a02a33389579b5d05d6b9266edb912bc083`. Đây là bộ nhóm tự chọn theo hướng dẫn BTC; không dùng lại bộ thử ở commit `0541f49`.

Đã tạo `frames_L1.txt` tại gốc repo Day14 của Trà, mỗi dòng một mã. Dữ liệu đã giải nén đối chiếu khớp tên, dung lượng và CRC32 của ZIP BTC theo `frame_manifest.csv`.

## Cấu hình và kiểm môi trường

- Dùng cấu hình được ghi trong session của Quốc Anh: [d14_2A202603286/best_config.json](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json).
- Git blob của cấu hình: `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`. Đã đối chiếu đầy đủ nội dung, khớp cấu hình Day14 đang có của Trà. Bản dùng để chạy nằm trong thư mục `out/day24_p3riod_L1/` bị ignore của repo Day14.
- `pp_selftest.py --data <Data-VF>` đã báo **TẤT CẢ OK**: Python, Torch CPU, voxelization, rotated IoU, model/weights và suy luận frame thử đều đạt. Không đổi mô hình hoặc tham số khi chạy L1.

Lệnh đã chạy từ gốc repo Day14:

```powershell
python scripts/pp_prelabel.py --data "THU_MUC_DATA_VF" --frames frames_L1.txt --config out/day24_p3riod_L1/best_config_common.json --out out/day24_p3riod_L1/pp_L1.json
```

## Kết quả máy sinh, chưa được người kiểm

| Frame | Car | Cyclist | Tổng |
| --- | ---: | ---: | ---: |
| s02f39 | 8 | 1 | 9 |
| s05f12 | 24 | 3 | 27 |
| s05f44 | 15 | 0 | 15 |
| s03f44 | 6 | 6 | 12 |
| s03f50 | 8 | 3 | 11 |
| s02f02 | 12 | 3 | 15 |
| **Tổng** | **73** | **16** | **89** |

Không có dự đoán Truck, Bus hoặc Pedestrian; chưa thể kết luận các lớp này không có vật thật trong cảnh.

Đã chép JSON vào `local/pp_L1.json` của Day24, chuyển thành `local/pre_L1.csv`, kiểm đủ 89 dòng hợp lệ trên đúng sáu frame. Đây là cache pre-label với ID tạm, **chưa phải snapshot r0 xuất từ CVAT**.

Chạy bốn luật hiện có của `ket-qua/checks.py` trên pre-label thu được **24 cờ**: R_DAY 23, R_SIZE 1, R_PTS 0, R_OVERLAP 0. Cờ lưu trong `local/flags_pre_L1.csv`; chưa xác minh bằng camera/point cloud. Các số này chỉ là kiểm đầu vào r0, không phải precision/recall vòng 1. Luật overlap tiếp tục dùng ví dụ tự tạo đã ghi riêng trong [báo cáo luật](rule_overlap_report.md) cho tới khi có ca thật được xác nhận.

## Bước còn lại trước khi sửa nhãn

CVAT local đã khởi động, API `/api/server/about` báo **2.74.1**; repo Day24 yêu cầu CVAT nhánh 2.x từ **2.83**, SDK cùng nhánh. Python hiện chưa có `cvat_sdk`. Cần đưa môi trường CVAT về nhánh được hỗ trợ trước khi tạo/nạp task chính thức; việc nâng cấp cần bảo toàn các task cũ.

Sau khi môi trường đạt: tạo task `DAY24-P3riod-L1` bằng đúng `frames_L1.txt`, xác nhận đủ sáu frame và ảnh camera, nạp `local/pre_L1.csv` vào task trống rồi xuất `ket-qua/snapshots/r0_L1.csv`. Ghi Task ID thật vào session. Giữ nguyên r0, thử guideline trên hai frame rồi mới chốt T1 và thực hiện các lượt T/K1/K2.

Chưa có snapshot sau người kiểm hoặc audit: chưa tính accept/edit/delete/missed, chi phí sửa, tiết kiệm hay CR dựa trên lỗi thực. Slide 1 chỉ có số đầu vào; các số trước/sau sẽ lấy từ `prelabel.py cost` khi có `r1_L1_K2.csv`. Không đưa ảnh dữ liệu vào hồ sơ Public.
