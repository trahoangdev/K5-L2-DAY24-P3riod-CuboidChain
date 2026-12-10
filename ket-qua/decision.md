# Memo Nghiệm thu QC 5 · Nhóm P3riod · Day 24

## 1. Thông tin lô đã khóa (bản nhãn v1)
- **Mã lô & nhóm:** `K5-L2-DAY24-P3riod-CuboidChain` (24 frame · 4 phần việc `L1–L4`, tổng `308` hộp `≤ 50 m`)
- **Bộ snapshot v1 đã khóa:** `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, `r2_L4_K2.csv`
- **SHA256 bộ snapshot v1:** `bab355d7814f44e3f3f107749e0fc94f95ce3d88facaa51ae96314cde4cae586`
- **Phiên bản guideline:** `ket-qua/guideline_v1.md` (tích hợp `CR-01..CR-04` đã duyệt trong `cr_form.csv`)
- **Seed rút mẫu phân tầng:** `202624` (bằng `scripts/qc5_helper.py sample`)
- **Frame khó / mật độ cao chọn làm nhóm bẫy:** `s01f25,s04f20,s05f12,s05f44` *(4 frame mật độ cao/che khuất mạnh đại diện nhóm bẫy vì chưa nhận danh sách riêng từ Coach)*
- **Người ký (QA Lead) & thời điểm:** Hoàng Quốc Chung (`Chung`) · `2026-12-10 23:57 UTC+7`

## 2. Kết quả kiểm mẫu Cuboid (`ket-qua/qc5.csv`)
| Chỉ số | Giá trị | Hạn ngạch / Ngưỡng | Kết quả |
| --- | ---: | --- | --- |
| Tổng cuboid duy nhất đã kiểm (`≤ 50 m`) | **60** | `≥ 60` | Đạt |
| Phân bổ theo phần việc (`L1 / L2 / L3 / L4`) | `16 / 16 / 12 / 16` (min = **12**) | `≥ 10` mỗi phần việc | Đạt |
| Cuboid ở nhóm frame bẫy (`s01f25,s04f20,s05f12,s05f44`) | **14** | `≥ 6` | Đạt |
| Độ phủ `Truck`/`Bus` & dải `30–50 m` | Truck/Bus: `5/26` · `30–50 m`: `20/102` | Đủ nếu lô có | Đạt |
| **Lỗi nặng (`nang`)** | **0** | `= 0` | Đạt |
| **Lỗi chính (`chinh`)** | **0/60 (`0.0%`, Wilson 95%: `0.0–6.0%`)** | `≤ 5%` | Đạt |
| Lỗi nhẹ (`nhe`) | **0** | Theo dõi | Đạt |
| Cuboid chờ phân xử (`ambiguous_pending=yes`) | **0** | `= 0` | Đạt |

## 3. Kết quả quét frame tìm E5 (`ket-qua/qc5-frames.csv`)
- **Danh sách frame chốt trước (`≥ 1` frame/phần việc, ưu tiên frame thưa):** `L1:s03f44` (7 hộp), `L2:s02f00` (7 hộp), `L3:s03f36` (4 hộp), `L4:s05f46` (8 hộp)
- **Số frame đã quét / kế hoạch:** **4/4** (`frameCoverage = yes`)
- **Số frame có E5 đã xác minh:** **0/4**
- **Phát hiện E5 nặng (`≤ 30 m`):** **0** · **E5 chính (`> 30–50 m`):** **0** · **Chờ phân xử:** **0**

## 4. Quyết định lô (khớp 100% logic `docs/qc5.html`)
- **Quyết định:** **`RELEASE`**
- **Căn cứ:** Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%. Lỗi chính trong mẫu: `0/60 (0.0%)`, khoảng tin cậy Wilson 95%: `0.0–6.0%`. Frame có E5 xác minh: `0/4` frame đã quét.
- **Việc tiếp theo:** Giữ nguyên khóa bộ snapshot `r2_L1..L4_K2.csv` để Coach đối chiếu Gold ẩn; hoàn thiện `ket-qua/present.pdf` và soát `python -m labkit --checkpoint submit`.
