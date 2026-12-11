# Kiểm tra phần HVB25 đã làm (1.263 cặp, ảnh Hán 1–96, Việt PDF 20–191) — 11/12/2026

Chỉ đọc, chưa sửa dữ liệu. Script: `check/c3_sheets.py`, `check/c12_vs_ocr.py`.

## Bước 3 — nguồn
- Ảnh Hán: số tờ ở nếp gấp liền mạch 一…一百 (ảnh 1–100); từ ảnh 101 đánh lại 一, 二… (sang phần/quyển sau). Ảnh 144 = thước màu + chụp lại tờ 1; ảnh 145–146 = bìa. → giải thích 146 ảnh / 143 trang OCR. Ảnh 121–143 chưa đọc được số tờ trên dải cắt.
- PDF Việt: PDF n = trang in n−19 (PDF 20–73), PDF 74 lặp trang in 54, thiếu trang in 73 (PDF 92 = 72, PDF 93 = 74), PDF 94 lặp trang in 74, sau đó PDF n = trang in n−20 đến PDF 231 = trang in 211 (hết chính văn). PDF 232–241 = bảng kê sách, mục lục. Không phát hiện thêm trang thiếu. Tờ: `check/sheets/`.

## Bước 1 — vế Việt (chép theo ảnh) so với OCR
- Không có đoạn OCR "sạch" ≥3 âm tiết nào bị thiếu trong bản chép mà không giải thích được: 16 chỗ nghi → 11 thuộc cặp kề (do khung so rộng), 5 là phần chủ ý bỏ (chú thích cuối trang, phiên âm, đoạn thêm). File: `check/c1_viet_vs_ocr.tsv`.
- 298 chỗ khác OCR 1 âm tiết hợp lệ (trên 45.644 âm tiết); đọc mẫu 40: đều là OCR đọc sai (ăn/văn, đã/đỗ…).
- 26 chỗ chênh SỐ: 24 xem lại ảnh khớp bản chép; 2 (42 tuổi tr.102, 32 tuổi tr.117) đã đọc trên ảnh lúc dóng, chưa cắt lại. 0 chỗ chép sai số. File: `check/c1_so_lech.tsv`.

## Bước 2 — vế Hán (OCR + sửa theo ảnh) so với OCR
- 1.666 chỗ khác OCR không có ghi chú. 994 là thay có hệ thống (cùng cặp chữ ≥3 lần): OCR đọc sai (八/入, 巳/已, 曰/日, 錢/不…) hoặc **tôi chuẩn hóa dị thể** (塟→葬, 礼→禮, 㸔→看, 囘→回, 觧→解…). Bảng: `check/c2_bang_thay_chu.tsv`.
- 465 chỗ thay hiếm, không ghi chú. Kiểm ảnh 30 chỗ ngẫu nhiên (`check/sheets/han_mau_*.jpg`): 23 bản chép đúng theo ảnh hoặc là dị thể; **1 lỗi của tôi** (25-055-36 ảnh ghi 有啓必先, tôi chép 有開必先); 1 cần xem lại (25-088-06 肄/肆); 3 không định vị được trên ảnh; 2 là nhiễu dóng ký tự.
- **Chuẩn hóa dị thể chưa nhất quán:** 舘 18 / 館 24, 称 8 / 稱 21. Cần một quy tắc chung (Khôi quyết).

## Bước 4 — mẫu chấm độc lập
`check/mau60_cham_doc_lap.tsv` (seed 2026121125, 60/1.263 cặp, chỉ đọc), cột nhãn để trống cho người chấm.
