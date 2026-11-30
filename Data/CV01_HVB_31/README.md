# HVB_31 — Lịch triều hiến chương loại chí, Nhân vật chí (Quyển VI–XII)

## Kết quả hiện có

- **2.391 cặp Hán–Việt** trong `04_dong_hang/HVB_31_parallel.tsv` và hai sheet `DONG_HANG`, `TRA_CUU` của `HVB_31_parallel.xlsx`. Sheet `DONG_HANG` khớp từng dòng với TSV, gồm hai cột `Hán`, `Việt`; sheet tra cứu ghi mã cặp, trang, đoạn và chỗ cần kiểm.
- Có dữ liệu tương ứng với các trang PDF Việt 1–276, nhưng việc có ít nhất một cặp trên mỗi trang **không xác nhận** toàn bộ trang đã được dóng đầy đủ.
- 43 cặp vẫn chứa `[MASK]`; 1.006 cặp mang ghi chú cần rà. 58 nhãn trang Hán trước đây để “chưa xác định”; thêm ba tham chiếu ở vùng trang Việt 254–256 đã xác định là dẫn sai ảnh và được đổi về “chưa xác định”.
- Mẫu 10% gồm 240 cặp trong `tu_kiem_tra_10pct.tsv`; mới có hai cặp được so trực tiếp với cả hai ảnh. Theo yêu cầu của người nhận, **không thực hiện** năm lượt kiểm tra độc lập hoặc tính tỷ lệ lỗi từ mẫu này.

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/han_scan_q6-12.pdf` (237 trang), 237 ảnh `0001.png`…`0237.png` xuất từ PDF ở 219 dpi; `han_vietdien_q1-12.txt` | `02_ocr_tho/han/han_vietdien_q6-12_raw.txt` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/viet_scan_q6-12.pdf` (276 trang) | `02_ocr_tho/viet/viet_ocr_raw.txt` | `03_text_sach/viet.txt` |

Văn bản Hán từ Việt Điển và OCR Việt đã được phân đoạn, chấm câu và dóng thành từng cặp. Bản dịch giữ theo nguồn, không tự sửa những chỗ nghi khác nhau. Chữ không xác định được ghi `[MASK]`. Cột ghi chú của `TRA_CUU` ghi những suy luận, dị biệt và cặp còn cần xem ảnh. Hai file sạch chứa nội dung hai phía của 2.391 cặp đã xuất.

## Bảng ghi chú

`notes.xlsx` gồm 267 dòng nghi vấn có câu Hán, câu Việt, số dòng và ghi chú nguồn trong sheet `notes`; sheet `CAN_KIEM_ANH` liệt kê 1.013 cặp có cờ cần xem ảnh. Không có dòng nào trong sheet `notes` được xác nhận là lỗi dịch hoặc có bản sửa đã kiểm chứng.

## Những điểm chưa giải quyết

1. **Các đoạn chưa dóng chắc:** bài chế ở trang Việt 158 (hai đoạn), câu ở trang 164, phần Hoàng Đình Thể/Hoàng Phùng Cơ trang 214–215, đoạn đầu bài trách ma nghèo trang 255. Các vị trí và lời văn được lưu ở sheet `CAN_RA_SOAT` của `notes.xlsx`. Những đoạn bản dịch thêm hoặc dị bản không có Hán tương ứng cần được xác định bằng ảnh trước khi thêm cặp; không tạo câu Hán phỏng đoán.
2. **Sai tham chiếu nguồn:** ảnh Hán PDF 218–219 đã mở không chứa các chuỗi Hán mà ba cặp 31-254-004, 31-255-001, 31-255-002 gán cho chúng. Nhãn trang trong `TRA_CUU` của ba cặp đã chuyển thành “chưa xác định”; văn bản cặp vẫn giữ nguyên bản nháp để người đọc có thể truy xét. Các nhãn trang Hán còn lại chưa được đối chiếu toàn bộ.
3. **Ảnh và mặt chữ:** 43 cặp có `[MASK]`, nhiều lỗi nhận dạng/ranh giới câu và các cặp dài chưa được giải quyết bằng đối chiếu liên tục tất cả 237 trang Hán và 276 trang Việt.

## Cấu trúc

```text
HVB_31/
├── 01_nguon/han/        PDF, TXT gốc và 237 ảnh trang
├── 01_nguon/viet/       PDF bản dịch
├── 02_ocr_tho/han/      TXT trích thô
├── 02_ocr_tho/viet/     TXT OCR thô
├── 03_text_sach/        han.txt, viet.txt
├── 04_dong_hang/        HVB_31_parallel.tsv, HVB_31_parallel.xlsx
├── notes.xlsx           267 nghi vấn sai khác có dẫn câu và số dòng; vùng thiếu và 1.013 cặp cần xem ảnh
├── tu_kiem_tra_10pct.tsv
└── README.md
```

**Tình trạng:** gói có đủ bố cục và tệp của bài mẫu HVB_27, nhưng nội dung dóng hàng vẫn là **bản nháp**, chưa có cơ sở chứng nhận toàn bộ HVB_31 đã hoàn tất. Mã SHA-256 của TSV: `d0abdc2a36d0236ee17476bc98c7bbb248c1c8808f31bf3483db8cb55722fc37`.

## Chuẩn hóa định dạng bản nộp nhóm (29/11/2026)

TSV đã bỏ dòng tiêu đề và lưu hai cột bằng ký tự tab, không thay đổi các cặp. Đã giải mã cách bọc dấu ngoặc kép CSV để giá trị TSV khớp nguyên văn Excel. Mã SHA-256 ở trên là mã TSV sau chuẩn hóa. README giữ các giới hạn và đánh giá của bản thành viên bàn giao; bước tổng hợp không đánh giá lại nội dung.
