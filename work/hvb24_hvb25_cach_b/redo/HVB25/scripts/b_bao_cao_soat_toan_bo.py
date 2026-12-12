#!/usr/bin/env python3
"""Rà cùng kiểu, thống kê và cập nhật README/mẫu cũ sau soát toàn bộ; không rút mẫu."""
import sys,collections,json,re,hashlib,csv
from pathlib import Path
import openpyxl
B=Path(__file__).resolve().parents[1]
ROOT=B.parents[3]
def read(p):
    with Path(p).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

files=sorted((B/'pilot').glob('lo0[12]_tieusu*.tsv'))+sorted(p for p in (B/'lo').glob('lo[0-9][0-9]_*.tsv') if not p.stem.endswith('_bo') and not p.name.startswith('lo31'))
rows=[r for p in files for r in read(p)]
for p in [B/'lo/lo31_phu_dichdinh.tsv',B/'lo/lo31_cauDoi_tumuc.tsv']:
    ex=read(p);pre=ex[0]['id'][:6];k=max(i for i,r in enumerate(rows) if r['id'].startswith(pre));rows[k+1:k+1]=ex
for r in rows:
    for k in ('han','viet'):r[k]=re.sub(r'\s+',' ',r[k]).strip()

review=read(B/'check/soat_toan_bo.tsv'); idx={r['id']:r for r in rows};pre={r['id']:r for r in review}
log=read(B/'check/sua_soat_toan_bo_log.tsv');stats=json.loads((B/'out/thong_ke.json').read_text());opstats=json.loads((B/'check/ket_qua_sua_soat_toan_bo.json').read_text())
changed={r['id'] for r in log}
for r in log:
 if r['loai']=='MOVE':changed.add(json.loads(r['thay'])['id'])
assert len(changed)==opstats['so_cap_co_thao_tac']
sample=B/'out/CV01_HVB_25/tu_kiem_tra_10pct.tsv'
a=read(sample);fields=list(a[0]);frozen=[list(x.values())[:-2] for x in a]
assert len(a)==141
order={r['id']:i for i,r in enumerate(rows,1)}
for r in a:
 pid=r['ma_cap'];r['so_dong_hien_tai']=order.get(pid,'');r['trang_thai_hien_tai']='Đã bỏ' if pid not in order else 'Đã sửa sau soát toàn bộ' if pid in changed else 'Không đổi'
with sample.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
assert [list(x.values())[:-2] for x in read(sample)]==frozen
# Rà toàn bộ đầu ra: mẫu lời bàn/thêm nguyên nhân, chuỗi thao tác, chữ chưa rõ.
patterns=[('loi_ban_ket',r'(?i)xem (?:vậy|thế)|cho nên|vậy thì|thực là|há chẳng|để .*về sau'),('su_kien_giai_thich',r'(?i)nguyên do|lấy làm lạ|vì thế|sau này|sau đó|đời truyền'),('co_cau_nhan_qua',r'(?i)phúc đức|báo (?:ơn|đáp)|bởi|nhờ|cầu xin')]
ops_by=collections.defaultdict(list)
for r in log:ops_by[r['id']].append(r)
ra=[]
for i,r in enumerate(rows,1):
 hit=[name for name,p in patterns if re.search(p,r['viet'])]
 if '[MASK]' in r['han']:hit.append('MASK')
 if r['id'] in changed:hit.append('kiem_thao_tac_va_co')
 conclusions=[]
 for op in ops_by[r['id']]:
  kind=op['loai'];side='han' if kind.startswith('H') else 'viet'
  if kind in ('V','H','VREP','HREP'):
   assert op['chuoi'] not in r[side],(i,op['chuoi'])
   conclusions.append(kind+': không còn chuỗi tìm nguyên vẹn sau sửa')
  elif kind=='MOVE':
   dest=json.loads(op['thay']); assert idx[dest['id']][dest['phia']].startswith(op['chuoi'])
   assert op['chuoi'] not in r[dest['phia']]
   conclusions.append('MOVE: đúng cặp kề và đúng đầu vế đích')
  elif kind=='N':conclusions.append('N: chỉ ghi chú/cờ, không thay chữ')
 if hit:
  uncertain=pre[r['id']]['mo_ta'].startswith('CHƯA CHẮC:')
  ra.append(dict(so_dong=i,id=r['id'],kieu_ra='; '.join(hit),ket_qua='Giữ Có; chuyển người kiểm' if uncertain else '; '.join(conclusions) or 'Không phát hiện thêm từ đối chiếu biên bản ảnh của cặp',can_cu=f"Soát dòng {pre[r['id']]['so_dong']}; H{r['han_img']}; V{r['viet_pdf']}; "+pre[r['id']]['mo_ta']))
