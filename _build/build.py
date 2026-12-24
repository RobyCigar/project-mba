#!/usr/bin/env python3
"""Ubah materi Markdown jadi PDF bercover dan berdaftar isi (butuh wkhtmltopdf)."""
import html, re, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def inline(s):
    codes = []
    def keep(m):
        codes.append("<code>%s</code>" % m.group(1)); return "\0%d\0" % (len(codes) - 1)
    s = re.sub(r"`([^`]+)`", keep, html.escape(s, quote=False))
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])", r"<i>\1</i>", s)
    return re.sub("\0(\\d+)\0", lambda m: codes[int(m.group(1))], s)

def convert(md, top=2):
    out, para, lines, i = [], [], md.splitlines(), 0
    def flush():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para))); para.clear()
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            flush(); block = []; i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i]); i += 1
            out.append("<pre>%s</pre>" % html.escape("\n".join(block)))
        elif re.match(r"#{1,6}\s", s):
            flush(); n = len(s) - len(s.lstrip("#"))
            text = inline(s.lstrip("#").strip())
            # Hanya judul sampai tingkat `top` yang masuk daftar isi.
            out.append("<div class='sub'>%s</div>" % text if n > top else "<h%d>%s</h%d>" % (n, text, n))
        elif s.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            i -= 1
            tag = lambda t, r: "<tr>%s</tr>" % "".join("<%s>%s</%s>" % (t, inline(c), t) for c in r)
            out.append("<table><thead>%s</thead><tbody>%s</tbody></table>" % (tag("th", rows[0]), "".join(tag("td", r) for r in rows[1:])))
        elif re.match(r"([-*]|\d+\.)\s", s):
            flush(); ordered = s[0].isdigit(); items = []
            start = int(s.split(".")[0]) if ordered else 1
            pat = r"\d+\.\s+" if ordered else r"[-*]\s+"
            while i < len(lines) and re.match(pat, lines[i].strip()):
                items.append(re.sub(pat, "", lines[i].strip(), count=1)); i += 1
            i -= 1
            t = 'ol start="%d"' % start if ordered else "ul"
            out.append("<%s>%s</%s>" % (t, "".join("<li>%s</li>" % inline(x) for x in items), t[:2]))
        elif s.startswith(">"):
            flush(); quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip()); i += 1
            i -= 1
            out.append("<blockquote>%s</blockquote>" % inline(" ".join(quote)))
        elif not s or re.fullmatch(r"-{3,}", s):
            flush()
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)

CSS = """
body{font-family:Georgia,serif;font-size:13pt;line-height:1.55;color:#1d1d1f}
h1,h2,h3,h4{font-family:Helvetica,Arial,sans-serif;color:#14365c;page-break-after:avoid;line-height:1.25}
h1{font-size:22pt;border-bottom:3px solid #14365c;padding-bottom:6px;page-break-before:always}
h2{font-size:16pt;margin-top:26px}
.sub{font:bold 13.5pt Helvetica,Arial,sans-serif;color:#14365c;margin:18px 0 6px;page-break-after:avoid}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:11.5pt}
th,td{border:1px solid #b8c2cf;padding:5px 8px;text-align:left;vertical-align:top}
th{background:#e8eef5} tr{page-break-inside:avoid} thead{display:table-header-group}
pre{background:#f4f6f8;padding:10px;font-size:11pt;white-space:pre-wrap;page-break-inside:avoid}
blockquote{border-left:4px solid #c98a2b;margin:12px 0;padding:4px 14px;background:#fdf7ec}
"""

def page(body, extra=""):
    return "<!DOCTYPE html><html><head><meta charset='utf-8'><style>%s%s</style></head><body>%s</body></html>" % (CSS, extra, body)

def cover(title, sub):
    body = ("<div class='c'><div class='k'>PROJECT MBA</div><h1>%s</h1><p class='s'>%s</p>"
            "<p class='f'>Belajar mandiri &middot; Edisi pertama &middot; Desember 2026</p></div>") % (html.escape(title), html.escape(sub))
    extra = ("body{margin:0;background:#14365c}.c{color:#fff;padding:200px 70px 0;height:820px}"
             ".k{font:bold 17pt Helvetica;letter-spacing:8px;color:#e7b45c}"
             ".c h1{color:#fff;border:0;font-size:40pt;page-break-before:avoid}.s{font-size:16pt}.f{margin-top:320px;font-size:12pt;color:#c8d6e8}")
    return page(body, extra)

def build(name, title, sub, files, top=2):
    files = [ROOT / f for f in files]
    missing = [f for f in files if not f.exists()]
    if missing:
        print("LEWATI", name, "- belum ada:", ", ".join(str(m.relative_to(ROOT)) for m in missing)); return
    out = ROOT / "pdf" / (name + ".pdf"); out.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        c, b = Path(tmp) / "cover.html", Path(tmp) / "body.html"
        c.write_text(cover(title, sub), encoding="utf-8")
        b.write_text(page("\n".join(convert(f.read_text(encoding="utf-8"), top) for f in files)), encoding="utf-8")
        cmd = ["wkhtmltopdf", "--quiet", "--encoding", "utf-8", "-s", "A4", "-T", "18", "-B", "18", "-L", "18", "-R", "18",
               "cover", str(c), "toc", "--toc-header-text", "Daftar Isi",
               str(b), "--footer-center", "[page]", "--footer-font-size", "9", str(out)]
        r = subprocess.run(cmd, capture_output=True, text=True)
    print(name, "->", "OK" if out.exists() and r.returncode == 0 else "GAGAL: " + r.stderr[-500:])

build("00-silabus", "Silabus Lengkap", "Kurikulum, mata kuliah, dan daftar bab", ["01-silabus/silabus-core.md", "01-silabus/silabus-konsentrasi.md"], top=3)

NAMES = {}
for f in (ROOT / "01-silabus").glob("*.md"):
    for code, nm in re.findall(r"^###? (PRE\d|C\d\d|OPS\d|FAM\d|AIM\d|ENT\d|FIN\d|MKT\d|TEC\d|HRO\d|CST\d|CAP)\b[ :.-]*(.*)$", f.read_text(encoding="utf-8"), re.M):
        NAMES[code] = nm.strip()

for d in sorted((ROOT / "02-materi").iterdir()):
    if not d.is_dir():
        continue
    code = d.name.split("-")[0]
    title = NAMES.get(code) or code
    bab = sorted(f for f in d.glob("bab-*.md") if re.fullmatch(r"bab-\d+\.md", f.name))
    keys = sorted(d.glob("bab-*-kunci.md"))
    rel = lambda fs: [str(f.relative_to(ROOT)) for f in fs if f.exists()]
    if bab:
        build(d.name, title, "%s: %d bab%s" % (code, len(bab), " dan ujian akhir" if (d / "ujian.md").exists() else ""), rel(bab + [d / "ujian.md"]))
    if keys:
        build(code + "-kunci-jawaban", "Kunci Jawaban", "%s %s" % (code, title), rel(keys + [d / "ujian-kunci.md"]))

build("buku-pabrik", "Buku Pabrik", "Menyerap ilmu produksi lilin, dari wawancara sampai SOP",
      ["03-buku-pabrik/" + f for f in ("01-wawancara-bapak.md", "02-lembar-pengamatan.md", "03-template-sop-resep.md", "04-hpp-per-produk.md", "05-peta-otomatisasi.md")])
