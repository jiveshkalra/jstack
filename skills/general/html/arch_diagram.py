"""House-style architecture diagrams for html-skill pages: swimlane system maps drawn as inline SVG.

Use this for any "architecture", "how is everything connected", "deep dive", "step by step how X works" page.
It is the look Jivesh approved on 2026-10-21 (Locus Intelligence architecture page): lanes per deployable,
boxes coloured by layer with real names, circled arrow numbers, a table explaining every arrow, dashed red for
locked write paths. Import it from your page generator; never hand-draw a new style.

    import sys, pathlib; sys.path.insert(0, str(pathlib.Path.home() / '.claude/skills/html'))
    from arch_diagram import *
    body = [frame(10, 40, 170, 300, 'Google + GCP'), frame(200, 40, 255, 300, 'workers · Cloud Run'), ...,
            box(20, 70, 150, 70, 'google', 'Google Ads API', ['read by the Ads sync', 'written by the executor'], detail_id='google-ads-details'),
            arrow(1, [(170, 96), (210, 96)], (190, 96)),
            arrow(2, [(210, 262), (190, 262), (190, 140), (170, 140)], (190, 200), 'locked')]
    html = legend_html(['google', 'worker', 'db', 'web', 'people', 'pure'], locked=True) + svg(1200, 360, body, 'System map')
    html += arrow_table([(1, 'Google Ads API → Ads sync', 'metrics, terms, change events', 'routes/google-ads.routes.ts:521')])
    # Add detail_panel for every box, with internal_flow + data-arch-code.
    page_css += SVG_CSS + DRILLDOWN_CSS
    page_html += DRILLDOWN_SCRIPT
    validate_drilldowns(page_html)

Layout rules (what made the approved map readable):
- Columns are deployables or layers, left to right in the direction data flows: Google + GCP | workers (Cloud Run) |
  Postgres | web app | people. Shared pure packages sit in a band along the bottom, linked by dashed olive imports.
- Each box: the real name as the title, then 2-4 lines of real routes, functions or tables (from a trace with
  file:line, never memory). 10.5px lines fit about 34 characters in a 235px box; keep lines short.
- Every arrow gets a number. Its circle sits on the arrow's longest straight segment, never on a box title or
  another circle. Orthogonal routes (H/V segments) only; when many writers feed one store, draw one shared bus.
- Kinds: 'normal' (data flows today), 'locked' (a write path that exists but is switched off: dashed red),
  'import' (code dependency: dashed olive). Name what is locked in the legend.
- Today and target are two separate maps, each with its own numbered table. Never mix them in one drawing.
- The SVG keeps its natural width inside .svgbox, which scrolls on a phone instead of shrinking text.
- After rendering, screenshot at desktop and 390px wide and zoom on every arrow label: no overlap, no label
  crossing a box, no arrow ending inside a box.
"""
import html as _html
import re
import sys
from html.parser import HTMLParser

e = _html.escape

# fill, stroke per layer. Add a layer only when a page truly has a new kind of thing; keep the legend in words.
LAYER = {
    'google': ('#eceff3', '#55606e'),   # Google and Google Cloud (APIs, Scheduler, Tasks)
    'worker': ('#f3e2d3', '#b05f2e'),   # background workers (Cloud Run)
    'db':     ('#e4ebf0', '#3f6276'),   # Postgres tables
    'web':    ('#e2ead9', '#4f6b46'),   # web app pages, routers, server actions
    'people': ('#f1e9d8', '#2e2a22'),   # people and roles
    'pure':   ('#e9e8d2', '#6b6a3f'),   # pure packages (no DB, no network)
}
LAYER_WORDS = {
    'google': 'Grey = Google and Google Cloud', 'worker': 'Orange = workers (Cloud Run)', 'db': 'Blue = Postgres tables',
    'web': 'Green = web app pages and routers', 'people': 'Cream = people', 'pure': 'Olive = pure packages',
}

