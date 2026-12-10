// One Google results page for JOB.query; writes JOB.out. Run by audit.py (it fills __JOB__).
// Parser proven on 150+ queries on 9 Dec 2026: organic ranks, AI Overview, forum box, People also ask.
const fs = await import("node:fs/promises");
const JOB = __JOB__;
const task = await taskSpace(JOB.space || "audit-google");
const page = task.page("p1");
const url = "https://www.google.com/search?q=" + encodeURIComponent(JOB.query).replace(/%20/g,"+") + "&pws=0&gl=" + (JOB.gl||"in") + "&hl=" + (JOB.hl||"en") + "";
await page.goto(url, {timeout: 45000});
await page.waitForTimeout(2500);
try { await page.mouse.move(600, 400); await page.mouse.wheel(0, 700); await page.waitForTimeout(1200); } catch (e) {}
const r = await page.evaluate((offset) => {
  const pageUrl = location.href;
  const bodyStart = document.body.innerText.slice(0, 4000);
  const blocked = /\/sorry\//.test(pageUrl) || /unusual traffic|not a robot|Our systems have detected/i.test(bodyStart);
  const markers = [[/^AI Overview/i,'aio'],[/^Discussions and forums|^Perspectives|^Forums$/i,'forum-box'],[/^People also ask/i,'paa'],[/^Sponsored/i,'ad'],[/^(Top stories|Videos|Short videos|Images|Things to know|Related searches|People also search|Products|Places|Web results|Twitter|Latest from)/i,'other']];
  const canon = (u) => {
    try {
      const x = new URL(u); const h = x.hostname.replace(/^www\./,'');
      if (/(^|\.)reddit\.com$/.test(h)) {
        const m = x.pathname.match(/^(\/r\/[^/]+\/comments\/[a-z0-9]+(?:\/[^/]*)?)/i);
        return {platform:'reddit', url:'https://www.reddit.com' + (m ? m[1].replace(/\/?$/,'/') : x.pathname)};
      }
      if (/(^|\.)quora\.com$/.test(h)) {
        const p = x.pathname.replace(/\/(answers?|share)\/.*$/,'');
        return {platform:'quora', url:'https://www.quora.com' + p};
      }
    } catch (e) {}
    return null;
  };
  const organicAll = []; const rows = []; let section = 'organic'; let org = 0; const seen = new Set();
  const sel = '[role=heading], h3, a[href*="reddit.com"], a[href*="quora.com"]';
  for (const el of document.querySelectorAll(sel)) {
    const a = el.tagName === 'A' ? el : el.closest('a');
    if (el.tagName === 'H3' && a) {
      org++; section = 'organic';
      const c = canon(a.href);
      organicAll.push({rank: offset + org, url: a.href.slice(0,200), title: el.innerText.trim().slice(0,160)});
      if (c) { const k = 'o|'+c.url; if (!seen.has(k)) { seen.add(k); rows.push({block:'organic', rank: offset + org, url:c.url, platform:c.platform, title: el.innerText.trim().slice(0,160)}); } }
      continue;
    }
    if (el.getAttribute('role') === 'heading' && !a) {
      if (!el.getClientRects().length) continue; // collapsed "People also ask" answers carry a hidden "AI Overview" heading
      const t = el.innerText.trim();
      for (const [re, s] of markers) if (re.test(t)) { section = s; break; }
      continue;
    }
    if (el.tagName === 'A') {
      if (el.querySelector('h3')) continue; // the organic h3 handles this anchor
      const c = canon(el.href); if (!c) continue;
      if (section === 'organic') continue; // sub-links of an organic result
      const blk = section === 'forum-box' ? 'forum-box' : section === 'aio' ? 'aio' : section === 'paa' ? 'paa' : 'other-' + section;
      const k = blk + '|' + c.url; if (seen.has(k)) { 
        const prev = rows.find(r => r.block===blk && r.url===c.url); const t0 = (el.innerText||'').trim().split('\n')[0]; if (prev && t0.length>prev.title.length && t0.length>8 && !/^(More|\d+ answers?)$/.test(t0)) prev.title = t0.slice(0,160); continue; }
      seen.add(k);
      rows.push({block: blk, rank: null, url: c.url, platform: c.platform, title: ((el.innerText||'').trim().split('\n')[0] || '').slice(0,160)});
    }
  }
  const hasAio = !![...document.querySelectorAll('[role=heading]')].find(h => /^AI Overview/i.test(h.innerText.trim()));
  return {pageUrl, blocked, hasAio, organicCount: org, organicAll, rows};
}, 0);
r.job = JOB; r.seen_at = new Date().toISOString();
await fs.writeFile(JOB.out, JSON.stringify(r, null, 1));
console.log("ok", r.blocked, r.organicCount, r.rows.length);
