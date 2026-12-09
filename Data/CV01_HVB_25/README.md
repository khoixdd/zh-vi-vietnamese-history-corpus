# CV01_HVB_25 — Đăng Khoa Lục Sưu Giảng (登科錄搜講) (LaBSE Semantic Alignment · Format HVB_31)

## Kết quả hiện có

- **585 cặp Hán–Việt** trong `04_dong_hang/HVB_25_parallel.tsv` và hai sheet `DONG_HANG`, `TRA_CUU` của `HVB_25_parallel.xlsx`.
- Hai tệp `03_text_sach/han.txt` và `03_text_sach/viet.txt` khớp 1-1 từng dòng (**585 / 585 dòng**).
- Dóng hàng ngữ nghĩa bằng **`LaBSE` (GPU RTX 4070)** với **231 điểm neo toàn cục** và DP có bước bỏ qua đoạn dư (`skip`), trung vị độ tương đồng `LaBSE_cos = 0.405`.
- Tỷ lệ từ Việt / ký tự Hán: `p10 = 0.63` · `median = 1.12` · `p90 = 2.11`.
- Phân bố kiểu dóng: `1-1`: 69 · `1-n`: 95 · `n-1`: 350 · `n-n`: 71.
- Tham chiếu trang Hán đối chiếu trực tiếp từ `02_ocr_tho/han/`: **89 trang** (`page_001 -> page_096`).
- Mẫu 10%: **59 cặp** trong `tu_kiem_tra_10pct.tsv` (`seed=20261120`); số cặp gắn cờ cần kiểm ảnh: **0** (`0.00%`).

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/DKLSG_han.pdf` + `images/` | `02_ocr_tho/han/` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/DKLSG_viet.pdf` (241 trang) | `02_ocr_tho/viet/` | `03_text_sach/viet.txt` |

Văn bản Việt được OCR bằng tổ hợp voting 3 model (**Tesseract `tessdata_best` + VietOCR `vgg_transformer` + PaddleOCR 2.9.1**), làm sạch ký tự rác và dóng hàng ngữ nghĩa theo mô hình `LaBSE`.

## Bảng ghi chú

`notes.xlsx` gồm 3 sheet chuẩn `HVB_31`: `notes` (0 dòng), `CAN_RA_SOAT` (4 vùng), `CAN_KIEM_ANH` (0 cặp).

**Tình trạng:** Đã áp dụng dóng hàng ngữ nghĩa `LaBSE` chống trôi pha trên toàn quyển. Mã SHA-256 của `HVB_25_parallel.tsv`: `01399fbf95f294026747507817595421df3ab64029d51843740de5f07287cc1c`.
