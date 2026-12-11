#!/usr/bin/env python3
"""Đóng gói kết quả đã validate; không xóa/ghi đè Data hoặc Submission."""
from pathlib import Path
import hashlib,json,re,shutil,zipfile
B=Path(__file__).resolve().parents[1];out=B/'out/CV01_HVB_24';check=B/'check'
validation=(check/'validate_package.log').read_text()
assert 'LỖI: không có' in validation, 'Chưa có validate thành công'
assert (out/'thong_ke.json').is_file()
# Tự kiểm và log đi cùng gói, để người nhận zip vẫn truy vết được nhận xét.
evidence=out/'kiem_tra';evidence.mkdir(exist_ok=True)
for p in sorted(check.iterdir()):
    if p.is_file() and p.name != 'dong_goi_va_quet_token.json':shutil.copy2(p,evidence/p.name)
(evidence/'README.md').write_text('''# Hồ sơ kiểm tra HVB24

`mau_10pct_goc.tsv` là mẫu bất biến trước sửa (323/3222, seed 20261211).
`cham_10pct.json` ghi nhãn chấm tay trước sửa. Các log JSON còn lại mô tả cắt/gộp/khôi phục OCR.
`merge_map.json` ánh xạ id cũ sang id sau gộp. `soat_tay_nghi_van_validate.tsv` ghi quyết định cho từng cặp nghi vấn.
`rebuild_cuoi.log`, `export24.log`, `validate_package.log` là log kết quả cuối.
`nguon_sha256.json` ghi hash từng trang text đầu vào. Toàn bộ đặc tả và script ở repo `redo/HVB24/spec`, `redo/HVB24/scripts`.
Đợt bổ sung đã xem đủ 80 cặp ưu tiên trên PDF Hán/Việt trong Data/CV01_HVB_24/01_nguon.
`soat_anh_80.json` ghi trang PDF thực tế, chữ OCR sửa và quyết định; `can_xem_anh_uu_tien.tsv` giữ đúng phạm vi 80 id.
`anh_61_80_rebuild.log`, `anh_61_80_export.log`, `anh_61_80_validate.log` là mốc cuối lượt kiểm ảnh.
01_nguon trong gói chỉ có ghi chú; không đóng kèm PDF/ảnh theo yêu cầu. Cờ ngoài danh sách 80 không soát.
''',encoding='utf-8')
manifest=[]
for p in sorted(out.rglob('*')):
    if p.is_file() and p.name!='SHA256SUMS.json':
        manifest.append({'path':str(p.relative_to(out)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(out/'SHA256SUMS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Không xóa cây cũ; copy đè cùng tên để cập nhật các tệp của gói hiện tại.
dist=B/'dist';dist.mkdir(exist_ok=True);target=dist/'CV01_HVB_24';shutil.copytree(out,target,dirs_exist_ok=True)
zpath=dist/'CV01_HVB_24.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(target.rglob('*')):
        if p.is_file():z.write(p,p.relative_to(dist))
with zipfile.ZipFile(zpath) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len([p for p in target.rglob('*') if p.is_file()])
# Chỉ đếm/phát hiện; không in giá trị nhạy cảm ra log. Quét cả nội dung XLSX và ZIP.
pat=re.compile(rb'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-)?[A-Za-z0-9_-]{24,}|xox[baprs]-[A-Za-z0-9-]{15,})')
hits=[];scanned=0
for p in sorted(B.rglob('*')):
    if not p.is_file() or '__pycache__' in p.parts:continue
    if p.suffix in ['.xlsx','.zip']:
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                data=z.read(name);scanned+=1
                if pat.search(data):hits.append(str(p.relative_to(B))+'::'+name)
    else:
        scanned+=1
        if pat.search(p.read_bytes()):hits.append(str(p.relative_to(B)))
assert not hits,'Có chuỗi giống token; dừng đóng gói: '+', '.join(hits)
# Báo cáo scan để ngoài package, tránh vòng lặp hash/copy.
report={'so_noi_dung_da_quet':scanned,'chuoi_giong_token':0,'zip_bytes':zpath.stat().st_size,
        'zip_sha256':hashlib.sha256(zpath.read_bytes()).hexdigest(),'so_file_goi':len(manifest)+1,
        'ghi_chu':'Không ghi token hay thông tin xác thực vào tệp; quét mẫu prefix phổ biến, không phải bảo đảm phát hiện mọi bí mật.'}
(check/'dong_goi_va_quet_token.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
