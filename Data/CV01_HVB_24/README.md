# CV01_HVB_24 — Ngự Chế Việt Sử Tổng Vịnh (御製越史總詠) (Strict HVB_31 Pipeline)

## Kết quả hiện có

- **3,200 cặp Hán–Việt** trong `04_dong_hang/HVB_24_parallel.tsv` và hai sheet `DONG_HANG`, `TRA_CUU` của `HVB_24_parallel.xlsx`. Sheet `DONG_HANG` khớp từng dòng với TSV, gồm hai cột `Hán`, `Việt`; sheet `TRA_CUU` ghi mã cặp, trang Hán (`154` trang thực tế đối chiếu từ `02_ocr_tho/han/`), trang Việt, mục và chỗ cần kiểm.
- Hai tệp `03_text_sach/han.txt` và `03_text_sach/viet.txt` có đúng **3,200 dòng / 3,200 dòng**, tương ứng 1-1 từng dòng với bảng dóng.
- Phân bố kiểu dóng: `1-1`: 816 · `1-n`: 1,739 · `n-1`: 645 · `n-n`: 0.
- Mẫu 10% gồm **320 cặp** trong `tu_kiem_tra_10pct.tsv` (rút ngẫu nhiên xác định `seed=20261120`); chưa thực hiện soát ảnh độc lập toàn bộ mẫu.

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/` (PDF/ảnh Việt Điển) | `02_ocr_tho/han/` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/` (3 tập PDF: Thượng, Trung, Hạ) | `02_ocr_tho/viet/` | `03_text_sach/viet.txt` |

Văn bản Việt được OCR bằng **Tesseract `vie` (`tessdata_best`, 300 DPI)** (có tách kênh màu đỏ khử watermark cho bản scan có dấu triện), làm sạch ký tự rác OCR (`0%` nhiễu ký tự đặc biệt còn sót) và dóng hàng đơn điệu với bản Hán OCR từ Việt Điển. Trang Hán trong `TRA_CUU` được ánh xạ đơn điệu trực tiếp theo nội dung từng trang trong `02_ocr_tho/han/`.

## Bảng ghi chú

`notes.xlsx` gồm 3 sheet theo chuẩn `HVB_31`:
- `notes`: **282 dòng** nghi vấn tỷ lệ độ dài hoặc lệch chữ số (`CHƯA XÁC MINH`).
- `CAN_RA_SOAT`: **5 vùng** ngoại lệ / loại trừ phạm vi giữa hai ấn bản.
- `CAN_KIEM_ANH`: **282 cặp** được gắn cờ cần đối chiếu ảnh gốc.

## Cấu trúc

```text
CV01_HVB_24/
├── 01_nguon/            Tài liệu PDF/ảnh nguồn gốc (bản copy thật)
├── 02_ocr_tho/          Văn bản OCR thô từng trang (han & viet)
├── 03_text_sach/        han.txt (3,200 dòng), viet.txt (3,200 dòng)
├── 04_dong_hang/        HVB_24_parallel.tsv, HVB_24_parallel.xlsx (DONG_HANG + TRA_CUU)
├── notes.xlsx           3 sheet: notes, CAN_RA_SOAT, CAN_KIEM_ANH
├── tu_kiem_tra_10pct.tsv
└── README.md
```

**Tình trạng:** Gói tuân thủ chặt chẽ bố cục, schema 2 sheet (`DONG_HANG`, `TRA_CUU`), 3 sheet `notes.xlsx` và `tu_kiem_tra_10pct.tsv` theo mẫu `HVB_31`, ánh xạ trang Hán đầy đủ trên từng cặp. Mã SHA-256 của `HVB_24_parallel.tsv`: `12bb285ca3329ec81f260f741f2657bd653b69d07f6d67fc0bb34ff30e702638`.

## Chuẩn hóa định dạng bản nộp nhóm (29/11/2026)

TSV đã bỏ dòng tiêu đề và lưu hai cột bằng ký tự tab, không thay đổi các cặp. Ô Excel B77 đã đổi từ kiểu công thức sang văn bản với nguyên chuỗi bắt đầu bằng dấu `=`. Mã SHA-256 ở trên là mã TSV sau chuẩn hóa. README giữ các giới hạn và đánh giá của bản thành viên bàn giao; bước tổng hợp không đánh giá lại nội dung.
