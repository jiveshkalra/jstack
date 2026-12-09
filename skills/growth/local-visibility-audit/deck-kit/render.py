"""The deck's design system: one CSS string and render(), which writes the slides build.py collected.

Look: cream paper, burgundy (#4a0e1a) and ink, status green/amber/red, Fraunces serif numbers, Inter text,
1920x1080 slides that print one per page (@page). Every component a part uses is a CSS class here: dot grids
(.dotgrid, .dg-row), rank heatmaps (.mr-t), paired bars (.rb), bar lists (.hb, .pb), evidence columns (.ev-grid),
proof chains (.ch), tables (.grid-t, .sw-t, .mk-t, .fx-t), the cover, contents (.toc), dividers (.sec-*) and the
plan components (.rc recap, .ph-grid phases). Add CSS for a new deck as a new `CSS += r"..."` block (triple-quoted) at the end
with class names prefixed per deck; never edit a shared rule another part depends on.
"""

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap');
:root{
  --burg:#4a0e1a; --burg-d:#2c0710; --burg-l:#7a2335; --rose:#c98b93;
  --paper:#f6f1ea; --paper-2:#eee6db; --ink:#1f1416; --ink-2:#5b4a4d; --ink-3:#8f7f81;
  --line:#ddd2c4; --bad:#b8402e; --warn:#c48a2c; --good:#3d7357; --brand-red:#da212a;
  --serif:'Fraunces',Georgia,serif; --sans:'Inter',system-ui,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#1a1012}
body{font-family:var(--sans);color:var(--ink);-webkit-font-smoothing:antialiased}
.slide{width:1920px;height:1080px;position:relative;overflow:hidden;margin:40px auto;
  background:var(--paper);padding:96px 120px 110px;page-break-after:always;break-after:page}
@page{size:1920px 1080px;margin:0}
@media print{html,body{background:none}.slide{margin:0}}
.kicker{font:600 22px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--burg-l)}
.title{font:400 64px/1.1 var(--serif);letter-spacing:-.01em;margin:22px 0 56px;max-width:1500px;color:var(--ink)}
.pl-row{display:grid;grid-template-columns:96px 1fr;gap:20px;padding:16px 0;border-bottom:1px solid var(--rule,#d9cfc3)}.pl-n{font:400 64px/1 var(--serif)}.pl-n.bad{color:var(--bad)}.pl-n.warn{color:var(--warn)}.pl-n.good{color:var(--good)}.pl-row b{font:500 24px/1.3 var(--sans);color:var(--ink)}.pl-row p{margin:6px 0 0;font:400 18px/1.45 var(--sans);color:var(--ink-2)}.dotgrid{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px;max-width:760px}.dotgrid i{width:18px;height:18px;border-radius:50%}.dotgrid .bad{background:var(--bad)}.dotgrid .warn{background:var(--warn)}.dotgrid .good{background:var(--good)}.pl-ev{display:flex;flex-direction:column;gap:18px}.pl-ev figure{margin:0}.pl-ev figcaption{font:400 17px/1.35 var(--sans);color:var(--ink-2);margin-top:6px}.pl-ev figcaption b{display:block;color:var(--ink);font-weight:600}.ch{display:grid;grid-template-columns:1.5fr 40px 1fr;align-items:start;gap:10px}.ch figure{margin:0}.ch img{width:100%;border:1px solid #d9cfc3;border-radius:8px;background:#fff}.ch-arrow{font:400 40px/1 var(--serif);color:var(--burg);align-self:center;text-align:center}.ch figcaption{font:400 17px/1.4 var(--sans);color:var(--ink-2);margin-top:10px}.ch figcaption i{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--burg);color:#fff;font:600 13px var(--sans);font-style:normal;margin-right:8px}.c-8-4{grid-template-columns:8fr 4fr}.mb-t td.mb-miss{font:400 16px/1.3 var(--sans);color:var(--ink-2);text-align:center}.mr-t td.city small,.mr-t th small{display:block;font:400 14px var(--sans);color:var(--ink-3)}.tk-side p{font:400 21px/1.45 var(--sans);color:var(--ink);margin:0 0 18px;padding-bottom:18px;border-bottom:1px solid #d9cfc3}.mr-key .ink{color:var(--ink);font-weight:600}.mr-t.mr-tight td{padding:6px 8px!important}.mr-t.mr-tight td.mr{font-size:30px!important}.mr-t.mr-tight td.city{font-size:23px!important}.cb{display:flex;flex-direction:column;gap:18px;margin-top:24px}.cb-row{display:grid;grid-template-columns:260px auto 60px;align-items:center;gap:18px}.cb-n{font:500 24px var(--sans);color:var(--ink)}.cb-bar{height:30px;background:#c9bcae;border-radius:3px}.cb-bar.cb-us{background:var(--burg)}.cb-row b{font:400 30px var(--serif);color:var(--ink)}.cm-cap{font:400 19px/1.4 var(--sans);color:var(--ink);margin:10px 0 0}.cm-t td{padding:9px 10px!important;vertical-align:middle}.cm-t td.city{font-size:22px!important;line-height:1.25}.cm-t td.city small{font-size:14px}.cm-top{font:400 19px/1.3 var(--sans);color:var(--ink-2);text-align:center}.cm-sc{font:600 19px var(--sans);text-align:center;white-space:nowrap}.cm-sc.bad{color:var(--bad)}.cm-sc.good{color:var(--good)}img.cm-side{width:100%;height:520px;object-fit:cover;object-position:top;border:1px solid #d9cfc3;border-radius:8px}.lk{color:inherit;text-decoration:underline;text-decoration-color:rgba(90,20,30,.35);text-underline-offset:4px}.proof{position:absolute;left:120px;bottom:86px;font:500 17px/1.4 var(--sans);color:var(--ink-3);max-width:1500px}.proof span{font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:13px;color:var(--burg);margin-right:14px}.proof a{color:var(--burg);text-decoration:underline;text-underline-offset:3px}.source{position:absolute;left:120px;bottom:48px;font:400 17px/1.3 var(--sans);color:var(--ink-3);max-width:1300px}
.pnum{position:absolute;right:120px;bottom:44px;font:500 18px var(--sans);color:var(--ink-3);display:flex;gap:16px;align-items:center}
.pnum .lockup{--h:22px;color:var(--burg)}
/* lockup */
.lockup{display:inline-flex;align-items:center;gap:calc(var(--h)*.28);height:var(--h)}
.lockup svg{height:calc(var(--h)*1.15);width:auto}
.lockup .wm{font:500 calc(var(--h)*.82)/1 var(--sans);letter-spacing:-.02em}
.lockup .wm em{font-style:normal;font-weight:400;opacity:.7;margin-left:.28em}
/* cover */
.cover,.section{background:radial-gradient(1200px 800px at 80% 20%,#5d1424 0%,var(--burg) 45%,var(--burg-d) 100%);color:#fff}
.grid{position:absolute;inset:0;width:100%;height:100%}
.cover-logos{position:absolute;left:120px;top:110px;display:flex;align-items:center;gap:44px;color:#fff}
.cover-logos .x{font:300 54px var(--serif);opacity:.6}
.cover-title{position:absolute;left:120px;bottom:210px}
.eyebrow{font:600 22px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--rose);margin-bottom:34px}
.cover h1{font:300 96px/1.04 var(--serif);letter-spacing:-.02em}
.cover-foot{position:absolute;left:120px;bottom:90px;font:400 20px var(--sans);color:rgba(255,255,255,.55)}
/* section */
.sec-num{position:absolute;left:120px;top:300px;font:300 180px/1 var(--serif);color:var(--rose);opacity:.9}
.sec-title{position:absolute;left:120px;top:520px;font:400 104px/1 var(--serif);letter-spacing:-.02em}
.sec-line{position:absolute;left:124px;top:660px;font:400 32px var(--sans);color:rgba(255,255,255,.7)}
.sec-mark{position:absolute;right:120px;bottom:90px;color:rgba(255,255,255,.8)}
/* toc */
.toc{list-style:none;columns:1;margin-top:10px}
.toc li{display:grid;grid-template-columns:110px 520px 1fr;align-items:baseline;padding:22px 0;border-top:1px solid var(--line)}
.toc li:last-child{border-bottom:1px solid var(--line)}
.toc .n{font:300 44px var(--serif);color:var(--burg-l)}
.toc .t{font:500 38px var(--serif)}
.toc .d{font:400 26px var(--sans);color:var(--ink-2)}
/* layout */
.cols{display:grid;gap:64px;align-items:start}
.c-5-7{grid-template-columns:5fr 7fr}.c-6-6{grid-template-columns:1fr 1fr}.c-7-5{grid-template-columns:7fr 5fr}.c-4-8{grid-template-columns:4fr 8fr}
.panel{background:#fff;border:1px solid var(--line);border-radius:18px;padding:36px 40px}
.panel-h{font:600 22px var(--sans);margin-bottom:26px}.panel-h em{font-style:normal;font-weight:400;color:var(--ink-3)}
.stat-stack{display:flex;flex-direction:column;gap:40px}
.stat b{display:block;font:400 112px/1 var(--serif);color:var(--burg);letter-spacing:-.02em}
.stat span{display:block;font:400 26px/1.3 var(--sans);color:var(--ink-2);margin-top:10px}
.big b{font-size:150px}
.hb{display:grid;grid-template-columns:230px 1fr 70px;align-items:center;gap:20px;margin:15px 0}
.hb-l{font:500 22px var(--sans)}.hb-v{font:500 22px var(--sans);text-align:right;color:var(--ink-2)}
.hb-t{height:26px;background:var(--paper-2);border-radius:6px;overflow:hidden}
.hb-t i{display:block;height:100%;background:var(--burg);border-radius:6px}
.m-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.m-box{background:#fff;border:1px solid var(--line);border-radius:18px;padding:34px 34px 38px;min-height:220px}
.m-box b{display:block;font:400 84px/1 var(--serif);color:var(--burg)}
.m-box span{display:block;font:400 24px/1.3 var(--sans);color:var(--ink-2);margin-top:16px}
.m-note{margin-top:40px;font:400 24px var(--sans);color:var(--ink-2)}
.shot{display:block;max-width:100%;border-radius:14px;border:1px solid var(--line);box-shadow:0 18px 50px rgba(44,7,16,.12)}
.missing{padding:40px;background:#fde;color:#900;font:600 20px monospace}
.cap{font:500 20px var(--sans);color:var(--ink-2);margin-top:14px}
.tag{display:inline-block;font:600 17px var(--sans);padding:6px 12px;border-radius:999px;letter-spacing:.02em}
.tag.bad{background:#f6dcd6;color:var(--bad)}.tag.warn{background:#f5e6cc;color:#8a5a12}.tag.good{background:#d8e9de;color:var(--good)}
.dark{background:var(--burg-d);color:#fff}.dark .title{color:#fff}.dark .kicker{color:var(--rose)}.dark .source,.dark .pnum{color:rgba(255,255,255,.5)}.dark .pnum .lockup{color:#fff}
"""


def render(slides, path, title, footer_mark):
    """slides: dicts from build.slide(); title: the browser tab title; footer_mark(): the small Locus lockup
    printed with the page number on every slide except cover and dividers."""
    parts = []
    n = 0
    for s in slides:
        n += 1
        inner = ""
        if s["kicker"]:
            inner += f'<div class="kicker">{s["kicker"]}</div>'
        if s["title"]:
            inner += f'<h2 class="title">{s["title"]}</h2>'
        inner += s["body"]
        if s.get("links"):
            inner += f'<div class="proof"><span>Check it yourself</span>{s["links"]}</div>'
        if s["source"]:
            inner += f'<div class="source">{"" if s["source"].startswith("*") else "Source: "}{s["source"]}</div>'
        if s["cls"] not in ("cover", "section"):
            inner += f'<div class="pnum">{footer_mark()}<span>{n:02d}</span></div>'
        parts.append(f'<section class="slide {s["cls"]}">{inner}</section>')
    doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
           f'<title>{title}</title>'
           f'<style>{CSS}</style></head><body>{"".join(parts)}</body></html>')
    open(path, "w").write(doc)
    return n
CSS += r"""
.quote{margin-top:70px;font:300 46px/1.25 var(--serif);color:var(--burg);max-width:1400px;border-left:4px solid var(--burg);padding-left:40px}
.quote cite{display:block;font:500 22px var(--sans);font-style:normal;color:var(--ink-2);margin-top:20px}
.funnel{display:flex;flex-direction:column;gap:34px;margin-top:10px}
.fn{display:grid;grid-template-columns:260px 1fr 480px;align-items:center;gap:40px}
.fn-n{font:400 84px/1 var(--serif);color:var(--burg);text-align:right}
.fn-b{height:64px;background:var(--paper-2);border-radius:10px;overflow:hidden}
.fn-b i{display:block;height:100%;background:linear-gradient(90deg,var(--burg),var(--burg-l));border-radius:10px}
.fn-l{font:500 26px/1.3 var(--sans)}.fn-l em{display:block;font-style:normal;font-weight:400;font-size:19px;color:var(--ink-3);margin-top:4px}
.callout{margin-top:56px;background:#fff;border:1px solid var(--line);border-left:6px solid var(--brand-red);border-radius:14px;padding:28px 36px;font:400 26px/1.4 var(--sans);max-width:1500px}
"""
CSS += r"""
.ai-cols{align-items:stretch}
.ask{display:inline-flex;align-items:center;gap:18px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:22px 34px;font:500 30px var(--sans);box-shadow:0 10px 30px rgba(44,7,16,.08)}
.ask:before{content:"";width:22px;height:22px;border-radius:50%;border:3px solid var(--burg-l)}
.ai-mid{display:grid;grid-template-columns:300px 1fr;margin-top:30px;align-items:center}
.feeds{display:flex;flex-direction:column;gap:22px}
.feed{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.feed b{display:block;font:600 22px var(--sans)}.feed span{font:400 18px var(--sans);color:var(--ink-2)}
.ai-flow{width:100%;height:auto}
.chips{display:flex;flex-wrap:wrap;gap:14px}
.chip{font:500 24px var(--sans);padding:14px 22px;border-radius:999px;background:var(--paper);border:1px solid var(--line)}
.locus-line{margin-top:48px;padding-top:30px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:14px;color:var(--burg)}
.locus-line span:last-child{font:400 26px/1.35 var(--sans);color:var(--ink)}
.loop-cols{align-items:center}.loop{width:100%;height:auto;margin-top:-60px}
.steps{list-style:none;display:flex;flex-direction:column;gap:34px}
.steps b{display:block;font:500 34px var(--serif);color:var(--burg)}
.steps span{display:block;font:400 24px/1.4 var(--sans);color:var(--ink-2);margin-top:6px}
.close{position:absolute;left:120px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:60px}
.cover-logos.static{position:static}
.close h1{font:300 104px/1.04 var(--serif);letter-spacing:-.02em}
.close-url{font:500 28px var(--sans);color:var(--rose)}
"""
CSS += r"""
.grid-t{width:100%;border-collapse:separate;border-spacing:0 8px;font:500 22px var(--sans)}
.grid-t th{font:600 18px var(--sans);color:var(--ink-3);text-align:center;padding:0 10px 6px;letter-spacing:.02em}
.grid-t th:first-child{text-align:left}
.grid-t td{background:#fff;padding:13px 14px;text-align:center;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.grid-t td:first-child{border-left:1px solid var(--line);border-radius:12px 0 0 12px;text-align:left}
.grid-t td:last-child{border-right:1px solid var(--line);border-radius:0 12px 12px 0}
.grid-t td.city{font:600 23px var(--sans)}.grid-t td.city em{font-style:normal;font-weight:400;font-size:17px;color:var(--ink-3);margin-left:8px}
.grid-t td.num{font:400 34px var(--serif);color:var(--ink-2)}.grid-t td.som{color:var(--burg)}
.rk{display:inline-block;min-width:120px;padding:7px 14px;border-radius:8px;font:600 20px var(--sans)}
.r-top{background:#d8e9de;color:var(--good)}.r-mid{background:#f5e6cc;color:#8a5a12}.r-low{background:#f6dcd6;color:var(--bad)}
.r-none{background:var(--burg);color:#fff}
.legend{display:flex;gap:18px;align-items:center;margin-top:22px;font:400 19px var(--sans);color:var(--ink-2)}
.legend .rk{min-width:0;font-size:16px;padding:5px 10px}
.nm-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:34px 38px;border-top:8px solid var(--good)}
.nm-card.bad{border-top-color:var(--brand-red)}
.nm-h{font:500 44px var(--serif)}.nm-s{font:400 22px/1.4 var(--sans);color:var(--ink-2);margin:10px 0 22px}
.nm-card ul{list-style:none;display:flex;flex-direction:column;gap:14px}
.nm-card li{padding:14px 18px;background:var(--paper);border-radius:10px}
.nm-card li b{display:block;font:600 21px var(--sans)}.nm-card li span{font:400 18px var(--sans);color:var(--ink-3)}
.others{margin-top:30px;font:400 22px var(--sans);color:var(--ink-2);display:flex;gap:28px;flex-wrap:wrap}
.others b{color:var(--ink)}
.sq-h{font:600 20px var(--sans);color:var(--ink-3);margin-bottom:14px}
.sq-row{display:grid;grid-template-columns:170px 1fr;align-items:center;margin:9px 0}
.sq-row span{font:600 22px var(--sans)}.sq-row div{display:flex;gap:9px}
.sq{display:inline-block;width:56px;height:56px;border-radius:8px}
.sq.jd{background:#2f5fa7}.sq.dir{background:#8fb0dc}.sq.rival{background:#c4b9ad}.sq.som{background:var(--brand-red)}.sq.other{background:#e7dfd4}
.sq-leg .sq{width:22px;height:22px;border-radius:5px;margin-left:12px}
"""
CSS += r"""
.grid-t.tight td{padding:9px 14px}.grid-t.tight{border-spacing:0 6px}
.others{font-size:20px;gap:22px}
"""
CSS += r"""
.su-grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:36px}
.su-card{display:flex;flex-direction:column;gap:20px}
.su-shot{height:470px;width:100%;object-fit:cover;object-position:top}
.su-empty{height:470px;border:3px dashed var(--line);border-radius:14px;display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(45deg,transparent 0 22px,rgba(74,14,26,.04) 22px 44px)}
.su-empty span{font:400 40px var(--serif);color:var(--ink-3)}
.su-l b{display:block;font:500 34px var(--serif)}.su-l span{font:400 22px var(--sans);color:var(--ink-2)}
.ps-row{display:grid;grid-template-columns:330px 1fr 60px 110px;gap:18px;align-items:center;padding:11px 0;border-bottom:1px solid var(--paper-2)}
.ps-row:last-child{border-bottom:0}
.ps-head span{font:600 17px var(--sans);color:var(--ink-3)}
.ps-n{font:500 21px var(--sans)}.ps-row.store .ps-n{color:var(--ink)}.ps-row.brand .ps-n{color:var(--ink-2)}
.ps-t{height:22px;background:var(--paper-2);border-radius:6px;overflow:hidden}.ps-t i{display:block;height:100%;border-radius:6px}
.ps-v{font:500 30px var(--serif);text-align:right}.ps-l{font:500 20px var(--sans);color:var(--ink-2);text-align:right}
.ck-grid{display:grid;grid-template-columns:1fr 1fr;gap:30px}
.ck{background:#fff;border:1px solid var(--line);border-radius:18px;padding:40px 44px;border-left:10px solid var(--bad)}
.ck.warn{border-left-color:var(--warn)}.ck.good{border-left-color:var(--good)}
.ck b{display:block;font:400 80px/1 var(--serif);color:var(--ink)}.ck span{display:block;font:400 26px/1.35 var(--sans);color:var(--ink-2);margin-top:16px}
"""
CSS += r"""
.nap-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.nap-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:34px 36px}
.nap-h{font:500 32px var(--serif);color:var(--burg);margin-bottom:22px}
.nap-f{padding:16px 0;border-top:1px solid var(--paper-2)}
.nap-f span{display:block;font:600 16px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3)}
.nap-f b{display:block;font:500 26px/1.3 var(--sans);margin-top:6px}
.nap-f.bad b{color:var(--bad)}.nap-f.bad b:after{content:" ≠";font-weight:400;opacity:.6}
"""
CSS += r"""
.sc{display:flex;flex-direction:column;gap:12px}
.sc-row{display:grid;grid-template-columns:40px 300px 1fr;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 28px}
.sc-row b{font:500 30px var(--serif)}.sc-row span:last-child{font:400 24px var(--sans);color:var(--ink-2)}
.dot{width:20px;height:20px;border-radius:50%}.dot.bad{background:var(--bad)}.dot.warn{background:var(--warn)}.dot.good{background:var(--good)}
.fx-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
.fx{background:#fff;border:1px solid var(--line);border-radius:18px;padding:32px 34px;position:relative;min-height:300px}
.fx-n{font:300 54px/1 var(--serif);color:var(--rose)}
.fx b{display:block;font:500 31px/1.2 var(--serif);margin:16px 0 12px}
.fx span{display:block;font:400 21px/1.4 var(--sans);color:var(--ink-2)}
.fx em{position:absolute;left:34px;bottom:24px;font:600 15px var(--sans);font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:var(--burg-l)}
.lm-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px 40px}
.lm{border-top:2px solid var(--burg);padding-top:20px}
.lm b{display:block;font:500 32px var(--serif);color:var(--burg)}.lm span{display:block;font:400 23px/1.45 var(--sans);color:var(--ink-2);margin-top:8px}
.ph-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:3px solid var(--burg)}
.ph{padding:30px 34px 0 0;position:relative}
.ph:before{content:"";position:absolute;top:-12px;left:0;width:20px;height:20px;border-radius:50%;background:var(--burg)}
.ph-w{font:600 20px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--burg-l)}
.ph-t{font:400 52px var(--serif);margin:8px 0 18px}
.ph ul{list-style:none}.ph li{font:400 25px/1.35 var(--sans);color:var(--ink-2);padding:10px 0;border-bottom:1px solid var(--paper-2)}
.callout.pilot{margin-top:50px;border-left-color:var(--burg)}
"""
# ---- Editorial override (27 Nov, Jivesh: "gradient looks shit", stripe cards "look like AI slop").
# Rules: solid colours only, no gradients, no decorative grids, no rounded boxes with coloured edge
# stripes. Content sits on the page, separated by hairline rules; status is a small coloured label.
CSS += r"""
.cover,.section{background:var(--burg)}
.grid{display:none}
.fn-b i{background:var(--burg)}
/* stat blocks: no boxes */
.ck-grid{gap:0 80px}
.ck,.ck.warn,.ck.good{background:none;border:0;border-radius:0;border-top:1px solid var(--ink);padding:26px 0 40px}
.ck:before{display:block;font:600 15px var(--sans);letter-spacing:.12em;text-transform:uppercase;margin-bottom:14px;color:var(--bad);content:"Problem"}
.ck.warn:before{color:#9a6a14;content:"Gap"}.ck.good:before{color:var(--good);content:"Working"}
.ck b{font-size:96px}
.m-grid{gap:0 56px}
.m-box{background:none;border:0;border-radius:0;border-top:1px solid var(--ink);padding:24px 0 36px;min-height:0}
.panel{background:none;border:0;border-radius:0;padding:0}
.panel-h{border-bottom:1px solid var(--ink);padding-bottom:14px}
.callout,.callout.pilot{background:none;border:0;border-radius:0;border-top:1px solid var(--ink);padding:24px 0 0}
.callout b{color:var(--burg)}
.fx-grid{gap:0 56px}
.fx{background:none;border:0;border-radius:0;border-top:1px solid var(--ink);padding:24px 0 70px;min-height:0}
.fx em{left:0;bottom:30px}
.nm-card,.nm-card.bad{background:none;border:0;border-radius:0;border-top:3px solid var(--ink);padding:24px 0 0}
.nm-card.bad{border-top-color:var(--brand-red)}
.nm-card li{background:none;border-radius:0;border-bottom:1px solid var(--line);padding:14px 0}
.sc{gap:0}
.sc-row{background:none;border:0;border-radius:0;border-bottom:1px solid var(--line);padding:22px 0}
.nap-card{background:none;border:0;border-radius:0;border-top:3px solid var(--ink);padding:24px 0 0}
.feed{background:none;border:0;border-radius:0;border-top:1px solid var(--ink);padding:12px 0}
.ask{border-radius:12px;box-shadow:none}
.chip{border-radius:8px;background:none}
.grid-t td{background:none;border-left:0!important;border-right:0!important;border-radius:0!important;border-top:0}
.grid-t{border-spacing:0}
.grid-t td{border-bottom:1px solid var(--line)}
.rk{border-radius:4px}
.shot{border-radius:6px;box-shadow:none}
/* speed bars */
.ps-row{grid-template-columns:300px 1fr 80px 100px;gap:28px;padding:16px 0}
.ps-t{height:10px;border-radius:0}.ps-t i{border-radius:0}
.ps-v{font-size:34px}
"""
CSS += r"""
.gb-t th{font:500 30px var(--serif);color:var(--ink);text-align:center;letter-spacing:0;padding-bottom:16px;border-bottom:1px solid var(--ink)}
.gb-t th em{display:block;font:400 17px var(--sans);font-style:normal;color:var(--ink-3);margin-top:4px}
.gb-t td{padding:20px 14px}.gb-t td.gv{font:400 46px var(--serif)}
.ex-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0 56px}
.ex{border-top:1px solid var(--ink);padding-top:22px;display:flex;flex-direction:column;gap:8px}
.ex-shot{height:420px;width:100%;object-fit:cover;object-position:top left;margin-bottom:16px}
.ex b{font:500 30px/1.2 var(--serif);color:var(--burg)}.ex .ex-n{font:600 22px var(--sans)}.ex span{font:400 21px/1.4 var(--sans);color:var(--ink-2)}
"""
CSS += r"""
.ex-stat .big-n{font:400 150px/1 var(--serif);color:var(--burg);margin:10px 0 16px}
.ex-stat span{font-size:26px}
"""
CSS += r"""
.mf-row{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin-top:20px;border-top:2px solid var(--burg);position:relative}
.mf{padding:0 26px 0 0;position:relative}
.mf:before{content:"";position:absolute;top:-11px;left:0;width:20px;height:20px;border-radius:50%;background:var(--burg)}
.mf-n{font:300 46px/1 var(--serif);color:var(--rose);margin:36px 0 14px}
.mf b{display:block;font:500 32px/1.15 var(--serif);color:var(--ink)}
.mf em{display:block;font:400 20px/1.35 var(--sans);font-style:normal;color:var(--ink-2);margin:10px 0 22px;min-height:54px}
.mf-c{display:flex;flex-direction:column;gap:8px}
.mf-c span{font:500 18px var(--sans);color:var(--burg-l);padding-left:16px;position:relative}
.mf-c span:before{content:"";position:absolute;left:0;top:9px;width:7px;height:7px;background:var(--rose);border-radius:50%}
.m-note{margin-top:70px}
"""
CSS += r"""
.mf-n{font-size:56px}.mf b{font-size:38px}.mf em{font-size:23px;min-height:64px}.mf-c span{font-size:22px}.mf-c span:before{top:11px}
.ck b{font-size:84px}.ck{padding:22px 0 30px}
"""
CSS += r"""
.bs{gap:100px}.bs-h{font:600 20px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3);margin-bottom:26px}
.fd-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 30px}
.fd{display:flex;align-items:center;gap:18px;padding:16px 0;border-bottom:1px solid var(--line)}
.fd i{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:600 24px var(--sans);font-style:normal;color:#fff;background:var(--good)}
.fd.no i{background:var(--bad)}.fd span{font:500 30px var(--serif)}.fd.no span{color:var(--bad)}
.tt{font:400 24px/1.3 var(--sans);padding:18px 0;border-bottom:1px solid var(--line);color:var(--ink-2)}
.tt-same{background:#f2dcd8;color:var(--bad);padding:2px 6px}
.tt.more{color:var(--ink-3);border:0}
.wf-row{display:grid;grid-template-columns:1.3fr 1.3fr .7fr;gap:70px}
.wf-n{font:400 30px var(--serif);color:var(--ink-2)}.wf-n b{font:400 92px/1 var(--serif);color:var(--bad)}
.wf-l{font:600 24px var(--sans);margin:6px 0 20px}
.wf-d{display:flex;flex-wrap:wrap;gap:7px}
.wf-d i{width:24px;height:24px;border-radius:50%;background:var(--paper-2)}
.wf-d i.b{background:var(--bad)}
.wf-s{font:400 19px var(--sans);color:var(--ink-3);margin-top:16px}
"""
CSS += r"""
.fd{padding:26px 0}.fd span{font-size:38px}.fd i{width:56px;height:56px;font-size:28px}
.tt{font-size:28px;padding:26px 0}
"""
CSS += r"""
.fd-grid.wide{grid-template-columns:repeat(3,1fr);gap:24px 60px;margin-top:20px}
.fd-grid.wide .fd{padding:40px 0}.fd-grid.wide .fd span{font-size:46px}.fd-grid.wide .fd i{width:64px;height:64px;font-size:32px}
"""
CSS += r"""
.fx{padding-bottom:80px}.fx b{font-size:40px}
.sc-row b{font-size:34px}.sc-row span:last-child{font-size:28px}
.lm span{font-size:26px}
.steps b{font-size:40px}.steps span{font-size:26px}
"""
CSS += r"""
.cpy{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;max-width:560px}
.cpy i{aspect-ratio:1/1.25;background:var(--paper-2);border-radius:4px}
.cpy i.cp{background:var(--bad)}
.cpy-l{font:400 26px/1.4 var(--sans);color:var(--ink-2);margin-top:30px;max-width:560px}
.cpy-l b{display:block;font:400 84px/1 var(--serif);color:var(--bad);margin-bottom:10px}
.gp{display:grid;grid-template-columns:56px 260px 1fr;align-items:center;gap:20px;padding:30px 0;border-bottom:1px solid var(--line)}
.gp:first-child{border-top:1px solid var(--ink)}
.gp i{width:44px;height:44px;border-radius:50%;background:var(--bad);color:#fff;font:600 22px var(--sans);font-style:normal;display:flex;align-items:center;justify-content:center}
.gp b{font:400 46px/1 var(--serif)}.gp span{font:400 26px/1.35 var(--sans);color:var(--ink-2)}
"""
CSS += r"""
.gb-t td.gv span{display:inline-block;min-width:150px;padding:4px 18px;border-radius:6px}
.gb-t td.gv.good span{color:var(--good);background:#dcebe1}
.gb-t td.gv.warn span{color:#8a5a12;background:#f5e8cf}
.gb-t td.gv.bad span{color:var(--bad);background:#f6dcd6}
"""
CSS += r"""
.gb-t.plain td.gv span{background:none;padding:0}
.gb-t.plain td.gv.good span{color:var(--good)}.gb-t.plain td.gv.warn span{color:#b07a18}.gb-t.plain td.gv.bad span{color:var(--bad)}
"""
CSS += r"""
.mf-c{gap:10px}.mf-c span{font-size:20px;line-height:1.3;color:var(--ink-2)}
.mf-c span:before{top:9px}
.mf em{min-height:58px}
"""
CSS += r"""
.mf b{font-size:33px;white-space:nowrap}
"""
CSS += r"""
.cq{border-top:1px solid var(--ink);padding:26px 0 30px}
.cq span{display:block;font:400 32px/1.35 var(--serif);color:var(--ink)}
.cq em{display:block;font:600 16px var(--sans);font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:var(--bad);margin-top:12px}
"""
CSS += r"""
.ex a{color:inherit;text-decoration:none}
.ex a.ex-n{font:600 22px var(--sans);color:var(--burg-l);text-decoration:underline;text-underline-offset:4px}
.ex-links{display:flex;flex-direction:column;gap:10px;margin-top:22px;border-top:1px solid var(--line);padding-top:18px}
.ex-links a{font:500 19px var(--sans);color:var(--burg-l);text-decoration:underline;text-underline-offset:4px}
.ex-stat .big-n{font-size:120px}
"""
CSS += r"""
.ps-row{grid-template-columns:300px 1fr 90px}
"""
CSS += r"""
.sp-row{display:grid;grid-template-columns:270px 1fr 64px 1fr 64px;gap:20px;align-items:center;padding:15px 0;border-bottom:1px solid var(--paper-2)}
.sp-head span{font:600 17px var(--sans);color:var(--ink-3)}
.sp-key{margin-top:22px;font:400 19px var(--sans);color:var(--ink-3)}
.sp-why{margin-top:34px;border-top:1px solid var(--ink);padding-top:22px}
.sp-why b{display:block;font:600 16px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--bad);margin-bottom:10px}
.sp-why span{font:400 30px/1.35 var(--serif);color:var(--ink)}
.pz-big b{display:block;font:400 150px/1 var(--serif);color:var(--bad);margin-bottom:22px}
.pz-big span{display:block;font:400 28px/1.4 var(--sans);color:var(--ink-2);max-width:440px}
.pz-row{display:grid;grid-template-columns:420px 1fr 80px;gap:28px;align-items:center;padding:14px 0;border-bottom:1px solid var(--paper-2)}
.pz-head span{font:600 17px var(--sans);color:var(--ink-3)}
.pz-l{font:500 24px var(--sans);color:var(--ink)}.pz-l em{display:block;font-style:normal;font:400 18px var(--sans);color:var(--ink-3);margin-top:3px}
"""
CSS += r"""
.pz-full{max-width:1500px}
.pz-full .pz-row{grid-template-columns:560px 1fr 90px;padding:16px 0}
"""
CSS += r"""
.tk{display:flex;flex-direction:column}
.tk p{border-top:1px solid var(--ink);padding:24px 0 30px;font:400 34px/1.3 var(--serif);color:var(--ink);margin:0}
.ex-stat .ex-h{display:block;font:500 40px/1.15 var(--serif);color:var(--burg);margin:8px 0 12px}
"""
CSS += r"""
.pv-cols{display:grid;grid-template-columns:1fr 1fr;gap:120px;max-width:1600px;margin-top:20px}
.pv-cols h3{font:600 20px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 18px;padding-bottom:16px;border-bottom:1px solid var(--ink)}
.pv-cols ul,.pv-list{list-style:none;margin:0;padding:0}
.pv-cols li{display:flex;gap:22px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--line);font:400 34px/1.2 var(--serif);color:var(--ink)}
.pv-cols li em,.pv-b{font:400 22px var(--sans);font-style:normal;color:var(--ink-3)}
.pv-cols li em{display:block;margin-top:6px}
.pv-y,.pv-n{font:600 30px var(--sans);width:34px;flex:none}
.pv-y{color:var(--good)}.pv-n{color:var(--bad)}
.pv-list{max-width:1600px;margin-top:10px}
.pv-row{display:grid;grid-template-columns:44px 640px 1fr;align-items:baseline;padding:20px 0;border-bottom:1px solid var(--line)}
.pv-a{font:400 34px/1.2 var(--serif);color:var(--ink)}
.pv-wire{display:grid;gap:20px;max-width:1700px;margin-top:20px}.pv-r4{grid-template-columns:repeat(4,1fr);margin-top:30px}.pv-r5{grid-template-columns:repeat(5,1fr)}
.pv-blk{border:2px solid var(--ink);padding:26px 28px;min-height:150px;display:flex;flex-direction:column;justify-content:space-between;font:400 30px/1.2 var(--serif);color:var(--ink)}
.pv-blk em{font:400 20px var(--sans);font-style:normal;color:var(--ink-3)}
.pv-same{border:2px dashed var(--ink-3);background:var(--paper-2);color:var(--ink-2)}
.pv-w2{grid-column:span 2}
.pv-key{display:flex;align-items:center;gap:14px;margin-top:34px;font:400 22px var(--sans);color:var(--ink-2)}
.pv-key span{display:inline-block;width:44px;height:26px;margin-left:30px}
.pv-key span:first-child{margin-left:0}
.pv-k1{border:2px solid var(--ink)}.pv-k2{border:2px dashed var(--ink-3);background:var(--paper-2)}
"""
CSS += r"""
.ex-grid.ex-two{grid-template-columns:1fr 1fr;max-width:1500px}
"""
CSS += r"""
.wf-d.wf-100{display:grid;grid-template-columns:repeat(10,22px);gap:9px}
.wf-d.wf-100 i{width:22px;height:22px}
"""
CSS += r"""
.wf-l{min-height:64px}
"""
CSS += r"""
.nb-row{display:grid;grid-template-columns:200px 1fr 1fr;gap:24px;align-items:center;padding:22px 0;border-bottom:1px solid var(--line)}
.nb-head span{font:600 17px var(--sans);color:var(--ink-3);letter-spacing:.02em}
.nb-head{padding:0 0 14px;border-bottom:1px solid var(--ink)}
.nb-b{font:500 32px var(--serif)}.nb-m{font:400 26px var(--sans);display:flex;gap:14px;align-items:baseline}
.nb-d{font:400 21px var(--sans);color:var(--ink-3)}
.nb-som .nb-b{color:var(--bad)}.nb-som{border-top:1px solid var(--ink)}
.nb-names h3{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 6px;padding-bottom:14px;border-bottom:1px solid var(--ink)}
.nb-names ul{list-style:none;margin:0;padding:0}
.nb-names li{display:flex;gap:16px;align-items:baseline;padding:18px 0;border-bottom:1px solid var(--line);font:400 26px/1.25 var(--serif)}
"""
CSS += r"""
.mr-h{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin-bottom:10px}
.mr-t{width:100%;border-collapse:collapse}
.mr-t th{font:600 20px var(--sans);color:var(--ink-2);text-align:center;padding:0 0 14px;border-bottom:1px solid var(--ink)}
.mr-t td{padding:15px 10px;border-bottom:1px solid var(--line);text-align:center}
.mr-t td.city{text-align:left;font:500 26px var(--sans)}
.mr-t td.mr{font:500 30px var(--serif)}
.mr-t td.mr.bad{font:500 24px var(--sans)}
.good{color:var(--good)}.warn{color:var(--warn)}.bad{color:var(--bad)}
.mr-key{display:flex;gap:16px;align-items:baseline;margin-top:22px;font:400 19px var(--sans);color:var(--ink-3)}
.mr-key span{font-weight:600;margin-left:20px}.mr-key span:first-child{margin-left:0}
.bc-key{display:flex;gap:30px;align-items:center;font:500 22px var(--sans);margin-bottom:22px}
.bc-key span{display:flex;gap:10px;align-items:center}.bc-key em{font-style:normal;font-weight:400;color:var(--ink-3);font-size:19px}
.bc-key i{width:22px;height:14px;display:inline-block}
.bk{background:var(--ink-3)}.bs{background:var(--burg)}
.bc-row{display:grid;grid-template-columns:200px 1fr;gap:24px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line)}
.bc-row .city{font:500 24px var(--sans)}
.bc-bars div{display:flex;align-items:center;gap:12px;height:24px}
.bc-bars i{display:block;height:14px;min-width:2px}
.bc-bars b{font:500 20px var(--sans);color:var(--ink-2)}
.ms-shot{width:100%;height:560px;object-fit:cover;object-position:left top}
"""
CSS += r"""
.sq2{display:inline-block;width:56px;height:56px;border-radius:8px}
.sq2.som{background:var(--good)}.sq2.rival{background:var(--bad)}.sq2.dir{background:#a9c1e3}.sq2.other{background:#e7dfd4}
.sq-leg .sq2{width:22px;height:22px;border-radius:5px;margin-left:14px}
.af{display:grid;grid-template-columns:1fr 60px 1.1fr 60px 0.9fr;align-items:center;gap:10px}
.af h4{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 16px}
.af-q{font:400 32px/1.3 var(--serif);border-top:1px solid var(--ink);padding-top:20px}
.af-arr{font:400 56px var(--sans);color:var(--burg);text-align:center}
.af .feeds{display:flex;flex-direction:column;gap:12px}
.af-a{background:var(--burg);color:#fff;border-radius:18px;padding:36px 32px;font:600 34px var(--sans)}
.af-a span{display:block;font:400 22px var(--sans);color:#e8c9cd;margin-top:10px}
.af-where{margin-top:60px;border-top:1px solid var(--line);padding-top:30px;display:grid;grid-template-columns:auto 1fr;gap:16px 40px;align-items:center}
.af-where h4{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0;grid-column:1/-1}
.af-where .chips{display:flex;flex-wrap:wrap;gap:12px}
.af-locus{display:flex;flex-direction:column;gap:8px;color:var(--burg)}.af-locus span:last-child{font:400 22px var(--sans);color:var(--ink)}
"""
CSS += r"""
.apx{display:grid;grid-template-columns:repeat(3,1fr);gap:56px}
.apx h4{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 12px;padding-bottom:12px;border-bottom:1px solid var(--ink)}
.apx ul{list-style:none;margin:0;padding:0}
.apx li{font:400 24px/1.3 var(--serif);padding:10px 0;border-bottom:1px solid var(--line)}
.apx p{font:400 19px var(--sans);color:var(--ink-3);margin-top:14px}
.apx ul.apx-s li{font:400 17px/1.25 var(--sans);padding:4px 0;border:0}
"""
CSS += r"""
.ms-shot{height:640px;width:auto;max-width:100%;object-fit:cover;object-position:top;margin:0 auto}
.ms .cap{text-align:left}
"""
CSS += r"""
.ms-grid{display:grid;grid-template-columns:auto auto 1fr;gap:48px;align-items:start}
.ms-grid .ms-shot{height:720px;width:auto;max-width:none}
.ms-grid .cap{max-width:392px;font-size:19px}
"""
CSS += r"""
.sp-row{grid-template-columns:340px 1fr 80px}
.ms-grid .ms-shot{height:640px}
"""
CSS += r"""
.ev-grid{display:grid;gap:44px;align-items:start}
.ev-grid.ev-3{grid-template-columns:repeat(3,1fr)}.ev-grid.ev-2{grid-template-columns:1fr 1fr;max-width:1500px}
.ev h4{font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 14px;padding-bottom:12px;border-bottom:1px solid var(--ink)}
.ev-img{height:380px;display:flex;align-items:flex-start;justify-content:flex-start;margin-bottom:14px}
.ev-shot{max-height:380px;max-width:100%;border:1px solid var(--line);border-radius:10px;background:#fff}
.ev-f{display:grid;grid-template-columns:120px 1fr;padding:10px 0;border-bottom:1px solid var(--line);align-items:baseline}
.ev-f span{font:600 15px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3)}
.ev-f b{font:500 24px var(--sans);color:var(--ink)}.ev-f.bad b{color:var(--bad)}
.ev-note{margin-top:28px;font:400 26px/1.4 var(--serif);max-width:1500px}
.ev-note a{font:500 20px var(--sans);color:var(--burg-l);margin-left:10px}
"""
CSS += r"""
.ev-l{display:flex;flex-direction:column;gap:4px;margin:0 0 12px}
.ev-l a{font:600 19px var(--sans);color:var(--burg-l);text-underline-offset:4px}
.ev-l em{font:400 16px var(--sans);font-style:normal;color:var(--ink-3)}
a.ev-img{text-decoration:none}
"""
CSS += r"""
/* Version A: numbered serif titles */
.ev-sA .ev h4{display:flex;align-items:center;gap:16px;font:500 40px/1.1 var(--serif);letter-spacing:0;text-transform:none;color:var(--ink);margin:0 0 16px;padding-bottom:14px;border-bottom:2px solid var(--ink)}
.ev-sA .ev h4 i{flex:none;width:44px;height:44px;border-radius:50%;background:var(--burg);color:#fff;font:600 22px/44px var(--sans);font-style:normal;text-align:center}
.ev-sA .ev-img,.ev-sA .ev-shot{height:auto}.ev-sA .ev-img{height:350px}.ev-sA .ev-shot{max-height:350px}
/* Version B: solid burgundy header bar */
.ev-sB .ev h4{background:var(--burg);color:#fff;font:600 24px/1 var(--sans);letter-spacing:.02em;text-transform:none;margin:0 0 16px;padding:20px 22px;border:0;border-radius:4px}
.ev-sB .ev-img{height:350px}.ev-sB .ev-shot{max-height:350px}
/* Version C: sentence heading with site sub-line */
.ev-sC .ev h4{font:500 34px/1.15 var(--serif);letter-spacing:0;text-transform:none;color:var(--ink);margin:0 0 16px;padding-bottom:14px;border-bottom:1px solid var(--ink)}
.ev-sC .ev h4 em{display:block;margin-top:8px;font:400 19px var(--sans);font-style:normal;color:var(--ink-3)}
.ev-sC .ev-img{height:340px}.ev-sC .ev-shot{max-height:340px}
"""
CSS += r"""
.nb-row{grid-template-columns:240px 1fr}
"""

CSS += r"""
/* mm- : three-version store slide. Distinct values get distinct solid fills; equal values share one. */
.mm-A,.mm-B,.mm-C,.mm-leg{--v0:#4a0e1a;--v1:#c48a2c;--v2:#2f5d7a}
.mm-h{display:flex;align-items:center;gap:14px;font:500 32px/1.1 var(--serif);margin:0 0 12px;padding-bottom:10px;border-bottom:2px solid var(--ink);text-transform:none;letter-spacing:0;color:var(--ink)}
.mm-h i{flex:none;width:40px;height:40px;border-radius:50%;background:var(--burg);color:#fff;font:600 20px/40px var(--sans);font-style:normal;text-align:center}
.mm-th{display:flex;align-items:flex-start;justify-content:center;height:var(--h);overflow:hidden;text-decoration:none}
.mm-img{display:block;max-height:100%;max-width:100%;width:auto;height:auto;box-shadow:0 0 0 1px var(--line)}
.mm-l{font:400 16px var(--sans);color:var(--ink-3);margin-top:8px}.mm-l a,.mm-lk{font:600 17px var(--sans);color:var(--burg);text-underline-offset:4px;margin-right:12px}.mm-l em{font-style:normal}
.mm-pill{display:inline-block;padding:12px 26px;border-radius:999px;font:600 34px/1.1 var(--sans);white-space:nowrap}
.mm-v0{background:var(--v0);color:#fff}.mm-v1{background:var(--v1);color:var(--ink)}.mm-v2{background:var(--v2);color:#fff}
.mm-vn{background:transparent;color:var(--ink-2);border:3px dashed var(--ink-3);padding:9px 23px;font-weight:500}
.mm-big{font-size:50px;padding:18px 38px}.mm-big.mm-vn{padding:15px 35px}
.mm-sm{font-size:26px;padding:8px 20px}.mm-sm.mm-vn{padding:5px 17px}
.mm-fl{font:600 30px/1.1 var(--serif);color:var(--ink)}.mm-fl small{display:block;margin-top:10px;font:500 20px var(--sans);color:var(--bad)}
.mm-vd{font:600 26px/1.2 var(--sans);color:var(--ink)}
/* A */
.mm-A{display:grid;grid-template-columns:200px 1fr 1fr 1fr 300px;column-gap:36px;align-items:center}
.mm-top{align-self:start;padding-bottom:30px}
.mm-A .mm-c{padding:22px 0;border-top:1px solid var(--line)}.mm-A .mm-fl,.mm-A .mm-vd{padding:22px 0;border-top:1px solid var(--line);align-self:stretch;display:flex;align-items:center}
.mm-A .mm-vd{padding-left:0}
/* B */
.mm-B{display:grid;grid-template-columns:230px 1fr 90px 1fr 90px 1fr;align-items:center}
.mm-bh{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start;padding-bottom:20px}.mm-bh .mm-h{font-size:28px;margin-bottom:0}.mm-bh .mm-th{width:130px}
.mm-B .mm-fl,.mm-B .mm-c,.mm-B .mm-op{border-top:1px solid var(--line);padding:40px 0;align-self:stretch;display:flex;align-items:center}
.mm-B .mm-fl{display:block;padding-top:58px}.mm-op{justify-content:center}
.mm-op b{display:block;width:64px;height:64px;border-radius:50%;font:600 40px/62px var(--sans);text-align:center}
.mm-ne{background:var(--bad);color:#fff}.mm-eq{background:transparent;color:var(--good);border:3px solid var(--good);line-height:56px!important}
/* C */
.mm-C{display:grid;grid-template-columns:repeat(3,1fr);gap:48px;align-items:start}
.mm-cc .mm-h{font-size:28px}.mm-shot{position:relative;height:400px;display:flex;align-items:flex-start}
.mm-shot a{display:block;position:relative;line-height:0}.mm-shot .mm-img{max-height:400px}
.mm-mk{position:absolute;display:block;width:42px;height:42px;margin:-21px 0 0 -21px;border-radius:50%;background:var(--burg);color:#fff;border:3px solid #fff;box-shadow:0 0 0 2px var(--burg);font:700 22px/36px var(--sans);text-align:center;font-style:normal}
.mm-ns{display:flex;align-items:center;gap:14px;margin-top:-80px;position:relative;font:500 22px var(--sans);color:var(--ink-2);padding-left:10px}.mm-ns .mm-mk{position:static;margin:0;flex:none}
.mm-leg{margin-top:18px;border-top:2px solid var(--ink);padding-top:12px}
.mm-lg{display:grid;grid-template-columns:42px 190px 1fr 1fr 1fr 280px;column-gap:16px;align-items:center;padding:8px 0}
.mm-lg .mm-mk{position:static;margin:0}.mm-lg .mm-pill{justify-self:start}.mm-lg .mm-fl{font-size:26px}.mm-lg .mm-vd{font-size:22px}
"""
CSS += r"""
.nb-names li em{display:block;font:400 17px var(--sans);font-style:normal;color:var(--ink-3);margin-top:4px}
"""

CSS += r"""
.mm-A .mm-h{font-size:27px}
"""
CSS += r"""
.sq2.rival{background:var(--bad)}.sq2.other{background:#e2d9cd}
.sq-head{margin-bottom:0}.sq-head div{display:flex;gap:9px}
.sq-n{display:inline-block;width:56px;text-align:center;font:600 17px var(--sans);font-style:normal;color:var(--ink-3)}
"""
CSS += r"""
.ms-grid2{display:grid;grid-template-columns:1fr 1fr;gap:70px;max-width:1500px}
.ms-grid2 .ms-shot{height:560px;width:auto;max-width:100%;object-fit:cover;object-position:top;display:block}
.ms-grid2 h4 span em{display:inline;font:400 22px var(--sans);font-style:normal;color:var(--ink-3);margin-left:12px}
.ms-grid2 .cap{font:400 22px/1.35 var(--serif);color:var(--ink);margin-top:16px;max-width:600px}
"""
CSS += r"""
.ms-grid2 h4 span{font-size:30px;white-space:nowrap}
.ms-grid2 .ms-shot{height:600px}
"""
CSS += r"""
.ms-grid2 .ms-shot{height:520px}
"""

CSS += r"""
.ad-flow{display:grid;grid-template-columns:1fr 56px 1.05fr 56px 1.25fr 56px 1fr;align-items:start;height:640px}
.ad-col h4,.ad-side h4{font:600 20px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3);margin-bottom:22px;display:flex;align-items:center;gap:12px}
.ad-col h4 em{font:600 18px var(--sans);font-style:normal;width:32px;height:32px;border-radius:50%;background:var(--burg);color:#fff;display:inline-flex;align-items:center;justify-content:center;letter-spacing:0}
.ad-arrow{height:3px;background:var(--ink-3);position:relative;margin-top:372px}
.ad-arrow:after{content:"";position:absolute;right:-2px;top:-8px;border-left:16px solid var(--ink-3);border-top:9.5px solid transparent;border-bottom:9.5px solid transparent}
.ad-q{background:var(--burg);color:#fff;font:400 34px/1.25 var(--serif);padding:34px 32px;border-radius:26px 26px 26px 4px}
.ad-ai-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ad-ai{background:#fff;border:1px solid var(--line);height:150px;padding:14px 10px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center}
.ad-ai b{font:600 22px var(--sans);color:var(--ink)}
.ad-ai i{font:400 15px var(--sans);font-style:normal;color:var(--ink-3);margin-top:-6px}
.ad-lg{display:block;flex:none}
.ad-word{display:inline-flex;align-items:center;height:40px;padding:0 14px;border:1px solid var(--line);background:var(--paper);font:700 21px var(--sans);color:var(--ink);letter-spacing:-.01em}
.ad-ai .ad-word{border:0;background:none;font-size:26px;padding:0;height:44px}
.ad-reads{display:flex;flex-direction:column;gap:14px}
.ad-read{background:#fff;border:1px solid var(--line);padding:18px 24px;height:150px;display:flex;flex-direction:column;justify-content:space-between}
.ad-read span{font:600 22px var(--sans);color:var(--ink)}
.ad-read div{display:flex;gap:18px;align-items:center;min-height:44px}
.ad-answer{background:#fff;border:2px solid var(--burg);padding:28px}
.ad-ah{font:400 30px var(--serif);color:var(--ink);margin-bottom:22px}
.ad-store{display:flex;gap:16px;align-items:center;padding:16px 0;border-top:1px solid var(--line)}
.ad-store em{font:600 18px var(--sans);font-style:normal;width:36px;height:36px;border-radius:50%;background:var(--paper-2);color:var(--burg);display:flex;align-items:center;justify-content:center;flex:none}
.ad-store div{flex:1;display:flex;flex-direction:column;gap:9px}
.ad-store u{display:block;height:14px;background:var(--ink);opacity:.8}
.ad-store u.s{height:10px;background:var(--ink-3);opacity:.5}
.ad-af{font:500 19px var(--sans);color:var(--good);border-top:1px solid var(--line);padding-top:18px;margin-top:2px}

.ad-hubwrap{display:grid;grid-template-columns:600px 110px 1fr 110px 480px;align-items:start;height:570px}
.ad-side h4 span{font:400 18px var(--sans);letter-spacing:0;text-transform:none;color:var(--burg-l);margin-left:4px}
.ad-row{display:grid;grid-template-columns:200px 1fr;gap:18px;align-items:center;background:#fff;border:1px solid var(--line);height:96px;padding:0 22px;margin-bottom:10px}
.ad-rl{display:flex;gap:12px;align-items:center}
.ad-row .ad-word{height:34px;padding:0 10px;font-size:17px}
.ad-rt b{display:block;font:600 21px var(--sans);color:var(--ink)}
.ad-rt span{display:block;font:400 19px var(--sans);color:var(--good);margin-top:4px}
.ad-star{font:400 26px var(--sans);color:#e8a100;letter-spacing:.04em}
.ad-link{position:relative;margin-top:315px;height:3px}
.ad-link i{position:absolute;left:12px;right:12px;top:0;height:3px;background:var(--burg)}
.ad-link i.l:before{content:"";position:absolute;left:-8px;top:-8px;border-right:16px solid var(--burg);border-top:9.5px solid transparent;border-bottom:9.5px solid transparent}
.ad-link i.r:after{content:"";position:absolute;right:-8px;top:-8px;border-left:16px solid var(--burg);border-top:9.5px solid transparent;border-bottom:9.5px solid transparent}
.ad-link i.r{background:var(--burg)}
.ad-link i.r:after{left:-8px;right:auto;border-left:0;border-right:16px solid var(--burg)}
.ad-link span{position:absolute;left:0;right:0;top:-38px;text-align:center;font:500 18px var(--sans);color:var(--burg-l)}
.ad-hub{background:var(--burg);color:#fff;margin-top:150px;padding:44px 30px;display:flex;flex-direction:column;align-items:center;gap:18px;height:330px;justify-content:center}
.ad-hub-for{font:400 22px var(--serif);color:var(--rose)}
.ad-side .ad-ai-grid{grid-template-columns:1fr 1fr 1fr;gap:10px}
.ad-side .ad-ai{height:128px;padding:10px 4px}
.ad-side .ad-ai b{font-size:18px}
.ad-side .ad-ai i{display:none}
.ad-side .ad-ai .ad-word{font-size:22px}
.ad-track{margin-top:18px;background:var(--burg);color:#fff;font:500 21px var(--sans);padding:18px 22px;text-align:center}
.ad-return{position:relative;height:56px;margin:20px 0 0;border:3px solid var(--ink-3);border-top:0;margin-left:300px;margin-right:240px}
.ad-return:before{content:"";position:absolute;left:-10px;top:-14px;border-bottom:16px solid var(--ink-3);border-left:9.5px solid transparent;border-right:9.5px solid transparent}
.ad-return span{position:absolute;left:50%;bottom:-16px;transform:translateX(-50%);background:var(--paper);padding:0 22px;font:500 20px var(--sans);color:var(--ink-2);white-space:nowrap}
"""
CSS += r"""
.ai-r{font:500 24px var(--sans)}.ai-r.good{color:var(--good)}.ai-r.warn{color:var(--warn)}.ai-r.bad{color:var(--bad)}
.ai-g{width:100%;max-width:1500px;border-collapse:collapse}
.ai-g th{font:600 20px var(--sans);color:var(--ink-2);text-align:center;padding:0 0 12px;border-bottom:1px solid var(--ink)}
.ai-g td{padding:14px 10px;border-bottom:1px solid var(--line);text-align:center}.ai-g td.city{text-align:left;font:400 28px var(--serif)}
.ai-band td{font:600 17px var(--sans)!important;letter-spacing:.12em;text-transform:uppercase;color:var(--burg)!important;text-align:left!important;padding-top:26px!important;border-bottom:1px solid var(--ink)!important}
.ai-split{display:grid;grid-template-columns:1fr 1.2fr;gap:70px}
.ai-split h4{font:500 34px var(--serif);margin:0 0 14px;padding-bottom:12px;border-bottom:1px solid var(--ink)}
.ai-c{padding:16px 0;border-bottom:1px solid var(--line)}.ai-c b{display:block;font:400 26px var(--serif);margin-bottom:8px}
.ai-two{display:flex;gap:30px}.ai-c em{display:block;font:400 18px var(--sans);font-style:normal;color:var(--ink-3);margin-top:6px}
.ai-key{margin-top:18px;font:400 18px var(--sans);color:var(--ink-3)}
.ai-l{display:grid;grid-template-columns:130px 1fr 170px;gap:20px;align-items:center;padding:16px 0;border-bottom:1px solid var(--line)}
.ai-h span{font:600 16px var(--sans);color:var(--ink-3);letter-spacing:.04em}.ai-h{border-bottom:1px solid var(--ink)}
.ai-lv{font:600 16px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3)}
.ai-lq{font:400 27px var(--serif)}
.ai-d{display:flex;gap:14px;justify-content:center}.ai-d i{width:26px;height:26px;border-radius:50%;background:var(--paper-2);border:2px solid var(--line)}
.ai-d i.on{background:var(--good);border-color:var(--good)}
.ai-sub{margin-top:26px;font:600 16px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--burg)}
"""
CSS += r"""
.ms-pair{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:start}
.ms-grid2 .ms-pair .ms-shot{height:640px}
.ms-grid2 .ms-pair .cap{margin-top:0;font:400 28px/1.35 var(--serif)}
"""
CSS += r"""
.os-t td.os-top{font:500 26px var(--sans);color:var(--ink-2)}.os-t td.os-top.som{color:var(--good)}
.os-t td.city{width:200px}
"""
CSS += r"""
.ev-f.bad b{color:var(--burg);font-weight:600;background:rgba(74,14,26,.07);padding:2px 12px;border-radius:6px;margin-left:-12px}
.ev-f.bad b::before{content:"≠ ";color:var(--burg)}
"""
CSS += r"""
.ev-f{grid-template-columns:160px 1fr}
.ev-f b{justify-self:start}
.ev-f.bad b{margin-left:-12px}
"""
CSS += r"""
.apx ul.apx-s li{font-size:15px;line-height:1.2;padding:2px 0}
.apx p.apx-p{font:400 20px/1.5 var(--sans);color:var(--ink-2);margin:0}
"""
CSS += r"""
.ev-f.bad b::before{content:none}
"""
CSS += r"""
.af2{display:grid;grid-template-columns:400px 60px 1fr 60px 420px;align-items:stretch}
.af2-arr{display:flex;align-items:center;justify-content:center;font:400 52px var(--sans);color:var(--burg)}
.af2-box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:26px 30px}
.af2 h4,.af2-reads h4{display:flex;align-items:center;gap:12px;font:600 16px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin:0 0 18px}
.af2 h4 i{font-style:normal;width:28px;height:28px;border-radius:50%;background:var(--burg);color:#fff;display:inline-flex;align-items:center;justify-content:center;font:600 15px var(--sans);letter-spacing:0}
.af2-q{background:var(--burg);border-color:var(--burg)}.af2-q h4{color:#e8c9cd}.af2-q h4 i{background:#fff;color:var(--burg)}
.af2-q p{font:400 38px/1.25 var(--serif);color:#fff;margin:0}
.af2-ai .ad-ai-grid{grid-template-columns:repeat(3,1fr)}
.af2-s{display:flex;gap:16px;align-items:center;padding:11px 0;border-bottom:1px solid var(--line)}
.af2-s em{font-style:normal;width:30px;height:30px;border-radius:50%;background:var(--paper-2);display:inline-flex;align-items:center;justify-content:center;font:600 15px var(--sans);color:var(--ink-2)}
.af2-s span{font:500 26px var(--serif)}
.af2-miss{margin-top:16px;font:600 20px var(--sans);color:var(--bad)}
.af2-reads{margin-top:34px}
.af2-rrow{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.af2-r{display:flex;align-items:center;gap:16px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;min-height:80px}
.af2-rl{display:flex;gap:8px;align-items:center;flex:none}.af2-r span{font:500 19px var(--sans);color:var(--ink)}
"""
CSS += r"""
.ad-ai-grid{display:flex!important;flex-wrap:wrap;justify-content:center;gap:10px}
.ad-ai-grid .ad-ai{flex:0 0 calc(33.3% - 10px)}
"""
CSS += r"""
.ai-g th:first-child{text-align:left;font:600 17px var(--sans);color:var(--ink-3)}
.ai-lh{display:inline-flex;flex-direction:column;align-items:center;gap:8px;font:600 20px var(--sans);color:var(--ink)}
.ai-g td.city{font-size:32px;padding:20px 10px}.ai-g .ai-r{font-size:28px}
.ai-line{margin-top:34px;font:400 32px/1.35 var(--serif);max-width:1400px}
"""
CSS += r"""
/* cx: AI-shift pair (06). One grid per slide: a 54px header row, then a 644px body row whose five rows
   line up with the SVG connector, so every line lands on a box centre. */
.cx{display:grid;grid-template-rows:54px 644px;align-items:stretch}
.cx img{display:block;width:auto}
.cx-h{font:600 17px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);align-self:start;margin:0}
.cx-h1{grid-row:1;grid-column:1}
.cx-bus{display:block;grid-row:2;align-self:start}
.cx-lg{display:flex;align-items:center;gap:18px;height:40px}
.cx-stars{font:400 32px/1 var(--sans);letter-spacing:.06em;color:var(--burg)}

/* slide 1 */
.cx1{grid-template-columns:440px 70px 1fr}
.cx1 .cx-bus{grid-column:2}
.cx-srcs{grid-row:2;grid-column:1;display:grid;grid-template-rows:repeat(5,1fr);gap:14px}
.cx-src{background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 28px;display:flex;flex-direction:column;justify-content:center;gap:12px}
.cx-src>span{font:500 20px/1 var(--sans);color:var(--ink-2)}
.cx-chat{grid-row:1/3;grid-column:3;background:#fff;border:1px solid var(--line);border-radius:20px;padding:0 44px 36px;display:flex;flex-direction:column;box-shadow:0 18px 50px rgba(44,7,16,.08)}
.cx-chat-h{flex:none;display:flex;align-items:center;gap:14px;height:84px;border-bottom:1px solid var(--line);margin:0 -44px;padding:0 44px}
.cx-chat-h b{font:600 26px var(--sans)}
.cx-chat-h span{margin-left:auto;font:400 19px var(--sans);color:var(--ink-3)}
.cx-q{flex:none;display:flex;justify-content:flex-end;padding:30px 0 28px}
.cx-q p{background:var(--paper-2);border-radius:26px 26px 6px 26px;padding:20px 32px;font:400 30px/1.2 var(--sans);color:var(--ink)}
.cx-list{display:flex;flex-direction:column;flex:1}
.cx-a{display:grid;grid-template-columns:44px 1fr 340px 120px;align-items:center;column-gap:16px;flex:1;border-top:1px solid var(--line)}
.cx-a i{font:600 16px var(--sans);font-style:normal;width:32px;height:32px;border-radius:50%;background:var(--paper-2);color:var(--ink-2);display:flex;align-items:center;justify-content:center}
.cx-a b{font:500 27px/1.15 var(--serif);color:var(--ink)}
.cx-a span{font:400 19px/1.25 var(--sans);color:var(--ink-3)}
.cx-a em{font:500 20px var(--sans);font-style:normal;color:var(--ink-2);text-align:right}
.cx-a em u{text-decoration:none;color:var(--ink-3);font-weight:400}
.cx-a.cx-miss{margin-top:14px;border:2px dashed var(--bad);border-radius:14px;padding:0 24px;grid-template-columns:44px 1fr 340px 120px;flex:none;height:84px}
.cx-miss i{background:var(--bad);color:#fff;font-size:20px}
.cx-miss b{display:flex}
.cx-miss span{color:var(--ink-2)}
.cx-miss em{color:var(--bad);font:600 22px var(--sans);white-space:nowrap}

/* slide 2 */
.cx2{grid-template-columns:640px 70px 340px 70px 1fr}
.cx2 .cx-bus{grid-column:2}
.cx2 .cx-bus2{grid-column:4}
.cx-h3{grid-row:1;grid-column:5}
.cx-jobs{grid-row:2;grid-column:1;display:grid;grid-template-rows:repeat(5,1fr);gap:14px}
.cx-job{background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 30px;display:flex;flex-direction:column;justify-content:center;gap:14px}
.cx-job b{font:500 25px/1.1 var(--sans);color:var(--ink)}
.cx-hub{grid-row:2;grid-column:3;background:var(--burg);color:#fff;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;padding:0 24px;text-align:center}
.cx-hub-t{font:400 28px/1 var(--serif);font-style:italic;color:#e8c9cd}
.cx-hub-l{padding-bottom:30px;border-bottom:1px solid rgba(255,255,255,.25)}
.cx-hub .lockup{color:#fff}
.cx-hub-s svg{display:block}
.cx-track{grid-row:2;grid-column:5;background:#fff;border:1px solid var(--line);border-radius:20px;padding:44px 44px 40px;display:flex;flex-direction:column;box-shadow:0 18px 50px rgba(44,7,16,.08)}
.cx-track-q{font:400 42px/1.15 var(--serif);color:var(--ink);letter-spacing:-.01em}
.cx-ais{display:grid;grid-template-columns:repeat(3,1fr);margin-top:auto;border-top:1px solid var(--line);border-left:1px solid var(--line)}
.cx-ai{height:160px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.cx-ai span{font:500 18px var(--sans);color:var(--ink-2)}
.cx-track-f{margin-top:26px;font:600 17px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--burg-l)}
"""

CSS += r"""
.ai-ic{display:inline-flex;width:46px;height:46px;border-radius:50%;align-items:center;justify-content:center;color:#fff;font:700 24px/1 var(--sans);vertical-align:middle}
.ai-ic.good{background:var(--good)}.ai-ic.bad{background:var(--bad)}
.ai-rk{display:inline-block;width:0;margin-left:12px;white-space:nowrap;vertical-align:middle;font:500 22px var(--sans);color:var(--muted,#8a7f74)}
"""

CSS += r"""
.ai-g .ai-lh{flex-direction:row;gap:12px;font:600 28px var(--sans);white-space:nowrap}
"""

CSS += r"""
.wf-l b{font-weight:700;color:var(--ink)}
"""

CSS += r"""
/* 07 Plan recap: six findings, hairline grid, no cards */
.rc-grid{display:grid;grid-template-columns:repeat(3,1fr);column-gap:72px;row-gap:56px;margin-top:8px}
.rc{border-top:2px solid var(--ink);padding-top:22px;min-height:250px}
.rc-h{display:flex;justify-content:space-between;align-items:baseline;font:600 17px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2)}
.rc-pg{font:500 17px var(--sans);letter-spacing:0;text-transform:none;color:var(--ink-3)}
.rc-n{display:block;font:400 96px/1 var(--serif);color:var(--burg);letter-spacing:-.02em;margin:26px 0 16px}
.rc-ic{display:flex;gap:10px;height:96px;align-items:center;margin:26px 0 16px}
.rc-ic .ai-ic{width:40px;height:40px;font-size:20px}
.rc p{font:400 25px/1.35 var(--sans);color:var(--ink);margin:0;max-width:460px}

/* 07 Plan fixes table */
.fx-t2{width:100%;border-collapse:collapse}
.fx-t2 th{text-align:left;font:600 16px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);padding:0 24px 16px 0;border-bottom:2px solid var(--ink)}
.fx-t2 td{padding:21px 24px 21px 0;border-bottom:1px solid var(--line);vertical-align:baseline}
.fx-i{font:400 30px var(--serif);color:var(--rose);width:70px}
.fx-t{font:500 31px/1.2 var(--serif);color:var(--ink);width:560px}
.fx-d{font:400 21px/1.4 var(--sans);color:var(--ink-2);width:660px}
.fx-m{font:600 19px/1.3 var(--sans);color:var(--burg)}

/* 07 Plan: one store through the loop */
.lp-store{font:400 30px var(--serif);color:var(--ink);margin:-28px 0 34px}
.lp-store em{font:400 19px var(--sans);font-style:normal;color:var(--ink-3);margin-left:14px}
.lp-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:36px;position:relative}
.lp-grid::before{content:"";position:absolute;left:22px;right:22px;top:22px;height:2px;background:var(--burg)}
.lp{position:relative}
.lp-node{width:46px;height:46px;border-radius:50%;background:var(--burg);color:#fff;display:flex;align-items:center;justify-content:center;font:600 17px var(--sans);position:relative}
.lp-node i{font-style:normal}
.lp h3{font:400 38px/1.1 var(--serif);color:var(--ink);margin:22px 0 6px}
.lp-d{font:400 20px var(--sans);color:var(--ink-2);margin:0 0 20px}
.lp-card{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 10px 30px rgba(31,20,22,.06);padding:24px 24px 26px;min-height:270px}
.lp-f{padding:10px 0;border-bottom:1px solid var(--line)}.lp-f:last-of-type{border-bottom:0}
.lp-f span{display:block;font:600 14px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);margin-bottom:6px}
.lp-f b{font:500 21px/1.3 var(--sans);color:var(--ink)}
.lp-f.bad b{color:var(--burg);background:rgba(74,14,26,.07);padding:2px 10px;border-radius:6px;margin-left:-10px}
.lp-tag{font:600 14px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--burg-l)}
.lp-rec{display:block;font:500 25px/1.25 var(--serif);color:var(--ink);margin:10px 0 10px}
.lp-why{font:400 18px/1.4 var(--sans);color:var(--ink-2);margin:0 0 18px}
.lp-btns{display:flex;gap:10px}
.lp-ok,.lp-no{font:600 17px var(--sans);padding:9px 20px;border-radius:8px}
.lp-ok{background:var(--burg);color:#fff}.lp-no{border:1px solid var(--line);color:var(--ink-2)}
.lp-chk{display:flex;align-items:center;gap:14px;font:500 20px/1.3 var(--sans);color:var(--ink);padding:14px 0;border-bottom:1px solid var(--line)}
.lp-chk:last-child{border-bottom:0}
.lp-chk .ai-ic{width:32px;height:32px;font-size:16px;flex:none}
.lp-rep{margin-top:12px;font:600 15px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--burg-l)}
.lp-foot{margin-top:34px;font:400 30px var(--serif);color:var(--ink)}
"""

CSS += r"""
/* plan loop polish: equal cards, rail stops at the last step, larger card text */
.lp-grid::before{content:none}
.lp-grid{align-items:stretch}
.lp{display:flex;flex-direction:column}
.lp:not(:last-child) .lp-node::after{content:"";position:absolute;left:46px;top:22px;height:2px;width:383px;background:var(--burg)}
.lp-card{flex:1;min-height:330px;padding:28px 28px 30px}
.lp-f b{font-size:23px}.lp-f.bad b{margin-left:0}
.lp-rec{font-size:28px}.lp-why{font-size:20px}
.lp-chk{font-size:22px;padding:18px 0}
.lp-foot{margin-top:40px}
"""

CSS += r"""
.lp-f.bad b{box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:2px 8px}
"""

CSS += r"""
/* ---- 07 Plan, variant C (editorial). All classes prefixed pc- ---- */
.pc-ov{display:grid;grid-template-columns:repeat(4,1fr);gap:56px;margin-top:6px}
.pc-oc{border-top:2px solid var(--burg);padding-top:30px}
.pc-oc i{display:block;font:300 200px/1 var(--serif);font-style:normal;color:var(--rose);letter-spacing:-.02em}
.pc-oc h3{font:400 40px/1.1 var(--serif);margin:44px 0 20px;color:var(--ink);white-space:nowrap}
.pc-oc p{font:400 26px/1.4 var(--sans);color:var(--ink-2);max-width:340px}
.pc-band{position:absolute;left:120px;right:120px;bottom:120px;background:var(--burg);color:#fff;padding:40px 52px;
  font:400 40px/1.2 var(--serif)}
.pc-ws{display:grid;grid-template-columns:560px 1fr;gap:110px;margin-top:-8px}
.pc-l{border-right:1px solid var(--line);padding-right:60px;display:flex;flex-direction:column}
.pc-no{font:500 20px var(--sans);letter-spacing:.14em;color:var(--ink-3);margin-bottom:26px}
.pc-no em{font-style:normal;opacity:.7}
.pc-s1 b{display:block;font:400 150px/1 var(--serif);color:var(--burg);letter-spacing:-.02em}
.pc-s1 span{display:block;font:400 26px/1.35 var(--sans);color:var(--ink-2);margin-top:14px;max-width:430px}
.pc-s2{margin-top:44px}
.pc-s2 b{display:block;font:400 76px/1 var(--serif);color:var(--burg-l);letter-spacing:-.01em}
.pc-s2.pc-txt b{font-size:56px;padding-top:12px}
.pc-s2 span{display:block;font:400 24px/1.35 var(--sans);color:var(--ink-2);margin-top:12px;max-width:430px}
.pc-lg{margin-top:48px;padding-top:26px;border-top:1px solid var(--line)}
.pc-lg span{display:block;font:600 16px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);margin-bottom:18px}
.pc-lg div{display:flex;gap:30px;align-items:center;flex-wrap:wrap}
.pc-acts{list-style:none}
.pc-acts li{border-top:1px solid var(--line);padding:34px 0}
.pc-acts li:first-child{border-top:2px solid var(--burg);padding-top:32px}
.pc-acts b{display:block;font:400 41px/1.15 var(--serif);color:var(--ink)}
.pc-acts span{display:block;font:400 26px/1.4 var(--sans);color:var(--ink-2);margin-top:12px;max-width:900px}
.pc-note{margin-top:8px;padding-top:26px;border-top:1px solid var(--line);font:italic 300 30px/1.3 var(--serif);color:var(--burg)}
.pc-en{display:grid;grid-template-columns:640px 1fr;gap:40px;align-items:center;margin-top:-10px}
.pc-acts-s li{padding:34px 0}
.pc-lw{position:relative}
.pc-loop{width:100%;height:auto;display:block}
.pc-lh{font:400 34px var(--serif);fill:#1f1416}
.pc-ls{font:400 21px var(--sans);fill:#5b4a4d}
.pc-core{position:absolute;left:50%;top:49.3%;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:14px}
.pc-core span{font:600 16px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
.pc-tr{display:grid;grid-template-columns:560px 1fr;gap:100px;margin-top:-10px;align-items:start}
.pc-tl .pc-note{margin-top:0}
.pc-ex{display:inline-block;font:600 17px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--burg);border:1.5px solid var(--burg);padding:9px 16px;margin-bottom:26px}
.pc-hg{display:grid;grid-template-columns:290px repeat(12,1fr);gap:8px;align-items:center}
.pc-hh{font:500 17px var(--sans);color:var(--ink-3);text-align:center;padding-bottom:6px}
.pc-hl{font:500 22px var(--sans);color:var(--ink)}
.pc-hg i{display:block;height:80px;border-radius:3px}
.pc-tight .pc-acts li{padding:26px 0}.pc-tight .pc-acts li:first-child{padding-top:26px}
.pc-hw{text-align:right;padding-right:14px;font:600 15px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);padding-bottom:6px}
.pc-s1 sup{font-size:.35em;vertical-align:top;position:relative;top:.35em;margin-left:6px}
.pc-c0{background:#efe6dc}.pc-c1{background:#e6cdcf}.pc-c2{background:#c98b93}.pc-c3{background:#7a2335}.pc-c4{background:#4a0e1a}
.pc-lgd{display:flex;align-items:center;gap:8px;margin-top:22px;font:400 18px var(--sans);color:var(--ink-3)}
.pc-lgd i{display:block;width:34px;height:20px;border-radius:3px}
.pc-lgd span:first-child{margin-right:8px}.pc-lgd span:last-child{margin-left:8px}
"""

CSS += r"""
/* heat map v2 (Jivesh, 27 Nov): green scale, square rounded cells, calmer grid */
.pc-hg{grid-template-columns:270px repeat(12,56px);gap:10px;justify-content:start}
.pc-hg i{height:auto;aspect-ratio:1;width:56px;border-radius:12px}
.pc-hh{text-align:center}
.pc-c0{background:#ebe4d9}.pc-c1{background:#cfe2d6}.pc-c2{background:#9cc4ab}.pc-c3{background:#5f9a78}.pc-c4{background:#3d7357}
.pc-lgd i{width:22px;height:22px;border-radius:6px;aspect-ratio:1}
"""

CSS += r"""
.pc-hg{grid-template-columns:260px repeat(12,52px)}.pc-hg i{width:52px;border-radius:11px}
"""

CSS += r"""
/* ---- 07 Plan, engine slide e1 (field of every store). All classes prefixed e1- ---- */
.e1-f{position:absolute;right:0;top:0}
.e1-svg{position:absolute;left:0;top:0;display:block}
.e1-chip{position:absolute;transform:translate(-50%,-50%);display:flex;align-items:center;justify-content:center;
  width:104px;height:62px;border-radius:31px;background:#fff;border:1.5px solid var(--line)}
.e1-chip img{max-width:68px;max-height:34px;object-fit:contain}
.e1-gl{font:600 15px var(--sans);letter-spacing:.2em;fill:#8f7f81}
.e1-core{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:16px}
.e1-core span{font:600 14px var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--ink-3)}
.e1-l{position:absolute;left:120px;top:250px;width:700px}
.e1-n{font:300 144px/1 var(--serif);letter-spacing:-.02em;color:var(--burg)}
.e1-c{font:400 28px/1.3 var(--sans);color:var(--ink-2);margin:8px 0 36px}
.e1-rows{list-style:none}
.e1-rows li{border-top:1px solid var(--line);padding:24px 0 26px}
.e1-rows b{display:block;font:400 36px/1.15 var(--serif);color:var(--ink)}
.e1-rows span{display:block;font:400 24px/1.4 var(--sans);color:var(--ink-2);margin-top:10px;max-width:640px}
.e1-c sup{font-size:.6em;margin-left:3px}
"""

CSS += r"""
/* ---- 07 Plan, engine slide variant e3 (paper, one-glance machine). All classes prefixed e3- ---- */
.e3-st{position:absolute;left:0;top:0;width:1920px;height:1080px}
.e3-svg{position:absolute;left:0;top:0;width:1920px;height:1080px}
.e3-ln{fill:none;stroke:#7a2335;stroke-opacity:.45;stroke-width:1.4}
.e3-rt{font:600 15px var(--sans);letter-spacing:.18em;fill:#7a2335}
.e3-lede{position:absolute;left:120px;top:226px;font:400 26px/1.3 var(--sans);color:var(--ink-2);max-width:1400px}
.e3-h{position:absolute;top:290px;font:600 16px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--burg-l)}
.e3-hc{text-align:center}
.e3-g{position:absolute}
.e3-g em{display:block;font:600 15px var(--sans);letter-spacing:.1em;text-transform:uppercase;font-style:normal;color:var(--ink-3);margin-bottom:12px;height:18px}
.e3-g>div{display:flex;gap:8px}
.e3-t{width:60px;height:60px;background:#fff;border:1px solid var(--line);border-radius:10px;display:flex;align-items:center;justify-content:center}
.e3-t .ad-lg{max-width:36px;max-height:32px;object-fit:contain}
.e3-tx{width:auto;padding:0 20px;color:var(--ink);font:500 20px var(--sans)}
.e3-o{position:absolute;width:440px}
.e3-o i{position:absolute;left:0;top:7px;font:500 16px var(--sans);letter-spacing:.12em;color:var(--burg-l);font-style:normal}
.e3-o b{display:block;font:400 36px/1.1 var(--serif);color:var(--ink);padding-left:44px}
.e3-o span{display:block;font:400 21px/1.35 var(--sans);color:var(--ink-2);margin-top:8px;padding-left:44px}
.e3-core{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:10px;color:#fff}
.e3-core span{font:600 13px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--rose)}
.e3-band{position:absolute;left:120px;right:120px;top:884px;display:grid;grid-template-columns:1fr 1fr;gap:80px;border-top:1px solid var(--line);padding-top:20px}
.e3-band>div{display:grid;grid-template-columns:170px 1fr;column-gap:24px;align-items:start}
.e3-band b{font:400 32px/1.1 var(--serif);color:var(--burg);grid-column:1;grid-row:1}
.e3-band p{font:400 21px/1.4 var(--sans);color:var(--ink-2);grid-column:2;grid-row:1}
.e3-s{display:none}
"""


CSS += r"""
/* e1 suggested actions list (Jivesh, 27 Nov) */
.e1-rows li.e1-sg{display:block;padding-top:4px}
.e1-sg div{position:relative;padding:12px 0 12px 26px;border-bottom:1px solid var(--line)}
.e1-sg div:last-child{border-bottom:0}
.e1-sg div::before{content:"";position:absolute;left:0;top:22px;width:10px;height:10px;border-radius:50%;background:var(--burg)}
.e1-sg b{display:block;font:500 23px/1.25 var(--sans);color:var(--ink)}
.e1-sg span{display:block;font:400 18px/1.35 var(--sans);color:var(--ink-3);margin-top:3px}
"""

CSS += r"""
/* Official Locus lockup: --h is the cap size the old typed wordmark used; the stacked lockup is drawn taller. */
.lockup{display:inline-flex;align-items:center;height:auto;gap:0;color:var(--burg);--lk-sub:var(--ink)}
.lockup svg{height:calc(var(--h)*1.9);width:auto;display:block}
.dark .lockup,.cover .lockup,.section .lockup,.cx-hub .lockup,.dark .pnum .lockup{color:#fff;--lk-sub:#fff}
"""

CSS += r"""
.brand-logo{display:block}
.cover-logos .brand-logo{display:inline-block}
.nm-t td{font:400 24px/1.3 var(--sans);vertical-align:middle}
.nm-t td.wash{background:rgba(74,14,26,.07);color:var(--burg);font-weight:600}
.nm-t .nm-none{font-weight:400;color:var(--ink-3)}
.nm-t th{text-align:left;padding-left:14px}.nm-t td{text-align:left;padding:14px}
"""
CSS += r"""
/* ---- later additions: solid colours only, hairline rules, deck palette */
.brand-w{filter:brightness(0) invert(1)}
.hb-2{display:grid;grid-template-columns:1fr 1fr;gap:0 56px}
.panel.sm .hb{grid-template-columns:170px 1fr 40px;margin:9px 0;gap:14px}.panel.sm .hb-l{font-size:20px}.panel.sm .hb-v{font-size:20px}
.panel.sm .hb-t{height:20px}.panel.sm .panel-h{margin-bottom:18px}
.cr-list{display:flex;flex-direction:column}
.cr{display:grid;grid-template-columns:240px 430px 1fr;align-items:baseline;gap:30px;padding:17px 0;border-top:1px solid var(--ink)}
.cr:last-child{border-bottom:1px solid var(--ink)}
.cr b{font:400 72px/1 var(--serif);color:var(--burg);text-align:right}.cr-t{font:500 38px var(--serif)}.cr-d{font:400 26px/1.35 var(--sans);color:var(--ink-2)}
/* store finder */
.cap{max-width:1000px}
.cs-row{display:grid;grid-template-columns:50px 260px 1fr;align-items:center;padding:16px 0;border-bottom:1px solid var(--line);font:500 26px var(--sans)}
.cs-row.cs-bad{color:var(--bad)}.cs-q{font:500 34px var(--serif)}.cs-r{font:400 24px var(--sans);color:var(--ink-2)}.cs-bad .cs-r{color:var(--bad)}
.cs-pin{margin-top:34px;font:400 21px/1.4 var(--sans);color:var(--ink-3)}
.pv-y{color:var(--good);font:600 28px var(--sans)}.pv-n{color:var(--bad);font:600 28px var(--sans)}
.sw-cols{grid-template-columns:1000px 1fr;gap:50px}
.sw-t{width:100%;border-spacing:0;font-size:21px}.sw-t th{font:600 15px var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);text-align:left;padding:0 10px 12px;border-bottom:1px solid var(--ink)}
.sw-t td{padding:14px 10px;text-align:left;font:500 20px var(--sans)}.sw-t td.city{font:600 23px var(--sans)}
.wash{background:rgba(74,14,26,.07)!important;color:var(--burg)}
.sw-note{margin-top:26px;font-size:22px}
.sw-pair{display:flex;gap:30px}
.sw-pair figure{width:285px}.crop{overflow:hidden;border:1px solid var(--line);border-radius:6px;background:#fff}.crop img{display:block;max-width:none}
figcaption{margin-top:12px;font:400 20px/1.35 var(--sans);color:var(--ink-2)}figcaption b{display:block;font:600 22px var(--sans);color:var(--ink)}
.dg-h{font:600 20px var(--sans);color:var(--ink-3);margin-bottom:22px}
.dg-row{display:grid;grid-template-columns:420px 1fr;align-items:center;gap:30px;padding:16px 0;border-top:1px solid var(--line)}
.dg-row:first-of-type{border-top:1px solid var(--ink)}
.dg-l b{display:block;font:400 62px/1 var(--serif);color:var(--burg)}.dg-l span{font:500 23px var(--sans);color:var(--ink-2)}
.dg-d{display:flex;flex-wrap:wrap;gap:8px}.dg-d i{width:26px;height:26px;border-radius:50%;background:var(--ink-3)}
.dg-d i.good{background:var(--good)}.dg-d i.warn{background:var(--warn)}.dg-d i.bad{background:var(--bad)}
.dg-note{margin-top:36px;font-size:22px}
.rb{display:grid;grid-template-columns:200px 1fr;align-items:center;gap:14px;margin:9px 0}
.rb-l{font:500 21px var(--sans)}.rb-b>div{display:flex;align-items:center;gap:12px;height:15px;margin:3px 0}
.rb-b i{display:block;height:13px}.rb-b i.g{background:var(--burg)}.rb-b i.s{background:var(--rose)}
.rb-b b{font:500 16px var(--sans);color:var(--ink-2)}
.rb-key{display:flex;gap:30px;font:500 19px var(--sans);color:var(--ink-2);margin-bottom:10px}.rb-key i{display:inline-block;width:18px;height:14px;margin-right:8px}
.rb-key i.g{background:var(--burg)}.rb-key i.s{background:var(--rose)}
.rb-total{display:flex;align-items:baseline;gap:14px;margin-top:20px;padding-top:16px;border-top:1px solid var(--ink);font:500 21px var(--sans)}
.rb-total b{font:400 44px var(--serif);color:var(--burg)}.rb-total em{font-style:normal;color:var(--ink-3);margin-right:22px}.rb-total span{margin-right:auto}
.rb-pair figure{margin-bottom:22px}.rb-pair .shot{width:500px}.rb-pair figcaption{margin-top:8px}
/* store pages */
.pb{display:grid;grid-template-columns:360px 1fr 70px;align-items:center;gap:20px;padding:15px 0;border-bottom:1px solid var(--line)}
.pb-l{font:500 23px var(--sans)}.pb-v{font:400 34px var(--serif);text-align:right;color:var(--burg)}
.pb-t{display:flex;height:18px;background:var(--paper-2)}.pb-t i{display:block;height:100%;background:var(--burg)}
.pb-t.seg i.ok{background:var(--good)}.pb-t.seg i.bad{background:var(--bad)}.pb-t.seg i.no{background:var(--warn)}
.pb-key{display:flex;gap:28px;font:500 18px var(--sans);color:var(--ink-2);padding:12px 0 0 380px}.pb-key i{display:inline-block;width:14px;height:14px;margin-right:8px}
.pb-key i.ok{background:var(--good)}.pb-key i.bad{background:var(--bad)}.pb-key i.no{background:var(--warn)}
.mk-t{width:100%;border-spacing:0}.mk-t th{font:600 15px var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);text-align:left;padding:0 10px 12px;border-bottom:1px solid var(--ink)}
.mk-t td{text-align:left;padding:13px 10px;font:500 20px var(--sans)}.mk-t td.city{font:600 22px var(--sans)}
.code-h{font:600 20px var(--sans);color:var(--ink-3);margin-bottom:14px}
.code{border:1.5px solid var(--ink);border-radius:6px;padding:28px 32px;font:400 21px/1.7 ui-monospace,Menlo,monospace;white-space:pre-wrap;word-break:break-word;background:#fff}
.code mark{background:rgba(74,14,26,.12);color:var(--burg);padding:1px 4px}
.sp{display:grid;grid-template-columns:230px 1fr 70px 110px 190px;align-items:center;gap:18px;padding:15px 0;border-bottom:1px solid var(--line)}
.sp-head{border-bottom:1px solid var(--ink);padding:0 0 10px}.sp-head span{font:600 15px var(--sans);letter-spacing:.04em;color:var(--ink-3)}
.sp-n{font:500 23px var(--sans)}.sp-t{height:12px;background:var(--paper-2)}.sp-t i{display:block;height:100%}
.sp-v{font:400 40px var(--serif);text-align:right}.sp-c{font:400 28px var(--serif);color:var(--ink-3);text-align:center}.sp-l{font:500 22px var(--sans);color:var(--ink-2)}
.sp-key{margin-top:22px;font:400 21px var(--sans);color:var(--ink-3)}
.sp-why{margin-top:22px;display:flex;flex-direction:column;gap:6px}.sp-why b{font:600 19px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--burg-l)}.sp-why span{font:400 25px/1.4 var(--sans);color:var(--ink)}
/* google listings */
.fd-list{display:flex;flex-direction:column}.fd-list .fd{padding:22px 0}.fd-list .fd span{font-size:31px}.fd-list .fd i{width:48px;height:48px;font-size:24px;flex:none}
.cc-h{font:400 26px var(--sans);color:var(--ink-2);margin-bottom:18px}.cc-h b{font:400 56px var(--serif);color:var(--burg);margin-right:8px}
.cc{width:100%;height:auto}.cc-g{stroke:var(--line);stroke-width:1}.cc-t{font:400 15px var(--sans);fill:var(--ink-3)}.cc-l{font:500 14px var(--sans);fill:var(--ink)}
.wb-h{font:600 20px var(--sans);color:var(--ink-3);margin-bottom:18px}
.wb{display:grid;grid-template-columns:200px 1fr;align-items:baseline;padding:30px 0;border-top:1px solid var(--line)}.wb:first-of-type{border-top:1px solid var(--ink)}
.wb b{font:400 110px/1 var(--serif);color:var(--burg);text-align:right;padding-right:50px}
.wb span{display:block;font:500 38px var(--serif)}.wb em{display:block;font:400 25px/1.4 var(--sans);font-style:normal;color:var(--ink-2);margin-top:8px}
.wb.good b{color:var(--good)}
/* search */
.mr-t td.mr,.mr-t th{text-align:center}
.os-top.dir{background:rgba(74,14,26,.07);color:var(--burg)}.os2 td.os-top{font:500 20px var(--sans)}.os2{font-size:20px}
.os2 th{font:600 17px var(--sans);text-align:center}.os2 tr.sub th{font:500 15px var(--sans);color:var(--ink-3)}
.os2 td.mr{font-size:17px;padding:8px 6px}.os2 td.city{font-size:22px}
.tk p{font:400 26px/1.45 var(--sans);color:var(--ink);padding:18px 0;border-top:1px solid var(--line)}
/* ai */
.cx-hit{background:rgba(74,14,26,.08)}
.ai-fn{margin-top:20px;font:400 19px/1.4 var(--sans);color:var(--ink-3)}
.as-row{display:grid;grid-template-columns:520px 1fr 1fr;gap:40px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line)}
.as-head{border-bottom:1px solid var(--ink);padding-top:0}.as-head .ai-lh{display:flex;gap:12px;align-items:center;font:600 24px var(--sans)}
.as-q{font:500 27px/1.25 var(--serif)}.as-dots{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:8px}
.as-dots i,.as-key i{display:inline-block;width:24px;height:24px;border-radius:50%;background:var(--paper-2);border:1.5px solid var(--line)}
.as-dots i.on,.as-key i.on{background:var(--burg);border-color:var(--burg)}
.as-d em{font:400 20px var(--sans);font-style:normal;color:var(--ink-2)}
.as-key{display:flex;gap:40px;margin-top:26px;font:500 20px var(--sans);color:var(--ink-2)}.as-key i{margin-right:10px;vertical-align:-5px}
/* plan */
.rc-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0 70px}
.rc{border-top:1px solid var(--ink);padding:26px 0 50px}.rc b{display:block;font:400 130px/1 var(--serif);color:var(--burg);letter-spacing:-.02em}
.rc span{display:block;font:400 27px/1.35 var(--sans);color:var(--ink-2);margin-top:16px;max-width:460px}
.fx-t{width:100%;border-spacing:0}.fx-t th{font:600 16px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);text-align:left;padding:0 18px 14px 0;border-bottom:1px solid var(--ink)}
.fx-t td{vertical-align:top;padding:22px 30px 22px 0;border-bottom:1px solid var(--line);font:400 23px/1.4 var(--sans);color:var(--ink-2)}
.fx-t td.fx-n{font:300 44px/1 var(--serif);color:var(--rose);width:70px}.fx-t td.fx-f{font:500 29px/1.2 var(--serif);color:var(--burg);width:420px}.fx-t td.fx-m{color:var(--ink);width:380px}
.ph-grid.four{grid-template-columns:repeat(4,1fr);margin-top:30px}.ph-grid.four .ph-t{font-size:48px}.ph-grid.four li{font-size:23px}
.ph-grid.four .ph{padding-right:34px}
.apx-c{columns:2;column-gap:80px;list-style:none}.apx-c li{break-inside:avoid;font:400 21px/1.35 var(--sans);color:var(--ink-2);padding:7px 0;border-bottom:1px solid var(--line)}.apx-c b{color:var(--ink);font-weight:600;margin-right:6px}
"""

CSS += r"""
.os2 td.mr{font:600 20px var(--sans);padding:8px 6px}.os2 td.mr.warn{color:var(--warn)}
.wb.warn span{color:var(--ink)}
.ev-grid.ev-2 .ev-f{grid-template-columns:250px 1fr}
"""

CSS += r"""
.ai-g td.city{font:400 23px/1.2 var(--serif);padding:9px 12px}.ai-g td.mr{white-space:nowrap;font-size:26px;padding:9px 6px}
.ai-g th{padding-bottom:12px}
"""

CSS += r"""
.fx-t td{padding:15px 30px 15px 0;font-size:22px;line-height:1.35}.fx-t td.fx-f{font-size:28px}.fx-t td.fx-n{font-size:40px}
"""

CSS += r"""
.fx-t td{padding:11px 24px 11px 0}.fx-t td.fx-f{width:400px}.fx-t td.fx-m{width:440px}
"""

CSS += r"""
/* ---- kit: text wordmark when a deck has no logo file yet (BRAND_LOGO = None); replace with the official logo */
.brand-word{display:inline-block;font:500 1em/1 var(--serif);letter-spacing:-.01em;color:var(--burg);white-space:nowrap}
.brand-word.brand-w{filter:none;color:#fff}
"""
CSS += r"""
/* ---- kit: nine or more contents entries fit the slide (at the default spacing the 9th fell below the page edge) */
.toc:has(li:nth-child(9)) li{padding:10px 0}
"""
