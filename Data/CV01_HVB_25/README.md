# CV01_HVB_25 — Đăng Khoa Lục Sưu Giảng (登科錄搜講) (Strict HVB_31 Pipeline)

## Kết quả hiện có

- **1,453 cặp Hán–Việt** trong `04_dong_hang/HVB_25_parallel.tsv` và hai sheet `DONG_HANG`, `TRA_CUU` của `HVB_25_parallel.xlsx`. Sheet `DONG_HANG` khớp từng dòng với TSV, gồm hai cột `Hán`, `Việt`; sheet `TRA_CUU` ghi mã cặp, trang Hán (`141` trang thực tế đối chiếu từ `02_ocr_tho/han/`), trang Việt, mục và chỗ cần kiểm.
- Hai tệp `03_text_sach/han.txt` và `03_text_sach/viet.txt` có đúng **1,453 dòng / 1,453 dòng**, tương ứng 1-1 từng dòng với bảng dóng.
- Phân bố kiểu dóng: `1-1`: 315 · `1-n`: 151 · `n-1`: 987 · `n-n`: 0.
- Mẫu 10% gồm **146 cặp** trong `tu_kiem_tra_10pct.tsv` (rút ngẫu nhiên xác định `seed=20261120`); chưa thực hiện soát ảnh độc lập toàn bộ mẫu.

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/DKLSG_han.pdf` + `images/` | `02_ocr_tho/han/` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/DKLSG_viet.pdf` (241 trang) | `02_ocr_tho/viet/` | `03_text_sach/viet.txt` |

Văn bản Việt được OCR bằng **Tesseract `vie` (`tessdata_best`, 300 DPI)** (có tách kênh màu đỏ khử watermark cho bản scan có dấu triện), làm sạch ký tự rác OCR (`0%` nhiễu ký tự đặc biệt còn sót) và dóng hàng đơn điệu với bản Hán OCR từ Việt Điển. Trang Hán trong `TRA_CUU` được ánh xạ đơn điệu trực tiếp theo nội dung từng trang trong `02_ocr_tho/han/`.

## Bảng ghi chú

`notes.xlsx` gồm 3 sheet theo chuẩn `HVB_31`:
- `notes`: **253 dòng** nghi vấn tỷ lệ độ dài hoặc lệch chữ số (`CHƯA XÁC MINH`).
- `CAN_RA_SOAT`: **5 vùng** ngoại lệ / loại trừ phạm vi giữa hai ấn bản.
- `CAN_KIEM_ANH`: **253 cặp** được gắn cờ cần đối chiếu ảnh gốc.

## Cấu trúc

```text
CV01_HVB_25/
├── 01_nguon/            Tài liệu PDF/ảnh nguồn gốc (bản copy thật)
├── 02_ocr_tho/          Văn bản OCR thô từng trang (han & viet)
├── 03_text_sach/        han.txt (1,453 dòng), viet.txt (1,453 dòng)
├── 04_dong_hang/        HVB_25_parallel.tsv, HVB_25_parallel.xlsx (DONG_HANG + TRA_CUU)
├── notes.xlsx           3 sheet: notes, CAN_RA_SOAT, CAN_KIEM_ANH
├── tu_kiem_tra_10pct.tsv
└── README.md
```

**Tình trạng:** Gói tuân thủ chặt chẽ bố cục, schema 2 sheet (`DONG_HANG`, `TRA_CUU`), 3 sheet `notes.xlsx` và `tu_kiem_tra_10pct.tsv` theo mẫu `HVB_31`, ánh xạ trang Hán đầy đủ trên từng cặp. Mã SHA-256 của `HVB_25_parallel.tsv`: `32e097306c0d83d888669194fdfda85a3dfd216e31214dd3de131849a5b7ef27`.

## Chuẩn hóa định dạng bản nộp nhóm (29/11/2026)

TSV đã bỏ dòng tiêu đề và lưu hai cột bằng ký tự tab, không thay đổi các cặp. Mã SHA-256 ở trên là mã TSV sau chuẩn hóa. README giữ các giới hạn và đánh giá của bản thành viên bàn giao; bước tổng hợp không đánh giá lại nội dung.
