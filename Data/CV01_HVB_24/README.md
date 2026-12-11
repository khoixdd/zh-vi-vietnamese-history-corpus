# CV01 — HVB_24: Ngự chế Việt sử tổng vịnh (御製越史總詠集)

Bản làm lại ngày 11/12/2026, thay cho bản đã bị trả về (giáo viên chấm mẫu 324 cặp, 300 cặp lỗi). Toàn bộ cặp được dóng lại từ đầu, không dùng lại cặp nào của bản cũ. Bản cũ dóng tự động nên ranh giới cặp trôi dần. Bản này dóng theo từng mục: mỗi cặp được cắt từ văn bản liên tục của hai bên bằng mốc đầu và mốc cuối, và script kiểm tra cặp sau bắt đầu đúng chỗ cặp trước kết thúc.

## 1. Kết quả

| Mục | Số liệu |
|---|---:|
| Số cặp Hán–Việt | **3.177** |
| Số dòng Hán (`03_text_sach/han.txt`) | 3.177 |
| Số dòng Việt (`03_text_sach/viet.txt`) | 3.177 |
| Kiểu dóng 1-1 / 1-n / n-1 / n-n | 2.155 / 779 / 55 / 188 |
| Số mục (bài tựa, biểu, phàm lệ, từng nhân vật, bài vịnh, tổng bình) | 237 |
| Chữ Hán trong các cặp | 71.256 |
| Âm tiết Việt trong các cặp | 96.545 |
| Văn bản Hán đã đi qua (gồm cả đoạn bỏ có ghi lý do) | 73.634/73.634 ký tự (100%) |
| Văn bản Việt đã đi qua | Tập Thượng PDF 1–323, Trung 1–227, Hạ 1–207 (hết cả ba tập) |
| Cặp còn `[MASK]` | 0 |
| Cặp gắn cờ cần xem ảnh (`CAN_KIEM_ANH`) | 340 |
| Dòng trong sheet `notes` | 1.150 |
| Đoạn không dóng, có ghi lý do (sheet `CAN_RA_SOAT`) | 625 |

Tệp `04_dong_hang/HVB_24_parallel.tsv` là UTF-8, mỗi dòng có dạng `Hán<TAB>Việt`, không có dòng tiêu đề. Sheet `DONG_HANG` của `HVB_24_parallel.xlsx` giống hệt TSV, có thêm hàng tiêu đề `Hán`/`Việt`. Sheet `TRA_CUU` ghi cho từng dòng: mã cặp, trang Hán, tập và trang PDF Việt, mục, kiểu dóng, ghi chú và cờ cần xem ảnh.

## 2. Nguồn tài liệu

| Phía | Tài liệu | Tệp | Số trang | Phạm vi dùng | Văn bản thô |
|---|---|---|---|---|---|
| Hán | 御製越史總詠集, bản in khắc gỗ | `01_nguon/han/NCVSTV_Tap_{Thuong,Trung,Ha}_han.pdf` | 318 / 239 / 176 trang PDF | Toàn bộ | Văn bản Hán có sẵn từ Việt Điển, 159 trang. `02_ocr_tho/han/han_ocr_tho_theo_trang.txt` là văn bản này, có mốc `=====page N=====`. |
| Việt | Ngự chế Việt sử tổng vịnh, bản dịch Hồng Liên – Lê Xuân Giáo, 3 tập | `01_nguon/viet/NCVSTV_Tap_{Thuong,Trung,Ha}_viet.pdf` | 323 / 227 / 207 trang PDF | Toàn bộ | OCR bỏ phiếu ba mô hình (Tesseract `tessdata_best`, VietOCR `vgg_transformer`, PaddleOCR 2.9.1): `02_ocr_tho/viet/tap_{thuong,trung,ha}_ocr_tho_theo_trang.txt`, có mốc `=====page N=====`. |
| Song ngữ | Bản PDF gốc đầy đủ của ba tập (phần Việt và phần Hán in chung) | `01_nguon/goc_song_ngu/` | 644 / 468 / 384 trang PDF | Đối chiếu | Hai thư mục `han/`, `viet/` được tách ra từ các bản này. |

