# L3 · Long · Chuẩn bị pre-label và bàn giao kiểm nhãn

## Nguồn và cấu hình

SEED **202624**. `frames_L3.txt` tại gốc [repo Day14 của Long](https://github.com/superuj-coder/K5-L2-Day14-DoTuanLong-2A202604066-PointPillars-Prelabel) có đúng thứ tự trong `schedule.csv`: `s04f43`, `s04f20`, `s03f36`, `s01f25`, `s02f48`, `s01f28`. Sáu BIN khớp cả dung lượng và CRC32 trong `frame_manifest.csv`; bộ ZIP có 300 BIN, 60/sequence.

Dùng [cấu hình chung của Quốc Anh](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json), Git blob **7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df**, bản chạy ở `local/best_config_common.json`. Không dùng cấu hình cá nhân Day14 của Long thay cấu hình nhóm. Mã PointPillars ghim `620e6b0d07e4cb37b7b0114f26b934e8be92a0ba`; Python 3.12.10, Torch 2.15.0+cpu. Selftest voxelization, rotated IoU, weights và suy luận `s05f40` đều đạt.

## Số hộp máy sinh

| Frame (thứ tự được giao) | Car | Cyclist | Pedestrian | Tổng |
| --- | ---: | ---: | ---: | ---: |
| s04f43 | 7 | 0 | 0 | 7 |
| s04f20 | 23 | 0 | 0 | 23 |
| s03f36 | 3 | 5 | 0 | 8 |
| s01f25 | 18 | 1 | 1 | 20 |
| s02f48 | 5 | 0 | 0 | 5 |
| s01f28 | 13 | 3 | 0 | 16 |
| **Tổng** | **69** | **9** | **1** | **79** |

Không có dự đoán Truck/Bus; chưa kết luận cảnh không có vật thuộc hai lớp đó. JSON và CSV trung gian ở `local/pp_L3.json`, `local/pre_L3.csv`, không phải snapshot sau người kiểm.

## Task và snapshot gốc

- [Task 9](http://localhost:8080/tasks/9), tên `D14-DAY24-P3RIOD-L3-A`; [job 9](http://localhost:8080/tasks/9/jobs/9).
- Server **2.84.1**, SDK **2.84.0**; xác thực PAT từ `.env`, không cần mật khẩu và không lưu token trong hồ sơ nộp.
- Đóng gói 6 PCD và ảnh liên quan từ đúng 6 BIN; API xác nhận **7 ảnh/frame**, 5 lớp, 79 Shape, **0 Track, 0 Tag**. Đã nạp **79**, bỏ qua **0**.
- CVAT sắp xếp: `s01f25 s01f28 s02f48 s03f36 s04f20 s04f43`. Luôn nối audit theo mã frame và ID đã xuất, không dùng thứ tự lịch làm chỉ số frame CVAT.
- `snapshots/r0_L3.csv`: 79 dòng, 11 cột chuẩn, SHA256 UTF-8/LF **033a598b78ed6a66b491f716247af5a83de2a7c1a42739159c0a6b6ed09fd399**. Đây là bản nhãn máy sinh xuất lại từ CVAT với ID thật, giữ nguyên để so chi phí sau này.

## Kết quả sau dây chuyền

Bản r0 giữ 79 hộp; T vòng 1 có 74 hộp và K2 vòng 1/vòng 2 có 83 hộp. Các bản chính thức nằm trong [snapshots/](snapshots/). Ghi chú tiền kiểm đã đưa khỏi hồ sơ cuối; audit hiện hành, ví dụ cờ và chỉ số lấy từ [script_report.md](script_report.md), [member_report_v1.md](member_report_v1.md), các log nguồn và sổ [audit_corrections.json](audit_corrections.json).
