// Reads one Quora question page by direct URL (JOB.url) into JOB.out. Run by audit.py, which fills __JOB__.
// Read-only. A sign-in wall or CAPTCHA is reported as blocked, never solved.
const fs = await import("node:fs/promises");
const JOB = __JOB__;
const task = await taskSpace(JOB.space || "audit-quora");
const page = task.page("p1");
await page.goto(JOB.url, { timeout: 45000 });
await page.waitForTimeout(5000 + Math.random() * 2000);
try { await page.mouse.move(600, 400); for (let k = 0; k < 3; k++) { await page.mouse.wheel(0, 500 + Math.random() * 500); await page.waitForTimeout(2000 + Math.random() * 2500); } } catch (e) {}
const d = await page.evaluate(() => {
  const txt = document.body.innerText;
  const title = document.querySelector("h1")?.innerText || document.title;
  if (/captcha|are you a human|unusual traffic/i.test(txt.slice(0, 2000)) || txt.length < 400) return { blocked: true, pageUrl: location.href, head: txt.slice(0, 300) };
  return { title, url: location.href, txt: txt.slice(0, 12000) };
});
await fs.writeFile(JOB.out, JSON.stringify(d, null, 1));
console.log(d.blocked ? "BLOCKED" : "OK", JOB.url);
