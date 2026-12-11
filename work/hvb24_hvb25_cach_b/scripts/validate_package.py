"""Kiểm tra độc lập một gói nộp CV01_<MÃ> theo Guideline (cấu trúc thư mục, TSV, XLSX, notes, OCR thô)
và lọc các cặp nghi vấn để soát tay.

    .venv/bin/python scripts/validate_package.py CV01_HVB_27 HVB_27 [--show 30]

In: LỖI (vi phạm yêu cầu bắt buộc) và CẢNH BÁO (cặp nghi là tiêu đề/rác/lệch độ dài, cần xem).
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
CJK = re.compile(r"[㐀-鿿\U00020000-\U0003134f]")
LATIN = re.compile(r"[A-Za-zÀ-ỹĐđ]")
LABEL = re.compile(r"(第?[一二三四五六七八九十百千零〇]+[條条])|(=====)")
VTITLE = re.compile(r"^\s*(Chương|Hết quyển|Quyển|Mục|Phần)\b", re.I)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pkg")
    ap.add_argument("code")
    ap.add_argument("--show", type=int, default=25)
    a = ap.parse_args()
    pkg = Path(a.pkg) if Path(a.pkg).is_absolute() or Path(a.pkg).exists() else ROOT / a.pkg
    err, warn = [], []

    # 1. Cấu trúc thư mục
    need = ["01_nguon/han", "01_nguon/viet", "02_ocr_tho/han", "02_ocr_tho/viet", "03_text_sach/han.txt",
            "03_text_sach/viet.txt", f"04_dong_hang/{a.code}_parallel.tsv", f"04_dong_hang/{a.code}_parallel.xlsx",
            "notes.xlsx", "README.md"]
    for n in need:
        p = pkg / n
        if not p.exists():
            err.append(f"thiếu {n}")
        elif p.is_dir() and not any(p.rglob("*")):
            err.append(f"thư mục rỗng {n}")
        elif p.is_file() and p.stat().st_size == 0:
            err.append(f"file rỗng {n}")
    raw = [f for f in (pkg / "02_ocr_tho").rglob("*.txt")] if (pkg / "02_ocr_tho").exists() else []
    if raw and not any("=====page" in f.read_text(encoding="utf-8", errors="ignore") for f in raw):
        warn.append("không file OCR thô nào có mốc =====page N=====")

    # 2. TSV
    tsv = pkg / f"04_dong_hang/{a.code}_parallel.tsv"
    data = tsv.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        err.append("TSV không phải UTF-8"); text = data.decode("utf-8", "replace")
    if text.startswith("﻿"):
        warn.append("TSV có BOM")
    lines = text.rstrip("\n").split("\n")
    pairs = []
    for i, ln in enumerate(lines, 1):
        if ln.endswith("\r"):
            ln = ln[:-1]
        if ln.count("\t") != 1:
            err.append(f"TSV dòng {i}: {ln.count(chr(9))} tab"); continue
        h, v = ln.split("\t")
        if not h.strip() or not v.strip():
            err.append(f"TSV dòng {i}: vế rỗng")
        if h != h.strip() or v != v.strip():
            warn.append(f"TSV dòng {i}: khoảng trắng đầu/cuối")
        if "  " in h or "   " in v:
            warn.append(f"TSV dòng {i}: nhiều dấu cách liền")
        pairs.append((h, v))
    if lines and lines[0].split("\t")[0] in ("Hán", "han", "Han"):
        err.append("TSV có dòng tiêu đề")
    dup = [k for k, c in Counter(pairs).items() if c > 1]
    if dup:
        err.append(f"TSV có {len(dup)} cặp trùng")

    # 3. XLSX
    wb = openpyxl.load_workbook(pkg / f"04_dong_hang/{a.code}_parallel.xlsx")
    if "DONG_HANG" not in wb.sheetnames:
        err.append("XLSX thiếu sheet DONG_HANG")
    else:
        ws = wb["DONG_HANG"]
        if ws.max_column != 2:
            err.append(f"DONG_HANG có {ws.max_column} cột")
        if [ws.cell(1, 1).value, ws.cell(1, 2).value] != ["Hán", "Việt"]:
            err.append(f"tiêu đề DONG_HANG = {[ws.cell(1, 1).value, ws.cell(1, 2).value]}")
        if ws.merged_cells.ranges:
            err.append("DONG_HANG có ô gộp")
        rows = []
        for r in ws.iter_rows(min_row=2):
            vals = [c.value for c in r[:2]]
            if any(c.data_type == "f" for c in r[:2]):
                err.append(f"DONG_HANG hàng {r[0].row}: có công thức")
            if vals == [None, None]:
                err.append(f"DONG_HANG hàng {r[0].row}: dòng trống"); continue
            rows.append(tuple("" if x is None else str(x) for x in vals))
        if rows != pairs:
            n = next((i for i, (x, y) in enumerate(zip(rows, pairs)) if x != y), min(len(rows), len(pairs)))
            err.append(f"XLSX ≠ TSV (XLSX {len(rows)} hàng, TSV {len(pairs)} dòng, lệch đầu tiên ở cặp {n + 1})")

    # 4. notes.xlsx
    nb = openpyxl.load_workbook(pkg / "notes.xlsx")
    hdr = [str(c.value or "").strip().lower() for c in next(nb.active.iter_rows(max_row=1))]
    want = ["tên tài liệu", "câu hán", "câu việt", "loại lỗi", "bản chỉnh sửa"]
    if not all(any(w in h for h in hdr) for w in want):
        warn.append(f"notes.xlsx tiêu đề {hdr}")

    # 5. Cặp nghi vấn (tiêu chí 7: tiêu đề/số trang/rác; tiêu chí 1–3: lệch độ dài)
    sus = []
    for i, (h, v) in enumerate(pairs, 1):
        hc = len(CJK.findall(h.replace("[MASK]", "")))
        vs = len(v.split())
        why = []
        if LATIN.search(h.replace("[MASK]", "")):
            why.append("chữ Latin trong vế Hán")
        if hc == 0:
            why.append("vế Hán không có chữ Hán")
        if LABEL.search(h):
            why.append("nhãn 條/mốc trang trong vế Hán")
        if VTITLE.match(v) and vs < 8:
            why.append("vế Việt giống tiêu đề")
        if re.fullmatch(r"[\d\s.,()]+", v):
            why.append("vế Việt chỉ có số")
        if hc >= 4 and (vs / hc < 0.45 or vs / hc > 4.5):
            why.append(f"tỉ lệ âm tiết/chữ {vs / hc:.2f}")
        if h.count("[MASK]") >= 6:
            why.append(f"{h.count('[MASK]')} [MASK]")
        if why:
            sus.append((i, "; ".join(why), h, v))

    print(f"== {a.pkg}: {len(pairs)} cặp")
    print(f"LỖI ({len(err)}):", *err[:40], sep="\n  ") if err else print("LỖI: không có")
    print(f"CẢNH BÁO ({len(warn)}):", *warn[:20], sep="\n  ") if warn else print("CẢNH BÁO: không có")
    print(f"CẶP NGHI VẤN cần soát: {len(sus)}")
    for i, why, h, v in sus[: a.show]:
        print(f"  [{i}] {why}\n     H: {h[:90]}\n     V: {v[:120]}")
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
