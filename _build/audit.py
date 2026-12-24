#!/usr/bin/env python3
"""Cek kelengkapan materi terhadap silabus. Keluar dengan status 1 kalau belum lengkap."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
codes = []
for f in ("silabus-core.md", "silabus-konsentrasi.md"):
    s = (ROOT / "01-silabus" / f).read_text(encoding="utf-8")
    parts = re.split(r"^###? (?=(?:PRE|C|OPS|FAM|AIM|ENT|FIN|MKT|TEC|HRO|CST)\d)", s, flags=re.M)[1:]
    for p in parts:
        code = p.split()[0]
        sec = re.split(r"^## ", p, flags=re.M)[0]
        codes.append((code, len(re.findall(r"^\|\s*\d+\s*\|", sec, re.M))))
codes.append(("CAP", 3))

words = lambda p: len(p.read_text(encoding="utf-8").split())
done, todo, short = [], [], []
for code, n in codes:
    d = next((ROOT / "02-materi").glob(code + "-*"), None)
    need = ["bab-%02d.md" % i for i in range(1, n + 1)]
    if code != "CAP":
        need += ["bab-%02d-kunci.md" % i for i in range(1, n + 1)] + ["ujian.md", "ujian-kunci.md"]
    missing = [x for x in need if d is None or not (d / x).exists()]
    (todo if missing else done).append((code, n, missing))
    for i in range(1, n + 1):
        p = d / ("bab-%02d.md" % i) if d else None
        if p and p.exists() and code != "CAP" and words(p) < 5500:
            short.append("%s bab %d (%d kata)" % (code, i, words(p)))

print("LENGKAP (%d):" % len(done), " ".join(c for c, _, _ in done))
print("\nBELUM LENGKAP (%d):" % len(todo))
for code, n, m in todo:
    print("-", code, "(semua %d file)" % len(m) if len(m) == (3 if code == "CAP" else 2 * n + 2) else ": " + ", ".join(m))
print("\nBAB DI BAWAH 5500 KATA (%d):" % len(short))
for x in short:
    print("-", x)
sys.exit(1 if todo or short else 0)
