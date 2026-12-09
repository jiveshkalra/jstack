#!/usr/bin/env python3
"""Shareable copies: one self-contained HTML (every image inlined) and a PDF printed from it, in <audit>/share/.

  python3 -I share.py "<Brand>-Locus-Visibility-Audit"

Open the PDF and check every page before it leaves the team. Review rounds happen in index.html, not the PDF.
"""
import base64
import mimetypes
import os
import re
import subprocess
import sys

d = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2:
    sys.exit('usage: python3 -I share.py "<Brand>-Locus-Visibility-Audit"')
name = sys.argv[1]
out = os.path.join(d, "..", "share")
os.makedirs(out, exist_ok=True)
h = open(f"{d}/index.html").read()
missing = []


def inline(m):
    attr, q, path = m.group(1), m.group(2), m.group(3)
    if path.startswith(("data:", "http", "#", "mailto:")):
        return m.group(0)
    f = os.path.normpath(os.path.join(d, path.split("?")[0]))
    if not os.path.isfile(f):
        missing.append(path)
        return m.group(0)
    mt = "image/svg+xml" if f.endswith(".svg") else (mimetypes.guess_type(f)[0] or "application/octet-stream")
    return f"{attr}={q}data:{mt};base64,{base64.b64encode(open(f, 'rb').read()).decode()}{q}"


h = re.sub(r"""(src|href)=(["'])([^"']+)\2""", inline, h)
if missing:
    sys.exit(f"missing files: {missing}")
html = os.path.join(out, f"{name}.html")
open(html, "w").write(h)
chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                f"--print-to-pdf={out}/{name}.pdf", f"file://{html}"], check=True, capture_output=True)
print(html)
print(f"{out}/{name}.pdf")
