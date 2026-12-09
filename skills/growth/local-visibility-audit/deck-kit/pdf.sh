#!/bin/bash
# Build the deck, print it to PDF with headless Chrome (render.py sets @page 1920px 1080px, margin 0: one slide
# per page) and write small PNG previews of every page. Usage: ./pdf.sh "<Brand>-Locus-Visibility-Audit" [--demo]
set -e
D="$(cd "$(dirname "$0")" && pwd)"
NAME="${1:?usage: pdf.sh <Brand>-Locus-Visibility-Audit [--demo]}"
python3 -I "$D/build.py" ${2:-}
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=8000 --print-to-pdf="$D/$NAME.pdf" "file://$D/index.html" 2>/dev/null
P="$D/preview"; [ -d "$P" ] && /usr/bin/trash "$P"; mkdir -p "$P"
pdftoppm -png -r 36 "$D/$NAME.pdf" "$P/s"
echo "$D/$NAME.pdf: $(ls "$P" | wc -l | tr -d ' ') pages"
