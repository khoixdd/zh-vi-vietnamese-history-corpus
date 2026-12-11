#!/bin/bash
# Dựng lại mọi lô theo thứ tự (dùng khi đổi cách làm sạch luồng). t01–t23: tập Thượng; t24–: tập Trung; tập Hạ ghi trong TAP_HA.
cd "$(dirname "$0")/.." || exit 1
rm -f lo/cur_*.txt
LOG=$(mktemp -d); TAP_HA_FROM=${TAP_HA_FROM:-999}
for f in $(ls spec/t*.spec | sort); do
  b=$(basename "$f" .spec); n=$((10#$(echo "$b" | sed 's/^t\([0-9]*\).*/\1/')))
  if [ $n -le 23 ]; then tap=thuong; elif [ $n -lt $TAP_HA_FROM ]; then tap=trung; else tap=ha; fi
  python3 -I scripts/s24.py make $tap "$f" lo/$b.tsv > "$LOG/mk_$b.log" 2>&1 || { echo "LỖI $b"; tail -3 "$LOG/mk_$b.log"; exit 1; }
  grep -h "cặp" "$LOG/mk_$b.log" | sed "s/^/$b: /"
done
