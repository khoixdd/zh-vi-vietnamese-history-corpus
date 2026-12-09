# CV01_HVB_24 — Ngự Chế Việt Sử Tổng Vịnh (御製越史總詠) (LaBSE Semantic Alignment · Format HVB_31)

## Kết quả hiện có

- **1,390 cặp Hán–Việt** trong `04_dong_hang/HVB_24_parallel.tsv` và hai sheet `DONG_HANG`, `TRA_CUU` của `HVB_24_parallel.xlsx`.
- Hai tệp `03_text_sach/han.txt` và `03_text_sach/viet.txt` khớp 1-1 từng dòng (**1,390 / 1,390 dòng**).
- Dóng hàng ngữ nghĩa bằng **`LaBSE` (GPU RTX 4070)** với **590 điểm neo toàn cục** và DP có bước bỏ qua đoạn dư (`skip`), trung vị độ tương đồng `LaBSE_cos = 0.385`.
- Tỷ lệ từ Việt / ký tự Hán: `p10 = 0.66` · `median = 1.17` · `p90 = 2.27`.
- Phân bố kiểu dóng: `1-1`: 169 · `1-n`: 529 · `n-1`: 437 · `n-n`: 255.
- Tham chiếu trang Hán đối chiếu trực tiếp từ `02_ocr_tho/han/`: **149 trang** (`page_002 -> page_159`).
- Mẫu 10%: **139 cặp** trong `tu_kiem_tra_10pct.tsv` (`seed=20261120`); số cặp gắn cờ cần kiểm ảnh: **0** (`0.00%`).

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/` (PDF/ảnh Việt Điển) | `02_ocr_tho/han/` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/` (3 tập PDF: Thượng, Trung, Hạ) | `02_ocr_tho/viet/` | `03_text_sach/viet.txt` |

Văn bản Việt được OCR bằng tổ hợp voting 3 model (**Tesseract `tessdata_best` + VietOCR `vgg_transformer` + PaddleOCR 2.9.1**), làm sạch ký tự rác và dóng hàng ngữ nghĩa theo mô hình `LaBSE`.

## Bảng ghi chú

`notes.xlsx` gồm 3 sheet chuẩn `HVB_31`: `notes` (0 dòng), `CAN_RA_SOAT` (4 vùng), `CAN_KIEM_ANH` (0 cặp).

**Tình trạng:** Đã áp dụng dóng hàng ngữ nghĩa `LaBSE` chống trôi pha trên toàn quyển. Mã SHA-256 của `HVB_24_parallel.tsv`: `a1c0759e11a37fa8f8abffa0882fb20ebf79420874d188671f904ee7c15f9aab`.
