#!/usr/bin/env python3
"""Render paper/dark-period.md to a flattened PDF: markdown -> HTML -> Chrome PDF -> 175 dpi PNGs -> img2pdf."""
import glob, re, subprocess, sys
from pathlib import Path
import markdown, img2pdf
HERE = Path(__file__).resolve().parent; B = HERE / "build"; B.mkdir(exist_ok=True)
src = (HERE / "dark-period.md").read_text()
src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)  # drop YAML front matter
body = markdown.markdown(src, extensions=["tables", "fenced_code"])
body = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>', r'<figure><img alt="\1" src="\2"></figure>', body)
css = """
@page { size: Letter; margin: 0.8in 0.85in; }
body { font-family: 'DejaVu Serif', Georgia, serif; font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 22pt; margin: 0 0 4pt; line-height: 1.15; }
h1 + p { font-size: 13pt; color: #444; margin-top: 0; }
h2 { font-size: 14pt; margin-top: 22pt; border-bottom: 1px solid #ccc; padding-bottom: 3pt; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin-top: 14pt; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 8pt 0 12pt; page-break-inside: avoid; }
th, td { border: 1px solid #ccc; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #f0f0f0; }
figure { margin: 10pt 0 2pt; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; }
em { color: #555; font-size: 9pt; }
blockquote { border-left: 3px solid #999; margin: 8pt 0; padding: 2pt 10pt; color: #333; font-style: italic; page-break-inside: avoid; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; background: #f4f4f4; padding: 0 2pt; }
a { color: #1a4f8a; text-decoration: none; word-break: break-all; }
li { margin: 2pt 0; }
"""
html = f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
hp = HERE / "dark-period.html"; hp.write_text(html)  # lives next to the .md so ../figures paths resolve
raw = B / "raw.pdf"
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={raw}", hp.as_uri()], check=True, capture_output=True)
hp.unlink()
for f in glob.glob(str(B / "pg-*.png")): Path(f).unlink()
subprocess.run(["pdftoppm", "-r", "175", "-png", str(raw), str(B / "pg")], check=True)
pages = sorted(glob.glob(str(B / "pg-*.png")))
(HERE / "dark-period.pdf").write_bytes(img2pdf.convert(pages))
print(f"{len(pages)} pages -> {HERE / 'dark-period.pdf'}")
