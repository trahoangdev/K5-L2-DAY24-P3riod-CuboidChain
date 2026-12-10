# Session · Day 24 · Nhóm P3riod

## Thông tin phiên
- **Mã nhóm / Fork**: `K5-L2-DAY24-P3riod-CuboidChain`
- **Lớp**: `K5 · Level 2 · Day 24`
- **Số thành viên (N)**: `4` (`Tra`, `Anh`, `Long`, `Chung`)
- **Tổng số frame (`6·N`)**: `24` (trải đều 5 sequence `s01`–`s05` trong `Data-VF`)
- **SEED**: `202624`
- **SHA256 danh sách frame (`local/frames.txt`)**: `1d5f9f4e89fbd9ecadfbd66118761a02a33389579b5d05d6b9266edb912bc083`
- **Cấu hình PointPillars chung (`best_config.json`)**: `K5-L23-Day14-PointPillars-Prelabel/d14_2A202603286/best_config.json` *(xác nhận chung cả nhóm ở T2)*

## Vai phụ trách cố định
| STT | Họ tên | Bí danh CSV | Vai cố định | Phần việc tác giả |
| --- | --- | --- | --- | --- |
| 1 | Hoàng Trọng Trà | `Tra` | Guideline Owner | `L1` |
| 2 | Dương Quốc Anh | `Anh` | Script Lead (kiêm Điều phối) | `L2` |
| 3 | Đỗ Tuấn Long | `Long` | Audit Lead | `L3` |
| 4 | Hoàng Quốc Chung | `Chung` | QA Lead | `L4` |

## Lịch chuyền Vòng 1 (`ket-qua/schedule.csv`)
| Phần việc | 6 frame | T | K1 (V1) | K2 (V1) | CVAT Task ID |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s02f39 s05f12 s05f44 s03f44 s03f50 s02f02` | `Tra` | `Anh` | `Long` | *(điền sau T2)* |
| `L2` | `s02f18 s04f54 s03f16 s03f10 s02f00 s04f45` | `Anh` | `Long` | `Chung` | *(điền sau T2)* |
| `L3` | `s04f43 s04f20 s03f36 s01f25 s02f48 s01f28` | `Long` | `Chung` | `Tra` | `9` — CVAT local máy Long |
| `L4` | `s05f43 s01f56 s01f47 s01f44 s05f46 s04f10` | `Chung` | `Tra` | `Anh` | *(điền sau T2)* |

## Thay đổi ở Vòng 2 (`145′`)
- **Đơn đổi yêu cầu (Coach)**: *(cập nhật ở 145′)*
- **Lịch Vòng 2 (`ket-qua/schedule_r2.csv`)**: Giữ nguyên tác giả `T` và 6 frame mỗi phần việc, đổi chỗ `K1` ↔ `K2`.

## Xác nhận nguồn và đồng bộ của Trà

- Theo hướng dẫn BTC do Trà xác nhận: nhóm tự chọn 24 frame từ `Data-VF.zip`; dùng danh sách Quốc Anh chốt với **SEED=202624**, không ghi là coach cấp.
- Đã đối chiếu `Downloads/frames.txt`, `schedule.csv` ở commit `1aee912` và danh sách Trà gửi: khớp đủ 24 mã và thứ tự. SHA256 ở trên được tính lại từ UTF-8, một mã/dòng, LF cuối dòng.
- Danh sách này thay bộ tự chọn thử ở commit `0541f49` (SEED=20261210). Giữ lịch sử commit; bản cũ trong `local/archive_0541f49/` chỉ để đối chiếu, không dùng tạo task hoặc snapshot.
- `scripts/select_frames.py` là công cụ chọn bộ thử trước đó, không phải thuật toán Quốc Anh dùng để sinh danh sách hiện tại. Không chạy lại để thay bộ đã chốt.
- Đã cập nhật `frame_manifest.csv`: 24 BIN của bộ hiện tại khớp tên, dung lượng và CRC32 với ZIP BTC. Chưa kiểm chất lượng nhãn.
- `schedule_r2.csv` chỉ là lịch chuẩn bị sinh từ cùng bộ frame và bí danh, đảo K1/K2; chưa ghi nhận thực hiện vòng 2.
- Task ID, snapshot r0, thử guideline trên hai frame và audit: chưa thực hiện/xác nhận. Frame khó/bẫy QC5 cần xác nhận riêng; không tự coi frame ngẫu nhiên là frame bẫy.
- Tiến độ L1 của Trà: đã tạo `frames_L1.txt` trong repo Day14, kiểm PointPillars báo TẤT CẢ OK, lấy đúng cấu hình Quốc Anh (Git blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`) và sinh 89 hộp trên sáu frame. JSON/CSV tạm giữ trong `local/`, chưa nạp CVAT và chưa coi là r0. Chi tiết: `L1_prelabel_report.md`.
- CVAT local API hiện báo 2.74.1, dưới mức từ 2.83 của lab Day24; SDK chưa cài. Cần xử lý tương thích trước khi tạo/nạp task chính thức, bảo toàn task cũ khi nâng cấp.

## Tiến độ máy Long · 2026-12-10

- CVAT local máy Long: **2.84.1**, SDK **2.84.0** (cùng nhánh); dùng PAT trong `.env`, không ghi token vào hồ sơ. Thông tin 2.74.1 ở mục Trà phía trên thuộc bản ghi trước đó, không dùng để mô tả môi trường máy Long.
- Task L3: [D14-DAY24-P3RIOD-L3-A · ID 9](http://localhost:8080/tasks/9), job 9. API xác nhận đủ 6 frame L3, mỗi frame có 7 ảnh camera liên quan, 5 lớp cuboid, **79 Shape**, không có Track/Tag. CVAT sắp xếp frame theo tên; CSV xuất dùng mã frame, không giả định chỉ số CVAT bằng thứ tự trong lịch.
- Đã giải nén ZIP BTC vào `data/Data-VF` bị ignore. Sáu BIN L3 khớp dung lượng và CRC32 của `frame_manifest.csv`. PointPillars CPU qua selftest gồm suy luận `s05f40`; dùng cấu hình chung của Quốc Anh, blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`.
- Đã nạp đủ 79 hộp, bỏ qua 0; xuất bản gốc `snapshots/r0_L3.csv`, SHA256 `2f1172243946b159dfdb214c26a6c0d072b31fcf7db9bfc9ca6a18dca18b4796`. Giữ nguyên r0; chi tiết trong `L3_prelabel_report.md`.
- Long đã tích hợp `rule_heading_pca` và chuẩn bị hồ sơ Audit Lead. `audit_log_r1/r2.csv` hiện chỉ có tiêu đề, **chưa có kiểm chéo**. Các báo cáo thành viên và nội dung Slide 3 là bản chuẩn bị, chưa có số V1/V2. Không sao chép r0 thành các snapshot đã kiểm.
- Kiểm kê trong checkout này: **1/28 snapshot** đã nhận (r0 L3); sheet ghi r0 L2 đã xong trên máy Anh nhưng CSV chưa được bàn giao vào repo. Dùng `scripts/long_audit_status.py` cập nhật kiểm kê khi nhận thêm hồ sơ.