SVG_CSS = ('\n.svgbox{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:#fffdf8;padding:10px;margin:12px 0}'
           '\n.svgbox svg{display:block;height:auto;max-width:none}\n')

def box(x, y, w, h, layer, title, lines=(), size=10.5, *, detail_id=None, title_lines=None):
    """A semantic architecture block. Every block opens an internal-flow/code panel."""
    if not detail_id:
        raise ValueError(f"Architecture block {title!r} needs detail_id. Add detail_panel() with its internal flow and code structure; include DRILLDOWN_CSS/DRILLDOWN_SCRIPT.")
    fill, stroke = LAYER[layer]
    headings = title_lines or [title]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>']
    for i, heading in enumerate(headings):
        out.append(f'<text x="{x+10}" y="{y+18+i*14}" font-size="12.5" font-weight="700" fill="#2e2a22">{e(heading)}</text>')
    for i, line in enumerate(lines):
        out.append(f'<text x="{x+10}" y="{y+34+14*(len(headings)-1)+i*13}" font-size="{size}" fill="#4a4336">{e(line)}</text>')
    return (f'<a class="arch-node" href="#{e(detail_id)}" data-arch-open="{e(detail_id)}" '
            f'aria-controls="{e(detail_id)}" aria-expanded="false" aria-label="Open internal flow and code: {e(title)}">'
            f'<title>Open internal flow and code: {e(title)}</title>'+ '\n'.join(out) + '</a>')

DRILLDOWN_CSS = '''
.arch-node{cursor:pointer}.arch-node>rect{transition:stroke-width .15s,filter .15s}.arch-node:hover>rect,.arch-node:focus>rect{stroke-width:2.8;filter:brightness(.97)}.arch-node:focus{outline:none}.arch-node:focus>rect{stroke:#8a4421}.arch-node:hover text:first-of-type{text-decoration:underline}
.arch-detail{border:1px solid var(--line);border-radius:12px;padding:20px;margin:16px 0;background:var(--panel,#fbf7ee);color:var(--ink,#2e2a22)}.arch-detail[hidden]{display:none}.arch-detail:focus{outline:2px solid var(--accent);outline-offset:3px}.arch-detail header{display:flex;gap:16px;flex-wrap:wrap;align-items:center;justify-content:space-between}.arch-detail h3{margin:6px 0 14px}.arch-back{font:inherit;cursor:pointer;min-height:44px;padding:8px 13px;border:1px solid var(--line);border-radius:8px;background:var(--panel2,#f1e9d8);color:var(--ink,#2e2a22)}
.arch-internals{display:flex;gap:24px;list-style:none;margin:16px 0;padding:4px 2px 12px;overflow-x:auto}.arch-internals li{position:relative;flex:1 0 150px;max-width:250px;padding:13px;border:1px solid var(--line);border-radius:9px;background:var(--panel2,#f1e9d8);font-size:13px;line-height:1.5}.arch-internals li+li:before{content:'→';position:absolute;left:-21px;top:16px;color:var(--accent);font-weight:700}.arch-internals b{display:block;color:var(--accent);font-size:11px;margin-bottom:6px}.arch-code{border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-top:16px}.arch-code pre{margin:0;padding:15px;max-height:330px;overflow:auto;background:var(--code-background,#f1e9d8);color:var(--code-foreground,#2e2a22);font-size:11px;line-height:1.6}.arch-code .code-path{padding:12px;background:var(--panel2,#f1e9d8);font-size:12px;overflow-wrap:anywhere}.arch-breadcrumb{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0;font-size:11px}.arch-breadcrumb span{padding:4px 8px;border:1px solid var(--line);border-radius:5px}.arch-breadcrumb span+span:before{content:'› ';color:var(--accent)}
.arch-detail{position:fixed;inset:0 0 auto auto;margin:0;box-sizing:border-box;width:min(760px,100%);max-width:none;max-height:none;padding:0;border:0;border-left:1px solid var(--line);border-radius:0;background:var(--panel,#fbf7ee);overflow-y:auto;overscroll-behavior:contain;box-shadow:-14px 0 40px #2e2a2226}.arch-detail::backdrop{background:#2e2a2238}.arch-detail[open]{animation:arch-enter .18s ease-out}@keyframes arch-enter{from{transform:translateX(24px);opacity:.4}to{transform:translateX(0);opacity:1}}html{scrollbar-gutter:stable}.arch-detail:focus{outline:none}.arch-detail>header{position:sticky;top:0;z-index:2;padding:18px 22px;background:var(--panel,#fbf7ee);border-bottom:1px solid var(--line);align-items:flex-start;gap:12px;flex-wrap:nowrap}.arch-detail h3{margin:0;flex:1;min-width:0;font-size:22px;overflow-wrap:anywhere}.arch-detail-content{padding:4px 22px 24px}.arch-back{flex:0 0 auto;min-width:44px;min-height:44px;font-size:22px;padding:5px 12px}.arch-detail .arch-internals{flex-direction:column;gap:22px;overflow:visible}.arch-detail .arch-internals li{flex:auto;max-width:none}.arch-detail .arch-internals li+li:before{content:'↓';left:15px;top:-23px}
@media(max-width:600px){.arch-detail{padding:14px}.arch-internals{flex-direction:column;gap:22px;overflow:visible}.arch-internals li{flex:auto;max-width:none}.arch-internals li+li:before{content:'↓';left:15px;top:-23px}.arch-back{width:100%}}@media(prefers-reduced-motion:reduce){.arch-node>rect{transition:none}.arch-detail[open]{animation:none}}
@media(max-width:600px){.arch-detail{padding:0;width:100%;border-left:0}.arch-detail>header{padding:14px 16px}.arch-detail h3{font-size:20px}.arch-detail-content{padding:4px 16px 20px}.arch-back{width:auto}}
'''