Số trang Hán trong `TRA_CUU` là số trang của văn bản Việt Điển (1–159), không phải số trang PDF Hán. Khi xem ảnh, tìm theo tên mục trong PDF Hán cùng tập.

## 3. Phạm vi và những phần không dóng

- **Có cặp:** bài tựa, biểu dâng, phàm lệ, toàn bộ phần tiểu sử, bài vịnh và lời bình của các quyển, cùng tổng bình cuối sách.
- **Không dóng, có ghi lý do trong `CAN_RA_SOAT`:**
  - Bên Việt: bìa, lời giới thiệu, chức danh người dịch, mục lục, bảng đính chính, đầu trang, phần phiên âm và "Nguyên văn" của bài thơ, chú thích của người dịch.
  - Bên Hán: danh sách chức danh người kiểm duyệt, tên quyển, đề mục, và vài lời chú nhỏ mà bản dịch đưa xuống chú thích tách rời.
  - Chữ Hán bị bỏ chiếm 3,2% văn bản Hán.
- **Bài thơ:** mỗi bài vịnh là một cặp, vế Việt lấy bản "Tạm dịch"/"Dịch nghĩa". Khi bản dịch có nhiều bản dịch thơ cho cùng một bài thì giữ cả.
- **Lời bình** (従善公綿審奉閱…) được ghép với đoạn "Phê bình"/"Lời phê" tương ứng bên Việt.

## 4. Quy tắc xử lý

**Đơn vị dóng**
- Đơn vị dóng là câu hoặc nhóm câu trọn nghĩa. Không cắt ở dấu phẩy hay dấu chấm phẩy để tăng số cặp. Khi không chắc ranh giới thì gộp (n-n).
- Tiêu đề tên người bên Việt được ghép vào cặp mở đầu mục (1-n).

**Vế Việt**
- Vế Việt cắt nguyên văn từ văn bản OCR bằng mốc đầu và mốc cuối, không gõ lại lời dịch. Lỗi OCR được chấp nhận.
- Riêng 80 cặp ưu tiên đã đối chiếu ảnh (mục 6): chữ OCR đọc sai mà nhìn rõ trong ảnh thì được sửa, ghi `OCR Việt X→Y (ảnh PDF … tr.N)` trong `note`.
- Đoạn bản dịch thêm hẳn (lời bàn, chú thích dài) thì cắt khỏi vế Việt và ghi vào `CAN_RA_SOAT`. Lời giải thích ngắn trong ngoặc, cùng câu, thì giữ.
- Lỗi dịch (sai số, sai tên, lệch nghĩa) không sửa, chỉ ghi trong `notes`.

**Vế Hán**
- Vế Hán cắt nguyên văn từ văn bản Việt Điển, giữ dị thể. Chú thích chữ nhỏ để trong `（）`.
- Chỗ văn bản đọc sai so với ảnh trong 80 cặp ưu tiên thì sửa theo ảnh, ghi `OCR Hán X→Y` (ví dụ 24-097-12: văn bản thiếu vế 今反與宦官戲, ảnh PDF Hán tập Thượng tr.275 có).
- Bản dịch lược hẳn một vế Hán thì cắt vế đó khỏi vế Hán và ghi `CAN_RA_SOAT`.

**`notes.xlsx` gồm ba sheet**
- `notes` (1.150 dòng): Tên tài liệu, Câu Hán, Câu Việt, Loại lỗi, Bản chỉnh sửa, Dòng trong file dóng hàng, Mã cặp, Ghi chú, Cần xem ảnh.
- `CAN_RA_SOAT` (625 đoạn): đoạn không dóng hoặc đã cắt khỏi cặp, kèm nguyên văn và lý do.
- `CAN_KIEM_ANH` (340 cặp): cặp còn chỗ chưa đối chiếu ảnh. Trong đó 247 cặp chỉ vì đoạn kết thúc bằng dấu phẩy OCR, 91 cặp giữ nguyên chữ OCR chưa xem ảnh, 2 cặp đã xem ảnh nhưng chưa chắc (24-200-14, 24-205-29).

## 5. Công cụ và vai trò của trợ lý AI

- **Script Python của nhóm** (trong bản làm việc trên GitHub của nhóm, không kèm gói nộp):
  - `s24.py`: cắt hai vế theo mốc và kiểm tra liền mạch;
  - `rebuild.py`: dựng lại mọi lô từ đặc tả;
  - `export24.py`: xuất TSV, XLSX, notes.
