#!/usr/bin/env python3
"""Make printable PDFs of the grammar points (g/n4.json, g/n5.json) with headless Chrome.

  python3 tools/make_grammar_pdf.py            # writes pdf/n4-grammar.pdf and pdf/n5-grammar.pdf

A short printable version: each point's pattern, meaning, explanation and how to make it, then the first
five example sentences (N4) with English. The per-sentence grammar notes are left out, and furigana show
only on kanji outside the site's N5 / N4 kanji, as on the test.
"""
import html, json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pdf"
CHROME = next((c for c in ("google-chrome", "chromium", "chromium-browser") if subprocess.run(["which", c], capture_output=True).returncode == 0), None)
RUBY = re.compile(r"([一-鿿々A-Z0-9○×]+)\[([^\]]+)\]")

# The N5 / N4 kanji: the first character of each kanji row in index.html's GROUPS.
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
JKANJI = set(re.findall(r'^"([一-鿿々])\|', SRC[SRC.index("const GROUPS = ["):SRC.index("const KANJI = [")], re.M))

def esc(s): return html.escape(s, quote=False)
def ruby(s): return RUBY.sub(lambda m: f"<ruby>{m[1]}<rt>{m[2]}</rt></ruby>" if any(c not in JKANJI for c in m[1]) else m[1], esc(s))

CSS = """
@page { size: A4; margin: 14mm 14mm 16mm; @bottom-center { content: counter(page); font: 9pt sans-serif; color: #888; } }
body { font-family: "Noto Sans CJK JP", "Noto Sans JP", sans-serif; color: #1a1a1a; font-size: 10pt; line-height: 1.45; margin: 0; }
h1 { font-size: 26pt; margin: 40mm 0 4mm; }
.sub { color: #555; font-size: 11pt; }
.toc { columns: 2; column-gap: 8mm; font-size: 9pt; margin-top: 10mm; padding: 0; list-style: none; }
.toc li { break-inside: avoid; display: flex; gap: 2mm; }
.toc .n { color: #999; width: 8mm; flex: none; }
.toc a { color: inherit; text-decoration: none; }
.pt { break-before: page; }
.pt.compact { break-before: auto; margin-top: 8mm; }
.cover { break-after: page; }
.head { border-bottom: 1.5pt solid #1a1a1a; padding-bottom: 2mm; margin-bottom: 3mm; break-after: avoid; }
.pat { font-size: 17pt; font-weight: 700; }
.num { color: #999; font-size: 10pt; font-weight: 400; margin-right: 3mm; }
.mean { color: #444; font-size: 10.5pt; }
.exp p { margin: 0 0 2mm; }
.form { background: #f3f1ec; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0 3mm; break-inside: avoid; }
.form b { font-size: 8pt; letter-spacing: .05em; color: #777; display: block; }
.form span { display: block; }
ol.ex { margin: 0; padding: 0; list-style: none; counter-reset: ex; }
ol.ex li { break-inside: avoid; display: grid; grid-template-columns: 7mm 1fr; padding: 1.6mm 0; border-top: .4pt solid #ddd; counter-increment: ex; }
ol.ex li::before { content: counter(ex); color: #999; font-size: 8.5pt; padding-top: 3pt; }
.jp { font-size: 12pt; line-height: 1.9; }
rt { font-size: 6pt; color: #555; }
.en { color: #555; font-size: 9.5pt; }
"""

def build(lv, keep, name, title, sub):
    d = json.load(open(ROOT / "g" / f"{lv}.json", encoding="utf-8"))
    pts = d["points"]
    one = keep or all(len(p["ex"]) <= 1 for p in pts)
    parts = [f'<section class="cover"><h1>{esc(title)}</h1><p class="sub">{esc(sub)}</p>'
             '<p class="sub">michaelmunje.com/kanji · written by Claude Sonnet, reviewed by Claude Opus. Mistakes are still possible.</p>'
             '<ol class="toc">' + "".join(f'<li><span class="n">{i}</span><a href="#{p["key"]}"><span lang="ja">{esc(p["pattern"])}</span> · {esc(p["meaning"])}</a></li>' for i, p in enumerate(pts, 1)) + '</ol></section>']
    for i, p in enumerate(pts, 1):
        ex = p["ex"][:keep] if keep else p["ex"]
        parts.append(
            f'<section class="pt{" compact" if one and i > 1 else ""}" id="{p["key"]}"><div class="head"><div class="pat" lang="ja"><span class="num">{i}</span>{esc(p["pattern"])}</div>'
            f'<div class="mean">{esc(p["meaning"])}</div></div>'
            '<div class="exp">' + "".join(f"<p>{esc(t)}</p>" for t in re.split(r"\n\n+", p["explain"])) + '</div>'
            + ('<div class="form"><b>HOW TO MAKE IT</b>' + "".join(f'<span lang="ja">{esc(t)}</span>' for t in p.get("form", [])) + '</div>' if p.get("form") else "")
            + '<ol class="ex">' + "".join(f'<li><div><div class="jp" lang="ja">{ruby(x[0])}</div><div class="en">{esc(x[1])}</div></div></li>' for x in ex) + '</ol></section>')
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title><style>{CSS}</style></head><body>{"".join(parts)}</body></html>'
    OUT.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(doc)
    pdf = OUT / name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file://{f.name}"],
                   check=True, capture_output=True)
    Path(f.name).unlink()
    print(pdf)

if __name__ == "__main__":
    if not CHROME: sys.exit("needs Chrome or Chromium")
    print(len(JKANJI), "N5 / N4 kanji")
    build("n4", 5, "n4-grammar.pdf", "N4 grammar", "126 grammar points, 5 example sentences each. Furigana only on kanji above N4.")
    build("n5", 0, "n5-grammar.pdf", "N5 grammar", "68 grammar points, one example each. Furigana only on kanji above N4.")
