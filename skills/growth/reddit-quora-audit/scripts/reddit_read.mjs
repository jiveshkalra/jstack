// Reads one Reddit thread by direct URL (JOB.url) into JOB.out. Run by audit.py, which fills __JOB__.
// Read-only: never clicks vote, join, reply or follow. A CAPTCHA or block page is reported, never solved.
const fs = await import("node:fs/promises");
const JOB = __JOB__;
const task = await taskSpace(JOB.space || "audit-reddit");
const page = task.page("p1");
await page.goto(JOB.url, { timeout: 45000 });
await page.waitForTimeout(4000 + Math.random() * 2000);
try { await page.mouse.move(600, 400); for (let k = 0; k < 3; k++) { await page.mouse.wheel(0, 500 + Math.random() * 500); await page.waitForTimeout(1500 + Math.random() * 2500); } } catch (e) {}
const d = await page.evaluate(() => {
  const p = document.querySelector("shreddit-post");
  const head = document.body.innerText.slice(0, 3000);
  if (!p) return { blocked: true, reason: /captcha|humanity|are you a human|whoa there|blocked/i.test(head) ? "captcha or block page" : "no post on page", pageUrl: location.href, head: head.slice(0, 300) };
  const cs = [...document.querySelectorAll("shreddit-comment")].map((c) => ({ a: c.getAttribute("author"), s: c.getAttribute("score"), depth: c.getAttribute("depth"), t: (c.querySelector('[slot="comment"]') || {}).innerText || "" }));
  return { title: p.getAttribute("post-title"), score: p.getAttribute("score"), cc: p.getAttribute("comment-count"), ts: p.getAttribute("created-timestamp"), sub: p.getAttribute("subreddit-prefixed-name"), body: (p.querySelector('[slot="text-body"]') || {}).innerText || "", cs };
});
await fs.writeFile(JOB.out, JSON.stringify(d, null, 1));
console.log(d.blocked ? "BLOCKED" : "OK", JOB.url);
