# Hồ sơ kiểm tra HVB24

`mau_10pct_goc.tsv` là mẫu bất biến trước sửa (323/3222, seed 20261211).
`cham_10pct.json` ghi nhãn chấm tay trước sửa. Các log JSON còn lại mô tả cắt/gộp/khôi phục OCR.
`merge_map.json` ánh xạ id cũ sang id sau gộp. `soat_tay_nghi_van_validate.tsv` ghi quyết định cho từng cặp nghi vấn.
`rebuild_cuoi.log`, `export24.log`, `validate_package.log` là log kết quả cuối.
`nguon_sha256.json` ghi hash từng trang text đầu vào. Toàn bộ đặc tả và script ở repo `redo/HVB24/spec`, `redo/HVB24/scripts`.
Không có bước xem ảnh; 01_nguon hiện chỉ chứa ghi chú thiếu tệp nguồn, cần chủ dự án bổ sung.
