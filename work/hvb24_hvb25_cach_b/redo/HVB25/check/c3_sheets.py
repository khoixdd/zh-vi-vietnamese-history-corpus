"""Bước 3: tờ ảnh thu nhỏ để kiểm số tờ Hán (giữa trang đôi) và số trang in Việt (chân trang)."""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parents[3]
I = R/'inputs/CV01_HVB_25/01_nguon'
O = Path(__file__).parent/'sheets'
def sheet(tiles, out, cols):
    w = max(t.width for t in tiles); h = max(t.height for t in tiles)
    rows = (len(tiles)+cols-1)//cols
    S = Image.new('RGB', (cols*w, rows*h), 'white')
    for k,t in enumerate(tiles): S.paste(t, ((k%cols)*w, (k//cols)*h))
    S.save(out, quality=85)
def lab(im, txt):
    d = ImageDraw.Draw(im); d.rectangle([0,0,70,22], fill='yellow'); d.text((3,3), txt, fill='black'); return im
# Hán: dải giữa trang đôi (số tờ viết ở nếp gấp)
han = sorted((I/'han/images').glob('*.jpg'))
tiles=[]
for p in han:
    im = Image.open(p); w,h = im.size
    c = im.crop((int(.44*w), int(.30*h), int(.56*w), int(.80*h))).convert('RGB').resize((110, 420))
    tiles.append(lab(c, p.stem[-3:]))
for k in range(0, len(tiles), 30):
    sheet(tiles[k:k+30], O/f'han_{k+1:03d}.jpg', 15)
# Việt: chân trang (số trang in)
tmp = Path(tempfile.mkdtemp())
subprocess.run(['pdftoppm','-r','40','-jpeg', str(I/'viet/DKLSG_viet.pdf'), str(tmp/'v')], check=True)
vt=[]
for p in sorted(tmp.glob('v-*.jpg'), key=lambda x:int(x.stem.split('-')[1])):
    im = Image.open(p); w,h = im.size
    c = im.crop((int(.25*w), int(.86*h), int(.75*w), int(.99*h))).convert('RGB').resize((260, 60))
    vt.append(lab(c, p.stem.split('-')[1]))
for k in range(0, len(vt), 60):
    sheet(vt[k:k+60], O/f'viet_{k+1:03d}.jpg', 6)
print(len(han), len(vt))
