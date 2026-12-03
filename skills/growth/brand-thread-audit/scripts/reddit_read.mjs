const fs = await import("node:fs/promises");
const picks = JSON.parse(await fs.readFile("/tmp/audit/picks.json","utf8"));
let done = {};
try { done = JSON.parse(await fs.readFile("/tmp/audit/threads.json","utf8")); } catch {}
const task = await taskSpace("audit-reddit");
const page = task.page("p1");
for (const u of picks) {
  if (done[u]) continue;
  try {
    await page.goto(u);
    await page.waitForTimeout(5000); for (let k=0;k<4;k++){ await page.evaluate(()=>window.scrollBy(0, 500+Math.random()*600)); await page.waitForTimeout(2500+Math.random()*3500); }
    const d = await page.evaluate(()=>{
      const p=document.querySelector('shreddit-post');
      if(!p) return null;
      const cs=[...document.querySelectorAll('shreddit-comment')].map(c=>({a:c.getAttribute('author'),s:c.getAttribute('score'),depth:c.getAttribute('depth'),t:((c.querySelector('[slot="comment"]')||{}).innerText||'')}));
      return {title:p.getAttribute('post-title'),score:p.getAttribute('score'),cc:p.getAttribute('comment-count'),ts:p.getAttribute('created-timestamp'),sub:p.getAttribute('subreddit-prefixed-name'),author:p.getAttribute('author'),body:((p.querySelector('[slot="text-body"]')||{}).innerText||''),cs};
    });
    if(!d){ console.log("NOPOST", u); break; }
    done[u]=d;
    console.log("OK", u, d.ts, d.cs.length);
  } catch(e) { console.log("FAIL", u, String(e.message).slice(0,80)); break; }
  await fs.writeFile("/tmp/audit/threads.json", JSON.stringify(done,null,1));
  await page.waitForTimeout(45000+Math.random()*45000);
}
console.log("DONE", Object.keys(done).length);