DRILLDOWN_SCRIPT = '''<script>
(()=>{const openers=new WeakMap();let active=null,overflow='';const embedded=window.self!==window.top;
function size(panel,trigger){if(embedded){panel.style.position='absolute';panel.style.top=Math.max(0,trigger.getBoundingClientRect().top+scrollY-60)+'px';panel.style.height='720px'}else{panel.style.position='fixed';panel.style.top='0';panel.style.height=innerHeight+'px'}}
function close(panel,restore=true){if(panel.open)panel.close();panel.hidden=true;document.querySelectorAll('[data-arch-open]').forEach(a=>{if(a.getAttribute('data-arch-open')===panel.id)a.setAttribute('aria-expanded','false')});if(active===panel){active=null;document.body.style.overflow=overflow}const opener=openers.get(panel);if(restore&&opener?.isConnected)opener.focus({preventScroll:true})}
document.addEventListener('click',event=>{const trigger=event.target.closest('[data-arch-open]');if(trigger){const panel=document.getElementById(trigger.getAttribute('data-arch-open'));if(!panel)return;event.preventDefault();if(active)close(active,false);openers.set(panel,trigger);trigger.setAttribute('aria-expanded','true');overflow=document.body.style.overflow;document.body.style.overflow='hidden';panel.hidden=false;size(panel,trigger);panel.showModal();panel.scrollTop=0;active=panel;return}const back=event.target.closest('[data-arch-close]');if(back){close(back.closest('.arch-detail'));return}if(event.target===active){const r=active.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)close(active)}});
document.addEventListener('cancel',event=>{if(event.target.classList.contains('arch-detail')){event.preventDefault();close(event.target)}},true);
window.addEventListener('resize',()=>{if(active)size(active,openers.get(active))});
})();
</script>'''

def internal_flow(steps, label='Internal execution flow'):
    """Small, readable sub-flow; each step is source-grounded, not an invented function."""
    return ('<ol class="arch-internals" data-arch-flow aria-label="'+e(label)+'">'+
            ''.join(f'<li><b>STEP {i+1:02}</b>{e(step)}</li>' for i,step in enumerate(steps))+'</ol>')

