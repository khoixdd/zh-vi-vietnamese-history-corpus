#!/bin/bash
# Dùng: render.sh HAN_FROM HAN_TO VIET_FROM VIET_TO
# Ảnh Hán: mỗi ảnh một tệp (cả trang đôi). Ảnh Việt: ghép từng cặp trang (trang nhỏ bên trái).
set -e
R="$(cd "$(dirname "$0")/../../.." && pwd)"
P="$R/../../.venv/bin/python"; C="$R/audit/scripts/crop.py"
I="$R/inputs/CV01_HVB_25/01_nguon"; O="$R/redo/HVB25/img"
for ((h=$1; h<=$2; h++)); do n=$(printf %03d $h)
  [ -f "$O/han$n.jpg" ] || "$P" -I "$C" "$O/han$n.jpg" --h 1550 "$I/han/images/nlvnpf-0146-$n.jpg:0.02,0.03,0.98,0.97" >/dev/null; done
for ((v=$3; v<=$4; v+=2)); do a=$(printf %03d $v); b=$(printf %03d $((v+1)))
  if [ $((v+1)) -le $4 ]; then
    [ -f "$O/viet${a}_$b.jpg" ] || "$P" -I "$C" "$O/viet${a}_$b.jpg" --h 1500 "$I/viet/DKLSG_viet.pdf#$((v+1)):0.03,0.04,0.97,0.96" "$I/viet/DKLSG_viet.pdf#$v:0.03,0.04,0.97,0.96" >/dev/null
  else
    [ -f "$O/viet$a.jpg" ] || "$P" -I "$C" "$O/viet$a.jpg" --h 1500 "$I/viet/DKLSG_viet.pdf#$v:0.03,0.04,0.97,0.96" >/dev/null
  fi; done
for ((h=$1; h<=$2; h++)); do echo "== OCR Hán page_$(printf %03d $h)"; cat "$R/inputs/CV01_HVB_25/02_ocr_tho/han/page_$(printf %03d $h).txt"; done
