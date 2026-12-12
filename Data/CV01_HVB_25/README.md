# CV01 — HVB_25: Đăng khoa lục sưu giảng (登科錄搜講)

Bản làm lại ngày 11/12/2026, thay cho bản đã bị trả về (giáo viên chấm mẫu 151 cặp, 143 cặp lỗi). Toàn bộ cặp được dóng lại từ đầu theo từng tiểu sử. Không dùng lại cặp nào của bản cũ. Ngày 12/12/2026 bản này được soát lại toàn bộ 1.406 cặp có xem ảnh (Codex), đo lại bằng mẫu mới 141 cặp (Claude) rồi sửa tiếp (mục 6).

## 1. Kết quả

| Mục | Số liệu |
|---|---:|
| Số cặp Hán–Việt | **1.386** |
| Số dòng Hán (`03_text_sach/han.txt`) | 1.386 |
| Số dòng Việt (`03_text_sach/viet.txt`) | 1.386 |
| Kiểu dóng 1-1 / 1-n / n-1 / n-n | 717 / 269 / 77 / 323 |
| Số mục (tiểu sử, truyện, bài phú) | 118 |
| Chữ Hán trong các cặp | 38.865 |
| Âm tiết Việt trong các cặp | 46.650 |
| Cặp còn `[MASK]` (số token `[MASK]`) | 7 (9) |
| Cặp gắn cờ cần xem ảnh (`can_kiem_anh`) | 34 |
| Dòng trong sheet `notes` | 596 |
| Đoạn không dóng, có ghi lý do (sheet `CAN_RA_SOAT`) | 383 |

Tệp `04_dong_hang/HVB_25_parallel.tsv` là UTF-8, mỗi dòng có dạng `Hán<TAB>Việt`, không có dòng tiêu đề. Sheet `DONG_HANG` của `HVB_25_parallel.xlsx` giống hệt TSV, có thêm hàng tiêu đề `Hán`/`Việt`. Sheet `TRA_CUU` ghi cho từng dòng: mã cặp, ảnh Hán, trang PDF Việt, mục, kiểu dóng, ghi chú và cờ cần xem ảnh.

## 2. Nguồn tài liệu