def detail_panel(panel_id, title, body):
    """A right-side drawer; native dialog keeps focus in it and the diagram in place."""
    return (f'<dialog id="{e(panel_id)}" class="arch-detail" hidden aria-modal="true" aria-labelledby="{e(panel_id)}-title">'
            f'<header><h3 id="{e(panel_id)}-title">{e(title)}</h3><button class="arch-back" type="button" data-arch-close aria-label="Close details" title="Close details">×</button></header><div class="arch-detail-content">{body}</div></dialog>')

def validate_drilldowns(document):
    """Fail generated HTML if an architecture block is static or a panel lacks flow/code."""
    class Check(HTMLParser):
        def __init__(self):
            super().__init__(); self.stack=[]; self.ids=set(); self.duplicates=[]; self.links=[]; self.panels={}; self.static=0
        def handle_starttag(self, tag, attrs):
            a=dict(attrs)
            if a.get('id'):
                if a['id'] in self.ids:self.duplicates.append(a['id'])
                self.ids.add(a['id'])
            if 'data-arch-open' in a:self.links.append(a['data-arch-open'])
            if 'arch-detail' in a.get('class','').split():self.panels[a.get('id')]={'flow':False,'code':False,'drawer':tag=='dialog'}
            for _,parent in self.stack:
                if parent.get('id') in self.panels:
                    if 'data-arch-flow' in a:self.panels[parent['id']]['flow']=True
                    if 'data-arch-code' in a:self.panels[parent['id']]['code']=True
            if tag=='rect' and a.get('rx')=='8' and a.get('fill') in {v[0] for v in LAYER.values()}:
                if not any('data-arch-open' in p for _,p in self.stack):self.static+=1
            if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr','path','rect','circle','line','polyline','polygon','use'}:self.stack.append((tag,a))
        def handle_endtag(self, tag):
            for i in range(len(self.stack)-1,-1,-1):
                if self.stack[i][0]==tag:del self.stack[i:];break
    c=Check(); c.feed(document)
    missing=[x for x in c.links if x not in c.panels]
    incomplete=[x for x in set(c.links) if x in c.panels and not all(c.panels[x].values())]
    if c.static or missing or incomplete or c.duplicates:
        raise ValueError(f'Architecture drilldown failed: static blocks={c.static}; missing panels={missing}; panels need internal_flow + data-arch-code + native drawer={incomplete}; duplicate ids={c.duplicates}. Make every semantic block open a real flow/code panel.')
    return {'clickable_blocks':len(c.links),'detail_panels':len(c.panels)}

def frame(x, y, w, h, label):
    """A swimlane: one deployable or layer."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="#c9bda4" stroke-dasharray="5 4"/>'
            f'<text x="{x+10}" y="{y+16}" font-size="11" font-weight="800" letter-spacing=".08em" fill="#6f6656">{e(label.upper())}</text>')

def arrow(n, pts, lbl, kind='normal'):
    """n: the number in the circle; pts: the route as (x, y) points; lbl: the circle's centre."""
    color = {'normal': '#6f6656', 'locked': '#a33c2f', 'import': '#6b6a3f'}[kind]
    dash = ' stroke-dasharray="6 4"' if kind in ('locked', 'import') else ''
    marker = {'normal': 'url(#ah)', 'locked': 'url(#ahr)', 'import': 'url(#aho)'}[kind]
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    lx, ly = lbl
    ring = '#a33c2f' if kind == 'locked' else '#b05f2e'
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"{dash} marker-end="{marker}"/>'
            f'<circle cx="{lx}" cy="{ly}" r="9" fill="#fbf7ee" stroke="{ring}" stroke-width="1.4"/>'
            f'<text x="{lx}" y="{ly+3.5}" font-size="10" font-weight="800" text-anchor="middle" fill="{ring}">{n}</text>')

def bus(d):
    """A shared line without an arrowhead, e.g. 'M445,190 H490 M445,340 H490 M490,190 V340'."""
    return f'<path d="{d}" fill="none" stroke="#6f6656" stroke-width="1.6"/>'

