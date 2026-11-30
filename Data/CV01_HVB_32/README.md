# HVB_32 — Lịch triều hiến chương loại chí, Văn tịch chí (Quyển 42–45)

## Bản đóng gói sau kiểm tra nhanh

Đã kiểm tra TSV và Excel có cùng 2.218 cặp, đủ tham chiếu 144 trang Việt. Đã đối chiếu nhanh văn bản Việt tại PDF 40, 100 và 140 với các hàng tương ứng; các câu tiếp trang có thể nằm ở hàng của trang liền kề. Đây là kiểm tra chọn mẫu, chưa xác nhận toàn bộ nội dung và căn chỉnh. Bốn hàng còn `[MASK]`, 24 cặp chưa xác định được trang scan Hán và danh sách `CAN_KIEM_ANH` còn 926 cặp cần lưu ý.

## Kết quả hiện có

- **2.218 cặp Hán–Việt dự thảo** trong `04_dong_hang/HVB_32_parallel.tsv` và các sheet `DONG_HANG`, `TRA_CUU` của `HVB_32_parallel.xlsx`. Các hàng được xếp theo số trang Việt PDF đầu tiên.
- Đã có tham chiếu đến cả 144 trang Việt PDF. Các cặp mới ở trang 137–139 dùng ảnh Việt và OCR Hán Việt Điển. Cần rà thêm độ phủ nội dung và thứ tự trong trang.
- 4 cặp có `[MASK]`. Sheet `CAN_KIEM_ANH` có 926 cặp được gắn cờ. Tệp mẫu giữ 222 cặp và trạng thái đối chiếu theo từng dòng.

## Nguồn và xử lý

| Phía | Tệp gốc | Dữ liệu thô | Bản làm sạch |
|---|---|---|---|
| Hán | `01_nguon/han/han_scan_q42-45.pdf`, `han_vietdien_q39-49.txt` | `02_ocr_tho/han/han_vietdien_q39-49_raw.txt` | `03_text_sach/han.txt` |
| Việt | `01_nguon/viet/viet_scan_q42-45.pdf` | `02_ocr_tho/viet/viet_ocr_raw.txt` | `03_text_sach/viet.txt` |

