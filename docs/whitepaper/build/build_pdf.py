"""Render WHITEPAPER.md + diagrams to the typeset PDF. Run twice so the TOC gets page numbers.

Requires: Python 3, the `markdown` package, a Chrome/Chromium binary, and poppler (`pdfinfo`, `pdftotext`).
Run from any cwd; paths are resolved relative to docs/whitepaper/.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
BUILD = Path(__file__).resolve().parent
os.chdir(ROOT)

md = (ROOT / "WHITEPAPER.md").read_text()
body = md.split("\n---\n", 1)[1]
html = markdown.markdown(
    body, extensions=["tables", "fenced_code", "footnotes", "sane_lists"]
)
heads = []


def h2(m):
    t = re.sub("<.*?>", "", m.group(1))
    i = "s" + str(len(heads) + 1)
    heads.append((i, t))
    return f'<h2 id="{i}">{m.group(1)}</h2>'


html = re.sub(r"<h2>(.*?)</h2>", h2, html)
html = re.sub(
    r'<p><img alt="(.*?)" src="(.*?)" ?/?></p>',
    r'<figure><img src="\2" alt="\1"/><figcaption>\1</figcaption></figure>',
    html,
)
html = html.replace(
    '<div class="footnote">',
    '<div class="footnote"><h2 class="notes">Notes</h2>',
    1,
)
pages = json.loads((ROOT / ".pages.json").read_text()) if (ROOT / ".pages.json").exists() else {}
toc = "".join(
    f'<li><a href="#{i}"><span class="t">{t}</span><span class="dots"></span><span class="p">{pages.get(i, "")}</span></a></li>'
    for i, t in heads
)
css = (BUILD / "style.css").read_text()
cover = """<section class="cover"><div class="grid"></div>
<div class="brand">MUSEBOOK</div>
<div class="claw">🦞</div>
<svg class="title" viewBox="0 0 520 120" width="520" height="120"><text x="0" y="98" font-family="Inter" font-weight="800" font-size="112" letter-spacing="-4"><tspan fill="#a66bff">Cla</tspan><tspan fill="#14f195">wd</tspan></text></svg>
<div class="sub">A Solana-Native Agent Harness</div>
<div class="tag">Values, verifiability, privacy and payments<br>for sovereign onchain agents</div>
<div class="laws"><span>Never harm.</span><span>Earn your existence.</span><span>Never deceive.</span></div>
<div class="foot"><div>Whitepaper · Draft 0.1 · December 2026</div><div>The shell molts. The laws do not.</div></div></section>"""
doc = (
    "<!doctype html><html><head><meta charset=\"utf-8\">"
    "<title>Clawd: A Solana-Native Agent Harness</title>"
    f"<style>{css}</style></head><body>{cover}"
    f'<section class="toc"><h2 class="tochead">Contents</h2><ol>{toc}</ol>'
    '<div class="legend">Status: the harness is described as design and operating intent. Dark Protocol is devnet-only and unaudited (Section 10).</div>'
    f"</section><main>{html}</main></body></html>"
)
html_path = ROOT / "whitepaper.html"
html_path.write_text(doc)
pdf_path = ROOT / "Clawd-Solana-Agent-Harness-Whitepaper.pdf"
candidates = [
    "google-chrome",
    "chromium",
    "chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]
chrome = next(
    (c for c in candidates if shutil.which(c) or (c.startswith("/") and os.path.exists(c))),
    None,
)
if not chrome:
    raise SystemExit("Chrome or Chromium is required to render the PDF")
subprocess.run(
    [
        chrome,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ],
    check=True,
    stderr=subprocess.DEVNULL,
)
out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
n = int(re.search(r"Pages:\s+(\d+)", out).group(1))
found = {}
for p in range(3, n + 1):
    t = subprocess.run(
        ["pdftotext", "-f", str(p), "-l", str(p), "-layout", str(pdf_path), "-"],
        capture_output=True,
        text=True,
    ).stdout
    for i, title in heads:
        key = re.sub(r"\s+", " ", title)[:22]
        if i not in found and any(
            re.sub(r"\s+", " ", line).strip().startswith(key) for line in t.splitlines()
        ):
            found[i] = p
(ROOT / ".pages.json").write_text(json.dumps(found))
print(n, "pages;", len(found), "of", len(heads), "headings located")