DEFS = '''<defs>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6f6656"/></marker>
<marker id="ahr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#a33c2f"/></marker>
<marker id="aho" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6b6a3f"/></marker>
</defs>'''

def svg(w, h, body, label):
    """Wrap the drawing. Two maps on one page reuse the same marker ids; that is fine because the markers are identical."""
    if not isinstance(body, str):
        body = '\n'.join(body)
    return (f'<div class="svgbox"><svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{e(label)}" '
            f'font-family="Avenir Next, Segoe UI, system-ui, sans-serif">{DEFS}{body}</svg></div>')

def legend_html(layers, locked=False, imports=False):
    spans = [LAYER_WORDS[k] for k in layers]
    if locked:
        spans.append('Dashed red = write path, locked today')
    if imports:
        spans.append('Dashed olive = code import')
    return '<div class="flow-legend">' + ''.join(f'<span>{e(s)}</span>' for s in spans) + '</div>'

def code_refs(s):
    """'a.ts:12; b.ts:40' → each ref in <code>."""
    return '; '.join(f'<code>{e(p.strip())}</code>' for p in s.split(';') if p.strip())

def arrow_table(rows, summary='Every numbered arrow: what travels and where it is in the code'):
    """rows: (n, 'From → to', 'what travels', 'path:line; path:line'). Goes right under its map."""
    body = ''.join(f'<tr><td class="num">{n}</td><td>{e(ft)}</td><td>{e(what)}</td><td>{code_refs(code)}</td></tr>' for n, ft, what, code in rows)
    return (f'<details><summary>{e(summary)} ({len(rows)})</summary><div><div class="tablebox"><table>'
            f'<thead><tr><th>#</th><th>From → to</th><th>What happens</th><th>Code</th></tr></thead><tbody>{body}</tbody></table></div></div></details>')

def template_style(template_text):
    """The template's CSS. Anchored at line start: the template's own comments mention <style> and <script>."""
    return re.search(r'^<style>\n(.*?)^</style>', template_text, re.S | re.M).group(1)

def template_script(template_text):
    return re.search(r'^<script>\n.*?^</script>', template_text, re.S | re.M).group(0)


# ---------------------------------------------------------------------------------------------
# stack_map: the same approved map, laid out for you from a small spec. This is the default way
# to draw one. No coordinates: lanes become columns, boxes stack inside them, arrows are routed
# through the gaps between columns, and every box opens a drawer.
#
#   python3 ~/.claude/skills/html/arch_diagram.py example > map.json     # start from this
#   python3 ~/.claude/skills/html/arch_diagram.py build map.json         # prints the HTML to paste
#   python3 ~/.claude/skills/html/arch_diagram.py build map.json --page /tmp/map.html   # to look at it
# ---------------------------------------------------------------------------------------------
import json as _json
import textwrap as _tw

