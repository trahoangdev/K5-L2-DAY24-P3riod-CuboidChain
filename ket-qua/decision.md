# QC5 · quyết định tự nghiệm thu

**RELEASE — quyết định P3riod tự chốt theo hướng dẫn Labcoach do người nộp truyền đạt.** Không phải chữ ký nghiệm thu của Coach.

Bộ v1: r2_L1..L4_K2.csv; commit nguồn `9dfd6af1e69069e2e72ffd19a88befef82b9c894`; SHA256 UTF-8/LF `c8be6999cd1fea510a76108195731c860ce77e1b3221e530be84bda2929f2046`. Khóa này dùng cho lần tự nghiệm thu hiện tại, không ghi hồi tố mốc QC ban đầu.

| Chỉ số | Giá trị |
| --- | --- |
| Lô | 24 frame; 311 hộp tổng; 308 hộp ≤50 m |
| Mẫu duy nhất | 60 |
| L1/L2/L3/L4 | 16/16/12/16 |
| Hộp frame khó nhóm tự chọn | 14 |
| Truck/Bus và >30–50 m | 5 và 20 hộp trong mẫu |
| Nặng/chính/nhẹ/ca chờ | 0/0/0/0 theo nhật ký mẫu |
| Wilson 95% lỗi chính | 0/60, 0–6,0% |
| Quét E5 | 4/4 frame; 0/4 có E5; 0 nặng, 0 chính, 0 chờ |

Frame quét: L1:s03f44, L2:s02f00, L3:s03f36, L4:s05f46. Frame khó nhóm chỉ định: s01f25,s04f20,s05f12,s05f44. Căn cứ là quan sát nhóm đã ghi trong hai CSV QC; phép tính được chạy lại, không nhận là một lượt kiểm bằng mắt mới toàn bộ 60 hộp.

Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%. Đầu vào có trong qc5.csv và qc5-frames.csv; số liệu không khẳng định toàn lô không lỗi. Giữ bản khóa cho đối chiếu/chấm tiếp theo.


## Hash từng snapshot v1 (UTF-8/LF)

| Tệp | SHA256 |
| --- | --- |
| r2_L1_K2.csv | `b6c6cb6b0ac0a08b9ca49e1a801ed1ce03cfd1d0ba7aeb06bdce1b88a0dbbdb3` |
| r2_L2_K2.csv | `8d8148355604029773d86e2dafd875af9fd279f5dd1d6758520529d36641f5a8` |
| r2_L3_K2.csv | `9b1f126e2642eac0a52f5b847777233df2231e3bf215c234efd5b010e1b1dc86` |
| r2_L4_K2.csv | `658229b6a7c0cdca3de0e4daa018432343d20e4caf3fc5e7e30053a58185603a` |