with (B/'check/soat_toan_bo_cung_kieu.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,['so_dong','id','kieu_ra','ket_qua','can_cu'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(ra)
# Từng nghi vấn validate được xem lại ảnh. 218 giữ cờ chữ nhỏ; 576 là 十條 trong văn tế.
sus=[dict(so_dong=218,id=rows[217]['id'],nghi_van='Tỉ lệ 0.44',quyet_dinh='Giữ: chú thích tên ngắn thuộc ngoại lệ; chữ nhỏ chưa chắc, giữ Có.',anh='H15 trang đôi; V46'),dict(so_dong=576,id=rows[575]['id'],nghi_van='Mẫu nhãn 條',quyet_dinh='Giữ 十條: mười điều trong văn tế, không phải nhãn trang/rác; khác nghĩa đã ghi note.',anh='H39–40 trang đôi; V86')]
with (B/'check/nghi_van_validate_soat_toan_bo.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,list(sus[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(sus)
counts=collections.Counter(r['nhan'] for r in review);types=collections.Counter(t for r in review for t in r['loi_chu'].split(';') if t!='KHONG');uncertain=[r for r in review if r['mo_ta'].startswith('CHƯA CHẮC:')]
ops=collections.Counter(x['loai'] for x in log);nb=openpyxl.load_workbook(B/'out/CV01_HVB_25/notes.xlsx',read_only=True);sheets={s.title:s.max_row-1 for s in nb};nb.close()
assert sheets==dict(notes=stats['dong_notes'],CAN_RA_SOAT=stats['doan_khong_dong'],CAN_KIEM_ANH=stats['cap_can_kiem_anh'])
assert stats['cap_can_kiem_anh']==len(uncertain)==34
baseline={}
for folder in ('pilot','lo'):
 for f in (B/(folder+'_truoc_soat_toan_bo')).glob('*.tsv'):
  if f.stem.endswith('_bo') or f.name=='lo01_bo_khong_dong.tsv':continue
  baseline.update((r['id'],r) for r in read(f))
text_changed=sum(any(idx[k][s]!=re.sub(r'\s+',' ',v[s]).strip() for s in ('han','viet')) for k,v in baseline.items())
summary=dict(da_soat=len(review),tong=1406,nhan_truoc_sua=dict(counts),ti_le_loi_dong_truoc_sua_pct=round(100*(1406-counts['DAT'])/1406,4),loi_chu=dict(types),thao_tac=dict(ops),so_cap_thay_chu_hai_ve=text_changed,so_cap_co_thao_tac=len(changed),chua_chac=len(uncertain),chua_chac_co_nhan_loi=sum(r['nhan']!='DAT' for r in uncertain),so_cap_sau_sua=stats['so_cap'],sheet_notes=sheets,so_cap_quet_cung_kieu=1406,so_cap_trung_mau_cung_kieu=len(ra),trang_thai_mau_141=dict(collections.Counter(r['trang_thai_hien_tai'] for r in a)),validate='LỖI: không có; CẢNH BÁO: không có; 2 nghi vấn đã xem ảnh lại',hash_data_tsv=hashlib.sha256((ROOT/'Data/CV01_HVB_25/04_dong_hang/HVB_25_parallel.tsv').read_bytes()).hexdigest(),hash_out_tsv=hashlib.sha256((B/'out/CV01_HVB_25/04_dong_hang/HVB_25_parallel.tsv').read_bytes()).hexdigest())
(B/'check/thong_ke_soat_toan_bo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Cập nhật README bằng đúng số thống kê của script/sheet, giữ phần mẫu cũ làm lịch sử.
p=B/'out/CV01_HVB_25/README.md';t=p.read_text();fmt=lambda v:f'{v:,}'.replace(',','.')
start=t.index('| Mục | Số liệu |');end=t.index('\n\nTệp `04_dong_hang',start)
table='| Mục | Số liệu |\n|---|---:|\n'
for title,v in [('Số cặp Hán–Việt',stats['so_cap']),('Số dòng Hán (`03_text_sach/han.txt`)',stats['so_dong_han']),('Số dòng Việt (`03_text_sach/viet.txt`)',stats['so_dong_viet']),('Kiểu dóng 1-1 / 1-n / n-1 / n-n',' / '.join(fmt(stats['kieu_dong'].get(k,0)) for k in ['1-1','1-n','n-1','n-n'])),('Số mục (tiểu sử, truyện, bài phú)',stats['so_tieu_su_section']),('Chữ Hán trong các cặp',stats['chu_han_trong_cap']),('Âm tiết Việt trong các cặp',stats['am_tiet_viet']),('Cặp còn `[MASK]` (số token `[MASK]`)',f"{stats['cap_co_MASK']} ({sum(r['han'].count('[MASK]') for r in rows)})"),('Cặp gắn cờ cần xem ảnh (`can_kiem_anh`)',stats['cap_can_kiem_anh']),('Dòng trong sheet `notes`',sheets['notes']),('Đoạn không dóng, có ghi lý do (sheet `CAN_RA_SOAT`)',sheets['CAN_RA_SOAT'])]:
 table+=f'| {title} | {fmt(v) if isinstance(v,int) else v} |\n'
t=t[:start]+table.rstrip()+t[end:]
# Các mô tả sheet lặp số ở mục 4/7.
t=re.sub(r'`notes`: \d+ dòng',f"`notes`: {sheets['notes']} dòng",t)
t=re.sub(r'`CAN_RA_SOAT`: \d+ đoạn',f"`CAN_RA_SOAT`: {sheets['CAN_RA_SOAT']} đoạn",t)
t=re.sub(r'`CAN_KIEM_ANH`: \d+ cặp',f"`CAN_KIEM_ANH`: {sheets['CAN_KIEM_ANH']} cặp",t)
t=re.sub(r'notes \(\d+\), CAN_RA_SOAT \(\d+\), CAN_KIEM_ANH \(\d+\)',f"notes ({sheets['notes']}), CAN_RA_SOAT ({sheets['CAN_RA_SOAT']}), CAN_KIEM_ANH ({sheets['CAN_KIEM_ANH']})",t)
role='- **Codex, lượt soát toàn bộ 12/12/2026:** đối chiếu 1.406 cặp với ảnh hai phía và ranh giới; ghi từng quyết định, sửa bằng `b_sua_soat_toan_bo.py` luôn đọc từ bản sao trước soát; xuất lại và validate. Chỉ sửa lỗi chép theo ảnh, không sửa nghĩa bản dịch.\n'
if role not in t:t=t.replace('- Đầu ra của AI',role+'- Đầu ra của AI')
t=t.replace('**Tỷ lệ nên dùng là 15,0%.**','**15,0% là tỷ lệ mẫu 60 trước lượt soát toàn bộ ở dưới.**')
t=t.replace('có bị sửa sau kiểm độc lập không (5/141 cặp đã sửa).','có bị sửa trong lượt soát toàn bộ này không (kể cả chỉ ghi chú/cờ; thống kê dưới đây).')
section='''**Soát toàn bộ (Codex, 12/12/2026)**

Đã xem ảnh Hán và PDF Việt cho đủ 1.406/1.406 cặp, theo thứ tự TSV, lưu biên bản `check/soat_toan_bo.tsv` trong bản làm việc. Chuẩn chặt tính cả vế thêm/lược trong cùng câu; miễn trừ lời giải thích ngắn trong ngoặc và khác vài chữ về tên, số, chức danh, tuổi, năm khoa.

| Trước sửa trên toàn bộ 1.406 cặp | Số |
|---|---:|
'''
for key in ['DAT','OMISSION','ADDITION','MISSING']:section+=f'| {key} | {counts[key]} |\n'
section+=f"| Tỷ lệ lỗi dóng trước sửa | {summary['ti_le_loi_dong_truoc_sua_pct']:.2f}% |\n| CHEP_VIET / CHU_HAN / MASK | {types['CHEP_VIET']} / {types['CHU_HAN']} / {types['MASK']} |\n\n"
section+='| Thao tác đã áp dụng | Số |\n|---|---:|\n'
for key in ['V','H','VREP','HREP','MOVE','DROP','N']:section+=f'| {key} | {ops[key]} |\n'
section+=f"\nCó {len(changed)} cặp thay chữ, ranh giới, ghi chú hoặc cờ; riêng {text_changed} cặp có thay chữ trong hai vế. {ops['V']+ops['H']} đoạn cắt được ghi nguyên văn và lý do trong `lo/lo35_soat_toan_bo_bo.tsv`; không bỏ cả cặp. N chỉ ghi chú/cờ, không sửa chữ. Dữ liệu sau sửa vẫn {stats['so_cap']} cặp, {sheets['CAN_KIEM_ANH']} cờ Có, {stats['cap_co_MASK']} cặp còn [MASK]. Cờ cũ đã đọc rõ được bỏ; chỗ chưa chắc giữ Có.\n\n"
section+=f"Còn {len(uncertain)} cặp **CHƯA CHẮC**; {summary['chua_chac_co_nhan_loi']} cặp trong số đó được chấm nhãn lỗi theo phán đoán tốt nhất và nằm trong tỷ lệ trước sửa. Không cắt hay thay chữ ở các cặp này; chỉ ghi chú để người kiểm xem tiếp:\n\n"
section+='| Dòng | Mã cặp | Ảnh Hán / PDF Việt | Nhãn trước sửa |\n|---|---|---|---|\n'
for r in uncertain:section+=f"| {r['so_dong']} | {r['id']} | {r['han_img']} / {r['viet_pdf']} | {r['nhan']} |\n"
section+=f"\nĐã rà đủ 1.406 cặp sau sửa theo kiểu lời bàn, nguyên nhân thêm, chuỗi thao tác, [MASK] và cờ; {len(ra)} cặp trúng mẫu được ghi trong `check/soat_toan_bo_cung_kieu.tsv`. Đây là rà từ khóa kết hợp biên bản ảnh đã xem, không phải mẫu kiểm mới. Hai nghi vấn validate đã xem lại: dòng 218 là chú thích tên ngắn (còn cờ chữ nhỏ); dòng 576 có 十條 trong văn tế, không phải nhãn/mốc trang. Validate: **LỖI: không có; CẢNH BÁO: không có**.\n\n"
section+='Mẫu 141 cặp giữ nguyên mã, thứ tự, hai vế lúc rút, nhãn và ghi chú cũ; chỉ hai cột cuối được cập nhật: '+', '.join(f'{k}: {v}' for k,v in summary['trang_thai_mau_141'].items())+'. Trạng thái Đã sửa gồm cả sửa ghi chú/cờ.\n\n'
section+='**Đây là lượt soát của Codex và số lỗi trước sửa trên toàn bộ; chưa phải mẫu đo sau sửa.** Không suy ra tỷ lệ lỗi còn lại bằng 0 từ validate. Chưa có chuyên gia Hán Nôm kiểm lại 34 chỗ chưa chắc hay đo chất lượng sau sửa.\n\n'
section+='Gói làm việc dùng liên kết `01_nguon` tới nguồn chỉ đọc trong `Data/CV01_HVB_25`; `b_export.py` tự tạo khi nguồn có sẵn. Liên kết, ảnh/PDF và ảnh render không được commit. Khi mang gói ra ngoài checkout phải kèm bộ nguồn đã có, không đổi nguồn.\n\n'
if '**Soát toàn bộ (Codex, 12/12/2026)**' in t:
 a=t.index('**Soát toàn bộ (Codex, 12/12/2026)**');z=t.index('**Giới hạn**',a);t=t[:a]+section+t[z:]
else:t=t.replace('**Giới hạn**',section+'**Giới hạn**')
p.write_text(t,encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