EXAMPLE_SPEC = {
    "label": "How a Google Ads sync reaches the dashboard (today)",
    "lanes": [
        {"name": "Google + GCP", "layer": "google", "boxes": [
            {"id": "scheduler", "title": "Cloud Scheduler", "lines": ["ads-sync, every 6 h"],
             "what": "Starts the sync on a timer. It carries no data, only the trigger.",
             "steps": ["Timer fires", "POST to the worker with the cron key", "Retries on a 5xx answer"],
             "code": "tooling/scripts/release-plan.mjs:120"},
            {"id": "ads-api", "title": "Google Ads API", "lines": ["read by the sync", "written by the executor"],
             "what": "Google's side. Reach reads campaigns and metrics from it.",
             "steps": ["Sync asks for changes since the last run", "API returns rows page by page"],
             "code": "packages/worker/google-ads/src/client.ts:44"}]},
        {"name": "Workers (Cloud Run)", "layer": "worker", "boxes": [
            {"id": "sync", "title": "Ads sync", "lines": ["/sync-google-ads", "one account per task"],
             "what": "Pulls each account's data and stores it. A dead token marks the connection and stops.",
             "steps": ["Load the connection and its token", "Fetch metrics, terms and change events",
                       "Upsert rows", "Publish 'sync finished'"],
             "code": "services/workers/src/routes/google-ads.routes.ts:521"}]},
        {"name": "Postgres", "layer": "db", "boxes": [
            {"id": "mirror", "title": "Ads mirror", "lines": ["google_ads_* tables"],
             "what": "The stored copy of Google's data that every page reads.",
             "steps": ["Rows are keyed by account and day", "A re-run overwrites the same keys"],
             "code": "packages/db/src/schema/ads.ts:12"}]},
        {"name": "Web app", "layer": "web", "boxes": [
            {"id": "page", "title": "Ads dashboard", "lines": ["/ads", "ads.overview router"],
             "what": "What the user sees. It reads the mirror, never Google.",
             "steps": ["Router checks the user's scope", "Reads the mirror", "Renders the numbers with their age"],
             "code": "apps/locus-web/app/ads/page.tsx:30"}]},
    ],
    "arrows": [
        {"from": "scheduler", "to": "sync", "what": "the trigger", "code": "services/workers/src/routes/google-ads.routes.ts:500"},
        {"from": "sync", "to": "ads-api", "what": "asks for changed rows", "code": "packages/worker/google-ads/src/client.ts:60"},
        {"from": "sync", "to": "mirror", "what": "metrics, terms, change events", "code": "packages/worker/google-ads/src/store.ts:88"},
        {"from": "mirror", "to": "page", "what": "rows for the signed-in scope", "code": "apps/locus-web/lib/trpc/routers/ads.ts:41"},
        {"from": "page", "to": "ads-api", "what": "apply a change (locked today)", "kind": "locked", "code": "services/workers/src/routes/executor.routes.ts:77"},
    ],
}

_COL_W, _GUT, _PAD, _HEAD, _GAP, _MARGIN = 250, 70, 10, 28, 26, 46


def _spec_error(msg):
    raise ValueError('stack_map spec: ' + msg + ' Run `arch_diagram.py example` to see the expected shape.')


