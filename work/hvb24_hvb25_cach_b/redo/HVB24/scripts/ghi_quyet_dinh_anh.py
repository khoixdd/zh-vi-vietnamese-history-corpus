#!/usr/bin/env python3
"""Ghi các quyết định đã đọc ảnh vào đúng 80 id ưu tiên; không tự nhận dạng/chấm ảnh.
Nguồn quyết định: check/soat_anh_80.json. Lưu đặc tả trước soát để áp dụng lại không cộng lặp.
"""
import csv,json,re
from pathlib import Path
B=Path(__file__).resolve().parents[1]
P=B/'check/can_xem_anh_uu_tien.tsv'
with P.open(encoding='utf-8',newline='') as f: reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;priority=list(reader)
assert len(priority)==80 and len({r['id'] for r in priority})==80
allowed={r['id']:r for r in priority};dec=json.loads((B/'check/soat_anh_80.json').read_text());assert dec.keys()<=allowed.keys()
def parse(ln):
 r=[x.strip().rstrip('|').strip() for x in ln.split(' | ')];return (r+['']*7)[:7]
paths=list(sorted((B/'spec').glob('t*.spec')));snapshot=B/'check/anh_80_spec_goc.json'
if not snapshot.exists():
 old={}
 for p in paths:
  for ln in p.read_text().splitlines():
   if ln.strip() and not ln.startswith('#'):
    r=parse(ln)
    if r[0] in allowed:assert r[0] not in old;old[r[0]]={'spec':p.name,'row':r}
 assert old.keys()==allowed.keys();snapshot.write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
old=json.loads(snapshot.read_text())
def add_rep(spec,reps):
 if not reps:return spec
 tail=';'.join(a+'=>'+z for a,z in reps)
 for a,z in reps:assert a and '=>' not in a+z and ';' not in a+z and ' | ' not in a+z
 return spec+(';' if ' ~ ' in spec else ' ~ ')+tail
for p in paths:
 out=[]
 for ln in p.read_text().splitlines():
  id=parse(ln)[0]
  if id not in dec:out.append(ln);continue
  d=dec[id];r=old[id]['row'].copy();assert old[id]['spec']==p.name
  for raw in d.get('go_bo_han',[]):
   assert (' - 「'+raw+'」') in r[3]
   r[3]=r[3].replace(' - 「'+raw+'」','',1)
  if d.get('go_bo_viet'):
   for anchor in d['go_bo_viet']:
    pat=r' - 「[^」]*」';matches=[m for m in re.finditer(pat,r[4]) if anchor in m.group()];assert len(matches)==1,(id,anchor)
    r[4]=r[4][:matches[0].start()]+r[4][matches[0].end():]
  for raw in d.get('han_cat',[]):
   a,*tail=r[3].split(' ~ ',1);r[3]=a+' - 「'+raw+'」'+(' ~ '+tail[0] if tail else '')
  for raw in d.get('viet_cat',[]):
   a,*tail=r[4].split(' ~ ',1);r[4]=a+' - 「'+raw+'」'+(' ~ '+tail[0] if tail else '')
  r[3]=add_rep(r[3],d.get('han_sua',[]));r[4]=add_rep(r[4],d.get('viet_sua',[]))
  note=d['note'];tap=allowed[id]['tap_viet'];vp=','.join(map(str,d['viet_pdf']));hp=','.join(map(str,d['han_pdf']))
  for a,z in d.get('viet_sua',[]):note+=f' OCR Việt {a}→{z} (ảnh PDF {tap} tr.{vp}).'
  for a,z in d.get('han_sua',[]):note+=f' OCR Hán {a}→{z} (ảnh PDF Hán {tap} tr.{hp}).'
  note+=f' Đã xem ảnh PDF Việt {tap} tr.{vp}'+(f'; Hán cùng tập tr.{hp}.' if hp else '.')
  r[6]=d.get('can_kiem_anh','')
  if r[6]:note+=' đã xem ảnh, chưa chắc.'
  r[5]=note;out.append(' | '.join(r).rstrip())
 p.write_text('\n'.join(out)+'\n',encoding='utf-8')
for r in priority:
 if r['id'] in dec:
  d=dec[r['id']];r['quyet_dinh']=d['note']+(' đã xem ảnh, chưa chắc' if d.get('can_kiem_anh') else ' Đã xử lý cờ ưu tiên.')
with P.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(priority)
print('Đã ghi đúng',len(dec),'quyết định trong phạm vi 80 id; còn',80-len(dec),'cặp chưa soát.')