- openpyxl dùng để ghi Excel. Không chạy OCR hay API mới cho bản làm lại.
- **Trợ lý AI:**
  - Claude viết công cụ, dóng phần đầu sách (từ bài tựa đến đầu quyển 6) và kiểm độc lập mẫu ở mục 6.
  - Codex dóng phần còn lại, chấm mẫu tự kiểm, xuất gói và đối chiếu ảnh 80 cặp ưu tiên. Thành viên nhóm điều khiển và duyệt các bước này.
- Đầu ra của AI không mặc nhiên được coi là đúng. Chỗ chưa chắc được ghi trong `note` và `CAN_KIEM_ANH`. Không dùng AI để dịch bù phần thiếu.

## 6. Tự kiểm tra

**Mẫu ngẫu nhiên 10%**
- Rút **323 cặp** bằng `random.Random(20261211).sample` trên 3.222 cặp (bản tại thời điểm rút mẫu, trước khi gộp các cặp bị cắt ở dấu phẩy). **Seed: 20261211.**
- Chấm theo ba nhãn OMISSION, ADDITION, MISSING. Kết quả nằm trong `tu_kiem_tra_10pct.tsv`, ghi theo văn bản cặp lúc rút mẫu. Các cột cuối cho biết mã cặp và dòng hiện tại cùng cách xử lý.

| Nhãn | Số cặp |
|---|---:|
| OMISSION | 3 |
| ADDITION | 6 |
| MISSING | 7 |
| **Tổng lỗi (trước sửa)** | **16/323 = 4,95%** (Wilson 95%: 3,1%–7,9%) |

- Đã sửa cả 16 cặp lỗi và rà lỗi cùng kiểu trên toàn file (gộp ranh giới cắt ở dấu phẩy, cắt vế thêm/lược). Mẫu giữ nguyên, không rút lại.

**Kiểm độc lập**
- Một lượt kiểm riêng (Claude, không tham gia dóng phần này) rút 30 cặp trong phần Codex dóng (từ giữa quyển 6 đến hết sách) bằng `random.seed(1112)`: 29 cặp đúng, 1 cặp nghi thiếu vế (24-205-29), tức 1/30 = 3,3% (Wilson 95%: 0,6%–16,7%).
- Đối chiếu ảnh 80 cặp ưu tiên (cờ có lý do cụ thể như khác số, khác tên, chữ hỏng):
  - đã xem đủ 80/80;
  - sửa OCR Hán ở 72 cặp và OCR Việt ở 66 cặp;
  - còn 2 cặp chưa chắc.
  - Lượt kiểm này có chủ đích, không phải mẫu ngẫu nhiên, nên không dùng để tính tỷ lệ lỗi.

**Giới hạn**
- Mẫu 10% được chấm trên văn bản, chưa xem ảnh. Các lượt chấm đều do AI, chưa có chuyên gia Hán Nôm chấm.
- Tỷ lệ 4,95% là trước khi sửa. Không có số đo sau sửa.

## 7. Cấu trúc

```text
CV01_HVB_24/
├── 01_nguon/han/          NCVSTV_Tap_{Thuong,Trung,Ha}_han.pdf
├── 01_nguon/viet/         NCVSTV_Tap_{Thuong,Trung,Ha}_viet.pdf
├── 01_nguon/goc_song_ngu/ 3 tập PDF song ngữ gốc
├── 02_ocr_tho/han/        han_ocr_tho_theo_trang.txt (Việt Điển, mốc =====page N=====)
├── 02_ocr_tho/viet/       tap_{thuong,trung,ha}_ocr_tho_theo_trang.txt (OCR, mốc =====page N=====)
├── 03_text_sach/          han.txt, viet.txt (3.177 dòng, khớp từng dòng với TSV)
├── 04_dong_hang/          HVB_24_parallel.tsv, HVB_24_parallel.xlsx (DONG_HANG, TRA_CUU)
├── notes.xlsx             notes (1.150), CAN_RA_SOAT (625), CAN_KIEM_ANH (340)
├── tu_kiem_tra_10pct.tsv
└── README.md
```