PDF là nguồn gốc; không kèm ảnh tách trang theo yêu cầu. OCR Việt dùng mô hình tiếng Anh, có sai dấu và tên riêng, chỉ hỗ trợ tìm vị trí. Văn bản sạch xuất từ các cặp dự thảo, không có nghĩa đã xác minh. Lô làm việc gốc được giữ trong [bản checkpoint trước](https://chatgpt.com/library?file_id=libfile_5ac00aac6db8819199178727c0c3ae94&account_id=personal); bảng TRA_CUU giữ tên và dòng nguồn của lô để truy nguyên.

## Bảng ghi chú

`notes.xlsx` có sheet `notes`, `CAN_RA_SOAT`, `CAN_KIEM_ANH`, theo mẫu HVB_31. Các số dòng tham chiếu đã cập nhật theo thứ tự mới. Nghi vấn chưa phải kết luận đã xác minh.

## Những điểm chưa giải quyết

1. Hai mục Bình Nam thực lục và Phủ biên tạp lục có lần lượt 3 và 21 cặp bổ sung. Phía Việt dùng scan trang 137–139. Phía Hán dùng mốc trang 264–267 trong `han_vietdien_q39-49.txt`. Scan Hán PDF 98–100 đi qua các mục kế cận mà không có hai đoạn tương ứng. Bảng tra cứu ghi `Chưa xác định` ở cột trang PDF Hán của các cặp này.
2. Rà tiếp mặt chữ, ranh giới, thứ tự và độ phủ nội dung. Ưu tiên các dị biệt và các chữ có `[MASK]`.

## Cấu trúc

```text
HVB_32/
├── 01_nguon/han/       PDF và văn bản Hán gốc
├── 01_nguon/viet/      PDF bản dịch
├── 02_ocr_tho/han/     TXT Hán thô
├── 02_ocr_tho/viet/    TXT OCR Việt thô
├── 03_text_sach/       han.txt, viet.txt
├── 04_dong_hang/       HVB_32_parallel.tsv, HVB_32_parallel.xlsx
├── notes.xlsx
├── tu_kiem_tra_10pct.tsv
└── README.md
```

**Tình trạng:** dự thảo, chưa đủ cơ sở chứng nhận hoàn thành. SHA-256 TSV: `ec9c8270470567bf8685b7995281f2f52c6a514db989d9a060a84e24ab0e45ae`.

## Kiểm tra và chỉnh sửa

- Kiểm tra cấu trúc, định dạng và đường kẻ của Excel theo mẫu HVB_31. Hàng dài được tăng chiều cao theo nội dung.
- Đọc ảnh Việt PDF 52, 76, 100 và 137 cùng các vị trí Hán liên quan. Bổ sung vế giới thiệu bài thơ Lên núi Lễ Đễ ở cặp `32-follow-665` và sửa một chữ ở cặp `32-follow-1013` theo ảnh. Giữ hai cặp cùng câu “Khách đến sư không nói” vì chúng xuất hiện trong hai bài thơ khác nhau ở trang 52 và 76.
- Sau khi thêm cặp ở trang 137–139, cập nhật số dòng trong các sheet ghi chú, bảng tra cứu và mẫu. Phạm vi đối chiếu ảnh là các đoạn ghi trên và những vị trí được ghi cụ thể trong bảng mẫu.

## Đối chiếu ảnh bổ sung

- Hán PDF 6–7 / Việt PDF 6: phục hồi bốn tiêu đề đầu mục. Giữ các dị biệt giữa hai bản và đánh dấu các nét chưa rõ.
- Hán PDF 53–54 / Việt PDF 84–85: đặt Tự thuật II trước Ngụ hứng I, bổ sung đầu đề Ngụ hứng và gắn trang theo phần dịch. Khôi phục chữ 了 trong 償了.
- Hán PDF 88 / Việt PDF 128: bổ sung cách đọc 緇塵迥隔; giữ cờ kiểm chữ vì ảnh mờ.
- Việt PDF 137–139: đối chiếu lại lời dịch của Bình Nam thực lục và Phủ biên tạp lục. Cần tìm ảnh Việt Điển ở mốc 264–267 để rà phía Hán của 24 cặp này và bốn cặp còn dấu `[MASK]`.

### Nguồn hỗ trợ nhận chữ

- [Hoàng Việt thi tuyển, bản Thư viện Nam Kinh](https://upload.wikimedia.org/wikipedia/commons/2/21/NJlib-0116044-0002_%E7%9A%87%E8%B6%8A%E8%A9%A9%E9%81%B8%E5%85%AD%E5%8D%B7.pdf), bài Tự thuật, hỗ trợ nhận chữ 了 trên ảnh Hán PDF 54.
- [Việt Nam thế chí tự](https://www.thivien.net/H%E1%BB%93-T%C3%B4ng-Th%E1%BB%91c/Vi%E1%BB%87t-Nam-th%E1%BA%BF-ch%C3%AD-t%E1%BB%B1/poem-pwYVzZ3mpuX7PHg6BRMRqA), bản chép tham chiếu cho 緇塵迥隔.
- [Bộ sưu tập Việt Điển](https://viet-dien.com/collection?lang=vi) có mục q39–49. [Bản Phủ biên tạp lục R.1605](https://lib.nomfoundation.org/collection/1/volume/884/) có lời tựa để so chữ khi đối chiếu dị bản. Hai nguồn này là đầu mối tìm ảnh cho lượt sau.

## Chuẩn hóa định dạng bản nộp nhóm (29/11/2026)

TSV đã bỏ dòng tiêu đề và lưu hai cột bằng ký tự tab, không thay đổi các cặp. Đã giải mã cách bọc dấu ngoặc kép CSV để giá trị TSV khớp nguyên văn Excel. Hai sheet DONG_HANG/TRA_CUU đã bỏ 173 dòng trống cuối, giữ mọi giá trị ô có nội dung. Mã SHA-256 ở trên là mã TSV sau chuẩn hóa. README giữ các giới hạn và đánh giá của bản thành viên bàn giao; bước tổng hợp không đánh giá lại nội dung.