| Phía | Tài liệu | Tệp | Định dạng, số trang | Phạm vi dùng | Văn bản thô |
|---|---|---|---|---|---|
| Hán | 登科錄搜講, bản chép tay | `01_nguon/han/DKLSG_han.pdf`, `01_nguon/han/images/nlvnpf-0146-001…146.jpg` | 146 ảnh trang đôi. Ảnh 1–143 là nội dung; ảnh 144 là thước màu kèm ảnh chụp lại tờ 1; ảnh 145–146 là bìa. | Ảnh 1–108 (phần có bản dịch). Ảnh 109–143 bản dịch không dịch (mục 3). | Văn bản **Việt Điển text 359** (https://viet-dien.com/read/359/1), do giáo viên giao. `02_ocr_tho/han/han_ocr_tho_theo_trang.txt` là văn bản này, có mốc `=====page N=====`. |
| Việt | Đăng khoa lục sưu giảng, bản dịch in | `01_nguon/viet/DKLSG_viet.pdf` | 241 trang PDF. Nội dung chính ở PDF 20–231 (trang in 1–211). PDF 232–241 là danh mục sách của nhà xuất bản. | PDF 20–216. PDF 217–231 là Phụ lục, bản Hán không có. | OCR Tesseract: `02_ocr_tho/viet/viet_ocr_tho_theo_trang.txt`. Bản OCR này chỉ dùng để rà soát. |

Bản PDF Việt có các lỗi sau:
- Thiếu trang in 73: PDF 92 là trang 72, PDF 93 là trang 74.
- PDF 74 lặp lại trang in 54.
- PDF 94 lặp lại trang in 74.
- Số tờ Hán chạy 一…一百 ở ảnh 1–100, rồi đếm lại từ 一 bắt đầu ở ảnh 101.

## 3. Phạm vi và những phần không dóng

- **Có bản dịch:** Hán ảnh 1–108 ↔ Việt PDF 20–206, cùng bài phú 掖庭羊車賦 (Hán tờ 48–49) ↔ phần "Dịch nghĩa" ở Việt PDF 213–216. Bản dịch in bài phú này ở cuối sách.
- **Chưa tìm thấy đối ứng trong bản dịch:**
  - Hán tờ 102–107: truyện Nguyễn Hiền (阮賢) kèm bài 鴨子辭鷄母游湖賦; truyện đất phát của Nguyễn Văn Huy (阮文徽) và Phùng Khắc Khoan (富庶公).
  - Dòng thống kê số trạng nguyên theo trấn ở cuối tờ 108.
  - Toàn bộ tờ 109–143. Đây là một phần đánh số tờ lại, gồm nhiều truyện khác.
  - Những đoạn này ghi trong `CAN_RA_SOAT`, không có cặp. Một số truyện ở tờ 109–143 trùng hoặc là dị bản của truyện ở phần trước đã có cặp, ví dụ H109 (sứ thần gặp họ Vũ) ứng với Việt PDF 76 đã dóng với H33, H130 (Lưu Tiệp) ứng với Việt PDF 157–158 đã dóng với H79–81. Không tạo cặp trùng. Chưa lập ánh xạ đủ từng truyện của 35 tờ này.
- **Bản Hán không có:**
  - Các lời bàn, đoạn và chú thích do bản dịch thêm.
  - Phần chữ Hán in lại và phiên âm trong bản dịch.
  - Phụ lục PDF 217–231: Bài hành trình ca, thơ Hạch Đông Ôn, thơ Hồ Xuân Hương, văn tế và thơ đề đền Phạm Đình Trọng, ca trù.
  - Tất cả đều không dóng và có ghi lý do trong `CAN_RA_SOAT`.
- **Thứ tự cặp** theo bản Hán. Ở những chỗ bản dịch đảo thứ tự (Phạm Bảo; chuyện quan Võ với chuyện Thám hoa; giai thoại thi cử), cặp vẫn đứng theo thứ tự Hán, còn cột `viet_pdf` cho biết vị trí trong bản dịch.

## 4. Quy tắc xử lý

**Đơn vị dóng**
- Đơn vị dóng là câu hoặc nhóm câu trọn nghĩa.
- Chỉ cắt cặp ở chỗ cả hai vế cùng kết thúc câu. Khi không chắc thì gộp (n-n).
- Không cắt ở dấu phẩy hay dấu chấm phẩy để tăng số cặp.
- Tiêu đề tên người bên Việt được ghép vào cặp mở đầu tiểu sử (1-n).

**Vế Việt**
- Vế Việt được chép theo ảnh bản in, giữ nguyên lỗi in, không sửa lời dịch.
- Đoạn bản dịch thêm hẳn (lời bàn, chuyện khác, cước chú) thì bỏ và ghi vào `CAN_RA_SOAT`.
- Lời giải thích ngắn trong ngoặc, cùng câu, thì giữ.

**Vế Hán**
- Vế Hán lấy văn bản Việt Điển do giáo viên giao làm nền. Vế Hán trong cặp dùng lại nguyên chữ và nguyên dị thể của văn bản này, kể cả các dạng như 塟, 礼, 㸔, 㑹.
- Ở ảnh 1–96, những chỗ văn bản đọc sai so với ảnh (ví dụ 八→入, 曰→日, 錢→不, 臣呈隱→臣呈陛下) được sửa theo ảnh và ghi trong cột `note`.
- Chú thích chữ nhỏ trong bản Hán để trong `（）`. Chữ đọc không chắc ghi `[MASK]`. Chữ son ghi ở lề không chép.
- Ở ảnh 96–143, vế Hán được cắt nguyên văn bằng script, theo mốc đầu và mốc cuối của từng cặp. Script kiểm tra mỗi cặp bắt đầu đúng chỗ cặp trước kết thúc, nên không sót đoạn Hán nào. Chỉ xem ảnh ở ranh giới cặp, chú thích nhỏ và tên riêng.

**Khi bản dịch lược hoặc lệch**
- Bản dịch lược hẳn một vế Hán thì cắt vế đó khỏi vế Hán và ghi notes.
- Lược hoặc lệch vài chữ (tên, số, chức danh, năm khoa) thì giữ cặp và ghi trong `note`.
- Lỗi dịch không sửa trong cột Việt.

**`notes.xlsx` gồm ba sheet**
- `notes`: 596 dòng. Các cột: Tên tài liệu, Câu Hán, Câu Việt, Loại lỗi, Bản chỉnh sửa, Dòng trong file dóng hàng, Mã cặp, Ghi chú.
- `CAN_RA_SOAT`: 383 đoạn không dóng hoặc đã cắt khỏi cặp, mỗi đoạn có lý do.
- `CAN_KIEM_ANH`: 34 cặp còn chỗ đọc ảnh chưa chắc.

## 5. Công cụ và vai trò của trợ lý AI

- **Script Python của nhóm** (trong bản làm việc của nhóm, không kèm gói nộp):
  - `render.sh`: cắt ảnh trang Hán và Việt.
  - `b_make.py`: cắt vế Hán theo mốc và kiểm tra tính liền mạch.
  - `b_tra_dithe.py`: trả dị thể về dạng văn bản Việt Điển.
  - `b_sua_soat_toan_bo.py`, `b_sua_sau_mau141.py`: áp các sửa của lượt soát toàn bộ và của mẫu đo sau sửa, có log.
  - `b_export.py`: xuất TSV, XLSX, notes.
- openpyxl dùng để ghi Excel. Không chạy OCR hay API mới cho bản làm lại này.
- **Trợ lý AI (Claude):**
  - đọc ảnh trang đôi Hán và ảnh bản in Việt, đề xuất ranh giới cặp;
  - chép vế Việt theo ảnh, viết script, rà cặp nghi vấn;
  - chấm mẫu tự kiểm tra.
- **Codex, lượt soát toàn bộ 12/12/2026:** đối chiếu 1.406 cặp với ảnh hai phía và ranh giới; ghi từng quyết định, sửa bằng `b_sua_soat_toan_bo.py` luôn đọc từ bản sao trước soát; xuất lại và validate. Chỉ sửa lỗi chép theo ảnh, không sửa nghĩa bản dịch.
- **Claude, đo sau sửa 12/12/2026:** chấm mẫu mới 141 cặp trên bản sau soát toàn bộ, gộp các cặp bị cắt ở dấu phẩy, sửa 2 lỗi trong mẫu.
- Đầu ra của AI không mặc nhiên được coi là đúng. Những chỗ chưa chắc được giữ trong cột `note`, trong `CAN_KIEM_ANH` hoặc ghi `[MASK]`. Không dùng AI để dịch bù phần thiếu.

## 6. Tự kiểm tra

**Cách lấy và chấm mẫu**
- Mẫu ngẫu nhiên 10% có **141 cặp**, rút bằng `random.Random(20261211).sample` trên 1.407 dòng (bản tại thời điểm rút mẫu). **Seed: 20261211.**
- Chấm từng cặp theo ba nhãn OMISSION, ADDITION, MISSING. Kết quả nằm trong `tu_kiem_tra_10pct.tsv`, ghi theo văn bản cặp tại thời điểm rút mẫu. Hai cột cuối `so_dong_hien_tai`, `trang_thai_hien_tai` cho biết cặp đó ở dòng nào trong bản hiện tại và có bị sửa trong lượt soát toàn bộ này không (kể cả chỉ ghi chú/cờ; thống kê dưới đây).

| Nhãn | Số cặp |
|---|---:|
| OMISSION | 1 |
| ADDITION | 1 |
| MISSING | 0 |
| **Tổng lỗi** | **2/141 = 1,4%** (Wilson 95%: 0,4%–5,0%) |

Có 3 cặp lệch nhẹ: bản dịch tóm lược hoặc thêm một vế ngắn trong cùng câu. Ba cặp này được ghi chú nhưng không tính là lỗi. Nếu tính cả chúng, tỷ lệ là 5/141 = 3,5% (Wilson 95%: 1,5%–8,0%).

**Sửa sau khi chấm.** Mẫu được giữ nguyên, không rút lại.
1. Cặp dòng 441 (OMISSION): cắt khỏi vế Hán phần bản dịch không dịch, gồm 参従刑部尚書 và một chú thích nhỏ.
2. Cặp dòng 810 (ADDITION): bỏ câu "Đó là thần-rắn thác sinh ra ông vậy..." mà bản dịch thêm.
3. Rà lỗi cùng kiểu trên toàn file:
   - Cắt thêm khỏi vế Hán 17 vế mà bản dịch lược hẳn, lần theo ghi chú "bản dịch lược/không dịch".
   - Bỏ khỏi vế Việt 4 câu bản dịch thêm đứng riêng (25-066-08, 25-102-22, 25-115-01, 25-116-01).
   - Mọi chỗ cắt và bỏ đều ghi trong `CAN_RA_SOAT`.

**Kiểm độc lập (11/12)**
- Một lượt kiểm AI riêng (Codex), không tham gia dóng, rút mẫu mới 60 cặp bằng `random.Random(20261212).sample(range(1407), 60)`, xem ảnh cả hai phía. Kết quả: **9/60 lỗi = 15,0%** (Wilson 95%: 8,1–26,1%), gồm 6 ADDITION, 3 OMISSION, 0 MISSING. Nếu bỏ 1 lỗi nhẹ: 13,3%.
- Như vậy tỷ lệ tự chấm 1,4% ở trên là quá lạc quan. Người dóng đã xếp những chỗ bản dịch thêm hoặc lược một vế trong cùng câu là "lệch nhẹ", còn lượt kiểm độc lập tính là lỗi. **15,0% là tỷ lệ mẫu 60 trước lượt soát toàn bộ ở dưới.**
- Đã sửa cả 9 cặp lỗi và các cặp cùng kiểu Codex tìm thêm (ví dụ chuyển chú thích Nguyễn Nham về đúng cặp 25-042-02, bỏ cặp 25-065-29 vì bản dịch chỉ tóm một câu ngắn).
- Sau đó rà cùng kiểu trên toàn file theo ghi chú "bản dịch thêm/lược": bỏ 30 vế hoặc câu Việt do bản dịch thêm (sự kiện, lời giải thích, lời bàn) và cắt 14 vế Hán mà bản dịch lược hẳn. Khác biệt nhỏ về tuổi, tên hiệu, niên hiệu, địa danh thì giữ và ghi chú.
- Trạng thái sau sửa của từng cặp trong mẫu 60 được lưu trong bản làm việc của nhóm (không kèm gói nộp). Không rút mẫu mới để tính lại tỷ lệ.

**Soát toàn bộ (Codex, 12/12/2026)**

Đã xem ảnh Hán và PDF Việt cho đủ 1.406/1.406 cặp, theo thứ tự TSV, lưu biên bản `check/soat_toan_bo.tsv` trong bản làm việc. Chuẩn chặt tính cả vế thêm/lược trong cùng câu; miễn trừ lời giải thích ngắn trong ngoặc và khác vài chữ về tên, số, chức danh, tuổi, năm khoa.

| Trước sửa trên toàn bộ 1.406 cặp | Số |
|---|---:|
| DAT | 1224 |
| OMISSION | 94 |
| ADDITION | 88 |
| MISSING | 0 |
| Tỷ lệ lỗi dóng trước sửa | 12.94% |
| CHEP_VIET / CHU_HAN / MASK | 10 / 2 / 1 |

| Thao tác đã áp dụng | Số |
|---|---:|
| V | 99 |
| H | 99 |
| VREP | 10 |
| HREP | 3 |
| MOVE | 2 |
| DROP | 0 |
| N | 343 |

Có 528 cặp thay chữ, ranh giới, ghi chú hoặc cờ; riêng 186 cặp có thay chữ trong hai vế. 198 đoạn cắt được ghi nguyên văn và lý do trong `lo/lo35_soat_toan_bo_bo.tsv`; không bỏ cả cặp. N chỉ ghi chú/cờ, không sửa chữ. Ngay sau lượt này dữ liệu vẫn 1.406 cặp, 34 cờ Có, 7 cặp còn [MASK] (số cặp cuối cùng là 1.386, xem phần đo sau sửa). Cờ cũ đã đọc rõ được bỏ; chỗ chưa chắc giữ Có.

Còn 34 cặp **CHƯA CHẮC**; 7 cặp trong số đó được chấm nhãn lỗi theo phán đoán tốt nhất và nằm trong tỷ lệ trước sửa. Không cắt hay thay chữ ở các cặp này; chỉ ghi chú để người kiểm xem tiếp:

| Dòng | Mã cặp | Ảnh Hán / PDF Việt | Nhãn trước sửa |
|---|---|---|---|
| 22 | 25-004-06 | 2 / 22 | DAT |
| 48 | 25-006-03 | 3 / 26 | DAT |
| 59 | 25-007-11 | 4 / 28 | DAT |
| 74 | 25-007-26 | 5 / 29 | DAT |
| 200 | 25-018-10 | 14 / 44 | DAT |
| 218 | 25-021-01 | 15 / 46 | DAT |
| 235 | 25-021-18 | 16 / 48 | DAT |
| 284 | 25-026-16 | 19 / 52 | DAT |
| 319 | 25-026-51 | 21 / 55 | DAT |
| 347 | 25-029-11 | 22–23 / 61 | DAT |
| 355 | 25-029-19 | 23 / 62 | DAT |
| 403 | 25-031-02 | 26 / 66 | DAT |
| 439 | 25-033-08 | 29 / 69 | DAT |
| 500 | 25-039-04 | 34 / 78 | DAT |
| 547 | 25-045-01 | 37 / 83 | DAT |
| 565 | 25-047-06 | 39 / 85 | DAT |
| 570 | 25-047-11 | 39 / 85 | DAT |
| 592 | 25-049-05 | 41 / 89 | DAT |
| 610 | 25-052-02 | 42 / 92 | DAT |
| 611 | 25-052-03 | 42 / 92 | DAT |
| 720 | 25-056-09 | 50 / 103 | DAT |
| 784 | 25-062-06 (đã gộp vào 25-062-05) | 54 / 111 | OMISSION |
| 903 | 25-073-06 | 65–66 / 134 | DAT |
| 928 | 25-075-04 | 68 / 138 | DAT |
| 983 | 25-080-04 | 72–73 / 147 | DAT |
| 990 | 25-080-11 | 73 / 147 | ADDITION |
| 991 | 25-080-12 | 73 / 147 | OMISSION |
| 1052 | 25-082-10 | 78 / 156 | DAT |
| 1061 | 25-082-19 | 79 / 156 | OMISSION |
| 1107 | 25-083-13 | 82 / 163–164 | OMISSION |
| 1277 | 25-102-30 | 96 / 191–192 | DAT |
| 1304 | 25-104-13 | 98 / 195 | OMISSION |
| 1355 | 25-113-02 | 101 / 201 | OMISSION |
| 1375 | 25-115-15 | 102 / 203–204 | DAT |

Đã rà đủ 1.406 cặp sau sửa theo kiểu lời bàn, nguyên nhân thêm, chuỗi thao tác, [MASK] và cờ; 613 cặp trúng mẫu được ghi trong `check/soat_toan_bo_cung_kieu.tsv`. Đây là rà từ khóa kết hợp biên bản ảnh đã xem, không phải mẫu kiểm mới. Hai nghi vấn validate đã xem lại: dòng 218 là chú thích tên ngắn (còn cờ chữ nhỏ); dòng 576 có 十條 trong văn tế, không phải nhãn/mốc trang. Validate: **LỖI: không có; CẢNH BÁO: không có**.

Mẫu 141 cặp giữ nguyên mã, thứ tự, hai vế lúc rút, nhãn và ghi chú cũ; chỉ hai cột cuối được cập nhật theo bản cuối: Không đổi: 86, Đã sửa sau soát toàn bộ: 51, Đã gộp vào cặp trước (sau mẫu 141): 3, Đã sửa sau mẫu 141: 1. Trạng thái Đã sửa gồm cả sửa ghi chú/cờ. Số dòng trong bảng 34 cặp CHƯA CHẮC ở trên là số dòng của bản cuối.

**Đây là lượt soát của Codex và số lỗi trước sửa trên toàn bộ; chưa phải mẫu đo sau sửa.** Không suy ra tỷ lệ lỗi còn lại bằng 0 từ validate. Chưa có chuyên gia Hán Nôm kiểm lại 34 chỗ chưa chắc hay đo chất lượng sau sửa.

**Đo sau sửa (Claude, 12/12/2026)**
- Rút mẫu mới **141 cặp** trên bản sau soát toàn bộ (1.406 cặp) bằng `random.seed(20261213); random.sample(range(1406), 141)`. **Seed: 20261213.** Chấm theo chuẩn chặt như trên, đọc hai vế cùng các đoạn đã cắt của từng cặp; mở ảnh ở cặp nghi vấn.
- Kết quả: **2/141 = 1,4%** (Wilson 95%: 0,4–5,0%), cả hai là ADDITION: 25-022-17 (bản dịch thêm "Bà cứ nói" sau 公曰何害) và 25-102-33 (bản dịch thêm câu so sánh sức học, Hán không có; vế Hán 聰明異常 không được dịch). Nếu tính cả 4 cặp sát ngưỡng (thêm vài chữ như "thiên hạ không hai", "là do thất-tiết"): **6/141 = 4,3%** (Wilson 95%: 2,0–9,0%).
- Giới hạn: người chấm là người đã dóng bản gốc (không phải các sửa của Codex); lượt chấm này không mở ảnh cho mọi cặp nên không đo lỗi chép chữ. Nên đọc tỷ lệ lỗi sau soát toàn bộ là **khoảng 2–4%**.
- **Sửa sau mẫu** (`b_sua_sau_mau141.py`, log `check/sua_sau_mau141_log.tsv` trong bản làm việc):
  1. Sửa 2 cặp lỗi trên theo ảnh Việt PDF 49 và 192; phần cắt ghi trong `CAN_RA_SOAT`.
  2. Gộp **20 chỗ vế Việt bị cắt ở dấu phẩy** (câu Việt của cặp trước chưa hết, cặp sau viết tiếp bằng chữ thường, vd. "Quan trường khen ngợi," / "lấy ông đỗ.") vào cặp trước, kiểu n-n. Số cặp còn **1.386**.
  - Mẫu không rút lại sau khi sửa.

**Giới hạn**
- Cả hai lượt chấm đều do AI. Chưa có chuyên gia Hán Nôm chấm.
- Phần vế Hán ảnh 1–96 có sửa theo ảnh, nhưng chưa phải chỗ nào cũng có ghi chú riêng.

## 7. Cấu trúc

```text
CV01_HVB_25/
├── 01_nguon/han/        DKLSG_han.pdf, images/ (146 ảnh)
├── 01_nguon/viet/       DKLSG_viet.pdf
├── 02_ocr_tho/han/      han_ocr_tho_theo_trang.txt (văn bản Việt Điển 359, mốc =====page N=====)
├── 02_ocr_tho/viet/     viet_ocr_tho_theo_trang.txt (OCR Tesseract, mốc =====page N=====)
├── 03_text_sach/        han.txt, viet.txt (1.386 dòng, khớp từng dòng với TSV)
├── 04_dong_hang/        HVB_25_parallel.tsv, HVB_25_parallel.xlsx (DONG_HANG, TRA_CUU)
├── notes.xlsx           notes (596), CAN_RA_SOAT (383), CAN_KIEM_ANH (34)
├── tu_kiem_tra_10pct.tsv
└── README.md
```
