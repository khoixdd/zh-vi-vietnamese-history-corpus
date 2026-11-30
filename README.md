# Ngữ liệu song song Hán–Việt trên tài liệu lịch sử Việt Nam

Sản phẩm đồ án giữa kỳ **CV01 — Xử lý ngôn ngữ tự nhiên (CS418)**, phiên bản ngày **30/11/2026**, gồm chín bộ HVB24–HVB32 và **14.678 cặp Hán–Việt** ở cấp câu hoặc nhóm câu.

## Đọc dữ liệu

- [Báo cáo toàn nhóm — PDF, 4 trang A4](Report.pdf).
- [Nguồn LaTeX của báo cáo](report/Report.tex), dùng KOMA-Script, Latin Modern Roman và phông hỗ trợ chữ Hán Noto Serif CJK TC.
- [Thống kê](Data/Thong_ke.tsv) và [thông tin nguồn](Data/Nguon_du_lieu.tsv).
- Mở sheet `DONG_HANG` trong các XLSX để xem hai cột **Hán / Việt**. TSV dùng UTF-8, không có dòng tiêu đề, mỗi cặp trên một dòng và hai vế phân cách bằng một tab.

| Bộ | Tác phẩm | Cặp |
|---|---|---:|
| [HVB24](Data/CV01_HVB_24) | Ngự chế Việt sử tổng vịnh | 3.200 |
| [HVB25](Data/CV01_HVB_25) | Đăng khoa lục sưu giảng | 1.453 |
| [HVB26](Data/CV01_HVB_26) | Đại Nam điển lệ toát yếu | 2.976 |
| [HVB27](Data/CV01_HVB_27) | Quốc triều hình luật | 1.629 |
| [HVB28](Data/CV01_HVB_28) | Công dư tiệp ký | 439 |
| [HVB29](Data/CV01_HVB_29) | Trung Kì dân biến thỉ mạt kí | 205 |
| [HVB30](Data/CV01_HVB_30) | Quốc triều đăng khoa lục, quyển 4 | 167 |
| [HVB31](Data/CV01_HVB_31) | Lịch triều hiến chương loại chí, Nhân vật chí | 2.391 |
| [HVB32](Data/CV01_HVB_32) | Lịch triều hiến chương loại chí, Văn tịch chí | 2.218 |
| **Tổng** | | **14.678** |

## Cấu trúc

```text
Data/
├── CV01_HVB_24/ … CV01_HVB_32/
│   ├── 01_nguon/{han,viet}/
│   ├── 02_ocr_tho/{han,viet}/
│   ├── 03_text_sach/{han.txt,viet.txt}
│   ├── 04_dong_hang/HVB_xx_parallel.{tsv,xlsx}
│   ├── README.md
│   ├── notes.xlsx
│   └── tu_kiem_tra_10pct.tsv
├── Nguon_du_lieu.tsv
└── Thong_ke.tsv
Report.pdf
report/Report.tex
SHA256SUMS.tsv
```

Các bảng tham chiếu, metadata OCR và nhật ký hiệu chỉnh đi kèm giúp truy nguyên dữ liệu. `ERROR_FIX_AUDIT` ở HVB28–30 là nhật ký của phiên bản trước; tra số dòng hiện hành bằng `TRA_CUU` và bảng đổi dòng. Công cụ và phương pháp có khác biệt giữa các bộ; xem README từng bộ và báo cáo.

## Phạm vi kiểm tra và vấn đề còn ghi nhận

Bản này giữ nguyên nội dung của bản nộp đã đóng gói ngày 30/11/2026. Cả chín TSV khớp giá trị sheet `DONG_HANG` tương ứng; các sheet đó không có ô công thức. Ô B77 của HVB24 được lưu dưới dạng **chuỗi văn bản** dù nội dung bắt đầu bằng dấu `=`; nội dung này khớp TSV.

HVB28–30 đã được rà mẫu 84 cặp trước sửa. Sau 12 nhóm thao tác dóng hàng, 13 dòng mẫu đã được xử lý; còn **11 dòng mẫu có cờ lệch và 21 dòng chưa chốt** trong notes. Mẫu lịch sử được giữ để truy vết; nhiều dòng mẫu có thể trỏ cùng một cặp sau gộp. Kết quả không chứng nhận độ chính xác toàn bộ ngữ liệu. Mức độ đối chiếu ảnh và tự kiểm tra giữa các bộ chưa đồng đều; báo cáo trình bày riêng từng bộ.

Những điểm vừa được phản hồi và **chưa áp dụng sửa** trong phiên bản này:

- HVB28: còn nhãn kỹ thuật `H8:/H9:/H14:` ở dòng TSV 358 và 376; cần rà lại phạm vi ghép ở vùng này.
- HVB30: dòng TSV 167 cần truy ngược nguồn để xác định ranh giới hai hồ sơ nhân vật.
- HVB32: hai nhóm trùng nguyên cặp ở dòng 737/1037 và 996/1836; cần đối chiếu nguồn trước khi quyết định bỏ bản lặp.

Không tự dịch lại để lấp phần thiếu. Dị biệt và điểm chưa chắc được giữ trong notes, mẫu kiểm và hồ sơ nguồn.

## Tải và đối chiếu phiên bản

Kho này chứa dữ liệu giải nén, PDF báo cáo và nguồn LaTeX. ZIP nộp riêng không được lưu lặp trong Git. Sau khi clone hoặc tải repository, có thể tạo ZIP theo định dạng nộp từ thư mục gốc:

```bash
zip -r CV01_24125034_24125002_24125065_24125074.zip Data Report.pdf
```

`SHA256SUMS.tsv` ghi mã kiểm của 2.965 tệp thuộc `Data/` và `Report.pdf`, tương ứng bản nộp hiện hành. Các chữ số dòng nói trên là dòng vật lý TSV, tính từ 1.
