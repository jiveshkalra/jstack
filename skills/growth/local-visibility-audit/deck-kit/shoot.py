#!/usr/bin/env python3
"""Screenshot every slide of index.html at 1920x1080 with headless Chrome, one slide per run.

  python3 -I shoot.py                 all slides -> <audit>/screenshots/slide-NN.png
  python3 -I shoot.py 3 7             only slides 3 and 7
  python3 -I shoot.py --out DIR       write somewhere else (e.g. a review round)
  python3 -I shoot.py --demo          the demo deck -> demo/screenshots/

Look at every screenshot after a build: overflow, clipped text, empty charts, missing images.
"""
import os
import subprocess
import sys
import tempfile

DECK = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
args = sys.argv[1:]
demo = "--demo" in args
out = os.path.join(DECK, "demo", "screenshots") if demo else os.path.join(os.path.dirname(DECK), "screenshots")
if "--out" in args:
    out = os.path.abspath(args[args.index("--out") + 1])
    del args[args.index("--out"):args.index("--out") + 2]
html = open(os.path.join(DECK, "index.html")).read()
n = html.count('<section class="slide')
only = [int(a) for a in args if a.isdigit()] or range(1, n + 1)
os.makedirs(out, exist_ok=True)
for i in only:
    css = (f"<base href='file://{DECK}/'><style>html,body{{background:#fff!important}}"
           f".slide{{display:none!important}}.slide:nth-of-type({i}){{display:block!important;margin:0!important}}</style>")
    page = html.replace("<head>", "<head>" + css, 1)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, dir="/tmp") as f:
        f.write(page)
    png = os.path.join(out, f"slide-{i:02d}.png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1920,1080", "--virtual-time-budget=6000", f"--screenshot={png}", f"file://{f.name}"],
                   check=True, capture_output=True)
    os.unlink(f.name)
print(len(only), "of", n, "slides ->", out)
