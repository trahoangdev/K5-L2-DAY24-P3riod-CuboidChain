# Slide 1 · Gói frame và pre-label

**Người chuẩn bị:** Hoàng Trọng Trà (`Tra`) · **Bản chốt cuối Vòng 1** (đã có đủ 4 cặp `r0 → r1_K2` trên `main`, pass 100% `labkit --checkpoint round-1`).

- **Gói dữ liệu nhóm P3riod:** 4 thành viên × 6 frame = **24 frame**, phủ đủ 5 sequence (`s01`–`s05`); `SEED = 202624`, dùng chung `best_config.json` (PointPillars Day 14) do Quốc Anh chốt từ `Data-VF.zip` của BTC.
- **Phần minh họa chi tiết `L1` (`Tra` tác giả → `Anh` K1 → `Long` K2):** `s02f39`, `s05f12`, `s05f44`, `s03f44`, `s03f50`, `s02f02`. Pre-label `r0_L1.csv` dự đoán **89 hộp** (`73 Car + 16 Cyclist`; chưa phân biệt `Truck`/`Bus`), sau chuỗi T → K1 → K2 chốt **75 hộp** (`r1_L1_K2.csv`).

## Bảng 1 · Chỉ số bắt buộc trên phần việc minh họa `L1` (`r0_L1.csv` → `r1_L1_K2.csv`)

| Chỉ số (`scripts/prelabel.py cost`) | Giá trị chốt cuối (`r1_L1_K2.csv`) |
| --- | ---: |
| Pre-label gốc (`r0_L1.csv`) | **89 hộp** |
| Bản cuối Vòng 1 (`r1_L1_K2.csv`) | **75 hộp** |
| Accept / giữ nguyên (`kept`) | **46** |
| Edit / sửa hình học, hướng hoặc lớp (`edited`) | **11** |
| Delete / xóa hộp ma (`deleted`) | **32** |
| Missed / thêm vật thật bị thiếu (`added`) | **18** |
| Chi phí sửa (`chi_phi_sua`) | **33,1** *(so với vẽ từ đầu = 75)* |
| Mức tiết kiệm công so với vẽ từ đầu (`tiet_kiem`) | **55,9%** (`0,559`) |

## Bảng 2 · Tổng hợp chi phí sửa pre-label toàn đội (24 frame · `r0 → r1_K2`)

| Lát | Tác giả → K1 → K2 | `r0` | `r1_K2` | Giữ (`kept`) | Sửa (`edited`) | Xóa (`deleted`) | Thêm (`added`) | Chi phí sửa | Tiết kiệm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **L1** | Tra → Anh → Long | 89 | 75 | 46 | 11 | 32 | 18 | 33,1 | 55,9% |
| **L2** | Anh → Long → Chung | 70 | 67 | 42 | 11 | 17 | 14 | 24,6 | 63,3% |
| **L3** | Long → Chung → Tra | 79 | 83 | 51 | 15 | 13 | 17 | 28,4 | 65,8% |
| **L4** | Chung → Tra → Anh | 90 | 86 | 51 | 18 | 21 | 17 | 32,3 | 62,4% |
| **Tổng** | **24 frame (4 lát)** | **328** | **311** | **190** | **55** | **83** | **66** | **118,4** | **61,9%** |

- **Kết luận rút ra cho dây chuyền:** PointPillars giúp giữ trực tiếp **190/311 hộp (61,1%)** và tiết kiệm trung bình **61,9%** công so với vẽ tay từ đầu (`118,4` so với `311`), nhưng còn nhiều hộp ma trên cây/cột/dải phân cách (`83` hộp xóa) và vật thiếu/sai lớp (`66` hộp thêm, `55` hộp sửa), nên bắt buộc đi qua dây chuyền `T → K1 → K2` và cổng QC `checks.py`.
- *Ghi chú phạm vi công khai:* Slide công khai chỉ sử dụng bảng và biểu đồ từ CSV; ảnh camera, CVAT và BEV giữ cục bộ ngoài `ket-qua/`. Không dùng số liệu từ bản nháp `L1_T_in_progress.csv`.
