#!/usr/bin/env python3
"""Dựng lại mọi lô theo thứ tự, bản Python của rebuild.sh, chạy được trên Windows/macOS/Linux.
Dùng khi đổi cách làm sạch luồng hoặc lỡ ghi sai một lô:
    python scripts/rebuild.py                    (chạy từ redo/HVB24)
    python scripts/rebuild.py --ha-from 40       (lô t40 trở đi là tập Hạ)
t01–t23: tập Thượng; t24 đến trước --ha-from: tập Trung; từ --ha-from: tập Hạ."""
import re, subprocess, sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass

B = Path(__file__).resolve().parents[1]
ha_from = int(sys.argv[sys.argv.index('--ha-from') + 1]) if '--ha-from' in sys.argv else 999
for f in (B / 'lo').glob('cur_*.txt'):
    f.unlink()
for spec in sorted((B / 'spec').glob('t*.spec')):
    n = int(re.match(r't(\d+)', spec.stem).group(1))
    tap = 'thuong' if n <= 23 else ('trung' if n < ha_from else 'ha')
    r = subprocess.run([sys.executable, '-I', str(B / 'scripts/s24.py'), 'make', tap, str(spec), str(B / 'lo' / (spec.stem + '.tsv'))],
                       cwd=B, capture_output=True, text=True, encoding='utf-8', env={'PYTHONIOENCODING': 'utf-8', **__import__('os').environ})
    out = r.stdout + r.stderr
    if r.returncode:
        print(f'LỖI {spec.stem}\n' + '\n'.join(out.splitlines()[-5:])); sys.exit(1)
    print(f'{spec.stem}: ' + next((l for l in out.splitlines() if 'cặp' in l), '?'))
