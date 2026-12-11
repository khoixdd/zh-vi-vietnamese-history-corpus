# Hồ sơ kiểm tra HVB24

`mau_10pct_goc.tsv` là mẫu bất biến trước sửa (323/3222, seed 20261211).
`cham_10pct.json` ghi nhãn chấm tay trước sửa. Các log JSON còn lại mô tả cắt/gộp/khôi phục OCR.
`merge_map.json` ánh xạ id cũ sang id sau gộp. `soat_tay_nghi_van_validate.tsv` ghi quyết định cho từng cặp nghi vấn.
`rebuild_cuoi.log`, `export24.log`, `validate_package.log` là log kết quả cuối.
`nguon_sha256.json` ghi hash từng trang text đầu vào. Toàn bộ đặc tả và script ở repo `redo/HVB24/spec`, `redo/HVB24/scripts`.
Đợt bổ sung đã xem đủ 80 cặp ưu tiên trên PDF Hán/Việt trong Data/CV01_HVB_24/01_nguon.
`soat_anh_80.json` ghi trang PDF thực tế, chữ OCR sửa và quyết định; `can_xem_anh_uu_tien.tsv` giữ đúng phạm vi 80 id.
`anh_61_80_rebuild.log`, `anh_61_80_export.log`, `anh_61_80_validate.log` là mốc cuối lượt kiểm ảnh.
01_nguon trong gói chỉ có ghi chú; không đóng kèm PDF/ảnh theo yêu cầu. Cờ ngoài danh sách 80 không soát.
