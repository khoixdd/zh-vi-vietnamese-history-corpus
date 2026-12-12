#!/usr/bin/env python3
"""Kiểm chứng idempotence, bảo toàn chữ, mẫu cũ và Data của lượt soát toàn bộ."""
import sys,json,hashlib,subprocess,csv,re
from pathlib import Path
import openpyxl
B=Path(__file__).resolve().parents[1]
ROOT=B.parents[3]
def read(p):
    with Path(p).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

py=sys.executable
paths=list((B/'pilot').glob('*.tsv'))+list((B/'lo').glob('*.tsv'))+[B/'check/sua_soat_toan_bo_log.tsv',B/'check/ket_qua_sua_soat_toan_bo.json']
def hashes():return {str(p.relative_to(B)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
before=hashes()
subprocess.run([py,str(B/'scripts/b_sua_soat_toan_bo.py')],check=True,stdout=subprocess.DEVNULL)
after=hashes();assert before==after,'Không idempotent'
# Tính bất biến của hai vế ngoài thao tác: mô phỏng từng edit theo log đầy đủ.
log=read(B/'check/sua_soat_toan_bo_log.tsv');snap={}
for folder in ('pilot','lo'):
 for p in (B/(folder+'_truoc_soat_toan_bo')).glob('*.tsv'):
  if p.name=='lo01_bo_khong_dong.tsv' or p.stem.endswith('_bo'):continue
  for r in read(p):snap[r['id']]=dict(r)
for op in log:
 r=snap[op['id']];k=op['loai']
 if k in ('H','V','HREP','VREP'):
  side='han' if k.startswith('H') else 'viet';assert r[side]==op['truoc'];assert r[side].count(op['chuoi'])==1
  r[side]=re.sub(r'\s+',' ',r[side].replace(op['chuoi'],op['thay'],1)).strip();assert r[side]==op['sau']
 elif k=='MOVE':
  d=json.loads(op['thay']);side=d['phia'];assert r[side].count(op['chuoi'])==1
  r[side]=r[side].replace(op['chuoi'],'').strip();t=snap[d['id']];sep=' ' if side=='viet' else '';t[side]=op['chuoi']+sep+t[side] if d['vi_tri']=='dau' else t[side]+sep+op['chuoi']
 elif k=='DROP':snap.pop(op['id'])
for folder in ('pilot','lo'):
 for p in (B/folder).glob('*.tsv'):
  if p.name=='lo01_bo_khong_dong.tsv' or p.stem.endswith('_bo'):continue
  for r in read(p):assert all(r[s]==snap[r['id']][s] for s in ('han','viet')),(r['id'],'đổi ngoài OPS')
# Mẫu không bị đổi 6 cột lịch sử so với commit đầu nhánh.
p=B/'out/CV01_HVB_25/tu_kiem_tra_10pct.tsv';old=subprocess.check_output(['git','show','d55f8ce:'+str(p.relative_to(ROOT))],cwd=ROOT).decode();orig=list(csv.DictReader(old.splitlines(),delimiter='\t'));now=read(p)
assert len(orig)==len(now)==141
assert [list(r.values())[:-2] for r in orig]==[list(r.values())[:-2] for r in now]
# Hai text sạch bằng từng cột TSV và từng ô workbook.
pkg=B/'out/CV01_HVB_25';pairs=[line.split('\t') for line in (pkg/'04_dong_hang/HVB_25_parallel.tsv').read_text().splitlines()]
assert len(pairs)==1406
for side,col in [('han',0),('viet',1)]:assert (pkg/f'03_text_sach/{side}.txt').read_text()==''.join(r[col]+'\n' for r in pairs)
wb=openpyxl.load_workbook(pkg/'04_dong_hang/HVB_25_parallel.xlsx',read_only=True);assert [list(r) for r in wb['DONG_HANG'].iter_rows(min_row=2,values_only=True)]==pairs;wb.close()
# Bản sao lưu vẫn bằng đúng các tệp ở commit d55f8ce.
for folder in ('pilot','lo'):
 for f in (B/(folder+'_truoc_soat_toan_bo')).glob('*.tsv'):
  path=B/folder/f.name;raw=subprocess.check_output(['git','show','d55f8ce:'+str(path.relative_to(ROOT))],cwd=ROOT)
  assert f.read_bytes()==raw,f
assert not subprocess.check_output(['git','diff','d55f8ce','--','Data'],cwd=ROOT)
res=dict(idempotent=True,so_tep_hash_khop=len(before),khong_thay_chu_ngoai_OPS=True,mau_141_giu_nguyen_6_cot_cu=True,backup_khop_commit_main=True,tsv_text_xlsx_khop=True,Data_khong_thay_doi=True)
(B/'check/kiem_chung_soat_toan_bo.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');print(json.dumps(res,ensure_ascii=False,indent=2))
