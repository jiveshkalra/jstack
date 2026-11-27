#!/usr/bin/env python3
"""stack_embed: put a stack-diagram into a house-theme page, with every tile clickable.

    python3 ~/.claude/skills/html/stack_embed.py DIAGRAM.html DETAILS.json [--page OUT.html]

DIAGRAM.html is the built output of the `stack-diagram` skill (logos and fonts already inlined).
DETAILS.json says what each tile does, keyed by the tile's name exactly as drawn:

    {
      "Next.js":  {"what": "The chat screen. It never talks to the database directly.",
                   "steps": ["Takes the question", "Asks Supabase for the closest passages", "Sends both to Claude"],
                   "code": "apps/web/app/chat/page.tsx:30"},
      "Supabase": {"what": "...", "steps": ["..."]}
    }

"what" (one or two plain sentences) and "steps" (what happens inside, in order) are required for
every tile; "code" (path:line; path:line) is for tiles that are our own code. Prints an
<iframe srcdoc> block to paste into the page: the diagram keeps its own look and fonts, and a
click on any tile opens a drawer inside it. --page writes a bare page instead, to look at.

The build fails, naming the tiles, when a tile has no details: a diagram he cannot click into is
not finished.
"""
import html
import json
import pathlib
import re
import sys

ADDON_CSS = """
.head{display:none}
html,body{overflow-x:auto!important}
body{margin:0!important;padding:0!important;background:var(--color-paper,#fafbfc)}
.foot{display:none}
.page{padding:8px 4px 4px!important;box-shadow:none!important;border:0!important;margin:0!important;max-width:none!important}
.node{cursor:pointer;border-radius:14px;outline:none}
.node .tile{transition:box-shadow .12s,transform .12s}
.node:hover .tile,.node:focus-visible .tile,.node[aria-expanded=true] .tile{box-shadow:0 0 0 2px var(--color-accent,#2f6fed);transform:translateY(-1px)}
.sd-hint{font:12px/1.4 var(--font-mono,ui-monospace,monospace);color:var(--color-muted,#777);margin:0 0 8px 2px}
#sd-drawer{position:fixed;top:0;right:0;bottom:0;width:min(400px,92%);background:var(--color-paper,#fff);color:var(--color-ink,#1c1f24);
  border-left:1px solid var(--color-rule-2,#ccd);box-shadow:-12px 0 32px rgb(0 0 0 / .08);transform:translateX(105%);transition:transform .16s ease-out;
  display:flex;flex-direction:column;z-index:50;font:14px/1.5 var(--font-display,system-ui,sans-serif)}
#sd-drawer.on{transform:none}
#sd-drawer header{display:flex;gap:10px;align-items:center;padding:14px 16px;border-bottom:1px solid var(--color-rule-2,#ccd)}
#sd-drawer header img{width:28px;height:28px;object-fit:contain}
#sd-drawer h2{margin:0;font-size:17px;font-weight:650;flex:1}
#sd-drawer .role{font:12px var(--font-mono,ui-monospace,monospace);color:var(--color-muted,#777)}
#sd-drawer button{font:inherit;border:1px solid var(--color-rule-2,#ccd);background:transparent;color:inherit;border-radius:8px;padding:3px 10px;cursor:pointer}
#sd-body{padding:14px 16px 20px;overflow:auto}
#sd-body p{margin:0 0 12px}
#sd-body h3{margin:16px 0 6px;font:600 11px var(--font-mono,ui-monospace,monospace);letter-spacing:.06em;text-transform:uppercase;color:var(--color-muted,#777)}
#sd-body ol{margin:0;padding-left:20px}#sd-body li{margin:0 0 6px}
#sd-body code{font:12px var(--font-mono,ui-monospace,monospace);background:var(--color-paper-2,#f1f3f6);padding:1px 5px;border-radius:5px;word-break:break-all}
#sd-body ul{margin:0;padding-left:18px}
@media (prefers-reduced-motion:reduce){#sd-drawer,.node .tile{transition:none}}
"""