def stack_map(spec):
    """Lay out and draw one map from a spec (see EXAMPLE_SPEC). Returns the HTML to paste into a page:
    legend, the clickable SVG, the arrow table, one drawer per box, and the CSS and script they need."""
    lanes = spec.get('lanes') or _spec_error('needs "lanes": a list of columns, in the order data flows.')
    boxes, order = {}, []
    for ci, lane in enumerate(lanes):
        layer = lane.get('layer', 'web')
        if layer not in LAYER:
            _spec_error(f'lane {lane.get("name")!r} has layer {layer!r}; use one of {sorted(LAYER)}.')
        for ri, b in enumerate(lane.get('boxes') or _spec_error(f'lane {lane.get("name")!r} has no "boxes".')):
            for key in ('id', 'title', 'what', 'steps', 'code'):
                if not b.get(key):
                    _spec_error(f'box {b.get("id") or b.get("title")!r} is missing "{key}". Every box is clickable, so it needs '
                                '"what" (one or two plain sentences), "steps" (what happens inside, in order) and "code" (path:line, from a trace).')
            if b['id'] in boxes:
                _spec_error(f'box id {b["id"]!r} is used twice.')
            title_lines = _tw.wrap(b['title'], 27) or [b['title']]
            lines = [w for line in b.get('lines', []) for w in (_tw.wrap(line, 38) or [''])]
            h = max(58, 30 + 14 * (len(title_lines) - 1) + 13 * len(lines) + 12)
            boxes[b['id']] = dict(b, col=ci, row=ri, layer=b.get('layer', layer), title_lines=title_lines, wrapped=lines, h=h)
            order.append(b['id'])
    arrows = spec.get('arrows', [])
    for a in arrows:
        for end in ('from', 'to'):
            if a.get(end) not in boxes:
                _spec_error(f'arrow {a!r} points at {a.get(end)!r}, which is not a box id.')
        if not a.get('what'):
            _spec_error(f'arrow {a.get("from")} -> {a.get("to")} needs "what": what travels along it.')
    long_n = sum(1 for a in arrows if abs(boxes[a['from']]['col'] - boxes[a['to']]['col']) > 1)
    top = 34 + 10 * long_n
    col_x = lambda c: _MARGIN + c * (_COL_W + _GUT)
    col_h = {}
    for bid in order:
        b = boxes[bid]
        y = top + _HEAD + col_h.get(b['col'], 0)
        b.update(x=col_x(b['col']) + _PAD, y=y, w=_COL_W - 2 * _PAD)
        col_h[b['col']] = col_h.get(b['col'], 0) + b['h'] + _GAP
    frame_h = _HEAD + max(col_h.values()) - _GAP + _PAD
    width = 2 * _MARGIN + len(lanes) * _COL_W + (len(lanes) - 1) * _GUT
    height = top + frame_h + 16

    # which side of each box every arrow leaves from and arrives at
    plan = []
    for n, a in enumerate(arrows, 1):
        s, t = boxes[a['from']], boxes[a['to']]
        if s['col'] == t['col']:
            if abs(s['row'] - t['row']) == 1:
                sides = ('B', 'T') if t['row'] > s['row'] else ('T', 'B')
            else:
                sides = ('R', 'R')
        else:
            sides = ('R', 'L') if t['col'] > s['col'] else ('L', 'R')
        plan.append((n, a, s, t, sides))
    ports = {}
    for n, a, s, t, (ss, ts) in plan:
        ports.setdefault((s['id'], ss), []).append((n, 'from'))
        ports.setdefault((t['id'], ts), []).append((n, 'to'))

    def port(b, side, n, end):
        group = ports[(b['id'], side)]
        k = group.index((n, end)) + 1
        frac = k / (len(group) + 1)
        if side in 'LR':
            return (b['x'] if side == 'L' else b['x'] + b['w'], round(b['y'] + b['h'] * frac))
        return (round(b['x'] + b['w'] * frac), b['y'] if side == 'T' else b['y'] + b['h'])

    gutter_used, chan_used, circles, drawn = {}, [0], [], []

    def gutter_x(g):
        """g is the gap to the right of column g; -1 is the left margin."""
        k = gutter_used.get(g, 0)
        gutter_used[g] = k + 1
        left = col_x(g) + _COL_W if g >= 0 else 0
        span = _GUT if 0 <= g < len(lanes) - 1 else _MARGIN
        return left + 14 + (k * 11) % max(11, span - 26)

    def place_circle(pts):
        segs = sorted(zip(pts, pts[1:]), key=lambda sg: -(abs(sg[0][0] - sg[1][0]) + abs(sg[0][1] - sg[1][1])))
        for (x1, y1), (x2, y2) in segs:
            for f in (0.5, 0.3, 0.7, 0.15, 0.85):
                c = (round(x1 + (x2 - x1) * f), round(y1 + (y2 - y1) * f))
                if all(abs(c[0] - o[0]) + abs(c[1] - o[1]) > 22 for o in circles):
                    circles.append(c)
                    return c
        c = (round((pts[0][0] + pts[1][0]) / 2), round((pts[0][1] + pts[1][1]) / 2))
        circles.append(c)
        return c

    for n, a, s, t, (ss, ts) in plan:
        p1, p2 = port(s, ss, n, 'from'), port(t, ts, n, 'to')
        if ss in 'TB':
            pts = [p1, (p1[0], p2[1])] if p1[0] == p2[0] else [p1, (p1[0], (p1[1] + p2[1]) // 2), (p2[0], (p1[1] + p2[1]) // 2), p2]
        elif s['col'] == t['col']:
            gx = gutter_x(s['col'])
            pts = [p1, (gx, p1[1]), (gx, p2[1]), p2]
        elif abs(s['col'] - t['col']) == 1:
            gx = gutter_x(min(s['col'], t['col']))
            pts = [p1, (gx, p1[1]), (gx, p2[1]), p2] if p1[1] != p2[1] else [p1, p2]
        else:
            right = t['col'] > s['col']
            g1 = gutter_x(s['col'] if right else s['col'] - 1)
            g2 = gutter_x(t['col'] - 1 if right else t['col'])
            cy = top - 12 - 10 * chan_used[0]
            chan_used[0] += 1
            pts = [p1, (g1, p1[1]), (g1, cy), (g2, cy), (g2, p2[1]), p2]
        drawn.append(arrow(n, pts, place_circle(pts), a.get('kind', 'normal')))

    body = [frame(col_x(c), top, _COL_W, frame_h, lane['name']) for c, lane in enumerate(lanes)]
    body += [box(b['x'], b['y'], b['w'], b['h'], b['layer'], b['title'], b['wrapped'], detail_id='arch-' + b['id'], title_lines=b['title_lines'])
             for b in (boxes[i] for i in order)]
    body += drawn
    kinds = {a.get('kind', 'normal') for a in arrows}
    layers = [k for k in LAYER if any(b['layer'] == k for b in boxes.values())]
    panels = []
    for bid in order:
        b = boxes[bid]
        ins = [f'{boxes[a["from"]]["title"]}: {a["what"]}' for a in arrows if a['to'] == bid]
        outs = [f'{boxes[a["to"]]["title"]}: {a["what"]}' for a in arrows if a['from'] == bid]
        io = ''.join(f'<p><b>{lbl}</b> {e("; ".join(v))}</p>' for lbl, v in (('Comes in from', ins), ('Goes out to', outs)) if v)
        panels.append(detail_panel('arch-' + bid, b['title'],
                                   f'<p>{e(b["what"])}</p>' + internal_flow(b['steps'], 'What happens inside ' + b['title']) + io +
                                   f'<p data-arch-code><b>Code</b> {code_refs(b["code"])}</p>' + b.get('more_html', '')))
    rows = [(n, f'{s["title"]} → {t["title"]}', a['what'], a.get('code', '')) for n, a, s, t, _ in plan]
    script = DRILLDOWN_SCRIPT.replace('(()=>{', '(()=>{if(window.__archDrill)return;window.__archDrill=true;', 1)
    out = ('<style>' + SVG_CSS + DRILLDOWN_CSS + '</style>' +
           '<p class="flow-title">' + e(spec.get('label', 'System map')) + ' <span style="font-weight:400">· click any box to see what it does inside</span></p>' +
           legend_html(layers, locked='locked' in kinds, imports='import' in kinds) +
           svg(width, height, body, spec.get('label', 'System map')) +
           (arrow_table(rows) if rows else '') + ''.join(panels) + script)
    validate_drilldowns(out)
    return out


def _cli(argv):
    import pathlib
    if len(argv) >= 1 and argv[0] == 'example':
        print(_json.dumps(EXAMPLE_SPEC, indent=2))
        return 0
    if len(argv) >= 2 and argv[0] == 'build':
        specs = _json.loads(pathlib.Path(argv[1]).read_text())
        fragment = '\n'.join(stack_map(sp) for sp in (specs if isinstance(specs, list) else [specs]))
        if '--page' in argv:
            target = pathlib.Path(argv[argv.index('--page') + 1])
            tpl = (pathlib.Path(__file__).parent / 'template.html').read_text()
            target.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                              '<title>Map check</title><style>' + template_style(tpl) + '</style></head><body><main style="max-width:1280px;margin:24px auto;padding:0 20px">'
                              + fragment + '</main></body></html>')
            print(target)
        else:
            print(fragment)
        return 0
    print(__doc__.split('\n')[0] + '\n\nUsage:\n  arch_diagram.py example > map.json\n  arch_diagram.py build map.json [--page out.html]\n'
          'A JSON list of specs builds several maps (today, then target) in one go.', file=sys.stderr)
    return 2


if __name__ == '__main__':
    import sys
    sys.exit(_cli(sys.argv[1:]))
