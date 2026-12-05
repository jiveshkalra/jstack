#!/usr/bin/env bash
# Preflight for an HTML page without screenshots: placeholders, external assets,
# dead in-page links, and sideways scroll at phone width. Prints problems; exits 1 if any.
# Usage: check_page.sh /absolute/path/page.html
set -euo pipefail
page="${1:?usage: check_page.sh /absolute/path/page.html}"
fail=0
say() { echo "FAIL: $*"; fail=1; }

grep -q '{{' "$page" && say "placeholder '{{' left in the page"
ext=$(grep -oE '(href|src)="(https?:)?//[^"]*"|@import|url\((["'"'"'])?https?:' "$page" || true)
[ -n "$ext" ] && say "external reference (page must be self-contained): $(echo "$ext" | head -3 | tr '\n' ' ')"
for id in $(grep -oE 'href="#[^"]+"' "$page" | sed 's/href="#//;s/"$//' | sort -u); do
  grep -q "id=\"$id\"" "$page" || say "link to #$id has no matching id"
done

# Phone width: render at 390px in headless Chrome and list elements wider than the viewport
# (tables and code inside their own scroll box are allowed).
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
command -v google-chrome >/dev/null 2>&1 && chrome=$(command -v google-chrome)
if [ -x "$chrome" ]; then
  tmp=$(mktemp -d)
  cp "$page" "$tmp/p.html"
  cat >>"$tmp/p.html" <<'JS'
<script>addEventListener('load',function(){var w=innerWidth,bad=[].slice.call(document.querySelectorAll('body *')).filter(function(e){return e.getBoundingClientRect().right>w+1&&!e.closest('.tablebox,pre,.svgbox,.flow-shell,.pipe')}).slice(0,5).map(function(e){return e.tagName+'.'+(e.className||'')});var o=document.createElement('pre');o.id='__overflow';o.textContent='OVERFLOW:'+document.documentElement.scrollWidth+'/'+w+':'+bad.join(',');document.body.appendChild(o)})</script>
JS
  # Chrome headless won't size a window below ~500px, so emulate a phone through a 390px iframe.
  printf '<html><body style="margin:0"><iframe id="f" src="p.html" style="width:390px;height:2000px;border:0"></iframe><script>document.getElementById("f").onload=function(){var r=this.contentDocument.getElementById("__overflow");document.body.setAttribute("data-r",r?r.textContent:"none")}</script></body></html>' >"$tmp/frame.html"
  out=$("$chrome" --headless=new --disable-gpu --allow-file-access-from-files --virtual-time-budget=4000 --dump-dom "file://$tmp/frame.html" 2>/dev/null | grep -oE 'data-r="[^"]*"' || true)
  case "$out" in
    *OVERFLOW:390/390:\"*) : ;;
    "") echo "WARN: phone-width check did not run (no result from Chrome)";;
    *) say "page scrolls sideways at 390px: $out";;
  esac
else
  echo "WARN: Chrome not found; phone-width check skipped"
fi

[ "$fail" = 0 ] && echo "OK: $page"
exit "$fail"