ADDON_JS = """
(()=>{const D=__DETAILS__,dr=document.getElementById('sd-drawer'),body=document.getElementById('sd-body');let open=null;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function show(n){const name=n.querySelector('.name').textContent.trim(),d=D[name];if(!d)return;
 if(open)open.setAttribute('aria-expanded','false');open=n;n.setAttribute('aria-expanded','true');
 const img=n.querySelector('.tile img');document.getElementById('sd-icon').src=img?img.src:'';document.getElementById('sd-icon').style.display=img?'':'none';
 document.getElementById('sd-title').textContent=name;const r=n.querySelector('.role');document.getElementById('sd-role').textContent=r?r.textContent.trim():'';
 let h='<p>'+esc(d.what)+'</p><h3>What happens inside</h3><ol>'+d.steps.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ol>';
 for(const [k,t] of [['in','Comes in from'],['out','Goes out to']])if(d[k]&&d[k].length)h+='<h3>'+t+'</h3><ul>'+d[k].map(s=>'<li>'+esc(s)+'</li>').join('')+'</ul>';
 if(d.code)h+='<h3>Code</h3><p>'+d.code.split(';').map(s=>s.trim()).filter(Boolean).map(s=>'<code>'+esc(s)+'</code>').join(' ')+'</p>';
 body.innerHTML=h;body.scrollTop=0;dr.classList.add('on');document.getElementById('sd-close').focus()}
function hide(){dr.classList.remove('on');if(open){open.setAttribute('aria-expanded','false');open.focus();open=null}}
document.querySelectorAll('.node').forEach(n=>{n.tabIndex=0;n.setAttribute('role','button');n.setAttribute('aria-expanded','false');
 n.addEventListener('click',()=>open===n?hide():show(n));n.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show(n)}})});
document.getElementById('sd-close').onclick=hide;addEventListener('keydown',e=>{if(e.key==='Escape')hide()});
document.addEventListener('click',e=>{if(open&&!e.target.closest('.node')&&!e.target.closest('#sd-drawer'))hide()});
})();
"""

DRAWER = ('<aside id="sd-drawer" aria-live="polite"><header><img id="sd-icon" alt=""><div style="flex:1"><h2 id="sd-title"></h2>'
          '<div class="role" id="sd-role"></div></div><button id="sd-close" type="button">Close</button></header><div id="sd-body"></div></aside>')


def fail(msg):
    sys.exit('stack_embed: ' + msg)


def main(argv):
    page = None
    if '--page' in argv:
        i = argv.index('--page')
        page = pathlib.Path(argv[i + 1])
        del argv[i:i + 2]
    if len(argv) != 2:
        print(__doc__)
        return 2
    doc = pathlib.Path(argv[0]).read_text(encoding='utf-8')
    details = json.loads(pathlib.Path(argv[1]).read_text(encoding='utf-8'))
    left = sorted(set(re.findall(r'%%[A-Za-z0-9_-]+%%', doc)))
    if left:
        fail(f'{argv[0]} still has unbuilt tokens {left}. Run the stack-diagram skill\'s scripts/build.py first, then pass its output.')
    names = [html.unescape(re.sub(r'<[^>]+>', '', m)).strip()
             for m in re.findall(r'<div class="node"[^>]*>.*?<div class="name">(.*?)</div>', doc, re.S)]
    if not names:
        fail(f'no tiles found in {argv[0]}. It must be the stack-diagram skill\'s HTML (div.node > div.name).')
    missing = [n for n in names if not (isinstance(details.get(n), dict) and details[n].get('what') and details[n].get('steps'))]
    if missing:
        fail('these tiles have no details: ' + ', '.join(missing) + '. Add each to the details JSON, keyed by its exact name, with '
             '"what" (one or two plain sentences) and "steps" (a list: what happens inside, in order).')
    extra = sorted(set(details) - set(names))
    if extra:
        fail('details for tiles that are not in the diagram: ' + ', '.join(extra) + '. Keys must match tile names exactly: ' + ', '.join(names))
    m = re.search(r'\.canvas\s*\{[^}]*?height:\s*(\d+)px', doc)
    height = (int(m.group(1)) if m else 540) + 150
    addon = ('<style>' + ADDON_CSS + '</style>' + DRAWER + '<script>' +
             ADDON_JS.replace('__DETAILS__', json.dumps(details).replace('</', '<\\/')) + '</script>')
    hint = '<p class="sd-hint">Click any tile to see what it does.</p>'
    doc = re.sub(r'(<div class="scroller">)', hint + r'\1', doc, count=1)
    if '</body>' not in doc:
        fail(f'{argv[0]} has no </body>; pass the full built diagram file.')
    doc = doc.replace('</body>', addon + '</body>', 1)
    if page:
        page.write_text(doc, encoding='utf-8')
        print(page)
        return 0
    print(f'<iframe class="stackmap" title="Architecture diagram: click a tile for details" loading="lazy" '
          f'style="width:100%;height:{height}px;border:1px solid var(--line,#ddd);border-radius:12px;background:#fff" '
          f'srcdoc="{html.escape(doc, quote=True)}"></iframe>')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
