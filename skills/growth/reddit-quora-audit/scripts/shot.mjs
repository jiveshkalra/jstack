// One tidy screenshot of a Reddit thread or Quora question (JOB.url -> JOB.out). Run by audit.py.
// The browser profile may be signed in: hide account chrome, sidebars, ads and media before capturing.
// JOB.keep: regex of brand names; Reddit comments that name none are hidden in long threads.
const JOB = __JOB__;
const task = await taskSpace(JOB.space || (JOB.site === "quora" ? "audit-quora" : "audit-reddit"));
const page = task.page("p1");
await page.goto(JOB.url, { timeout: 45000 });
await page.waitForTimeout(6000 + Math.random() * 2000);
await page.evaluate(({ keep, site }) => {
  const hide = (sel) => document.querySelectorAll(sel).forEach((e) => (e.style.display = "none"));
  if (site === "quora") {
    hide("header, [class*='SiteHeader'], [class*='Sidebar'], [class*='Ad'], [class*='Promoted'], [class*='TopBar'], [role='banner'], iframe");
    // Signed-out Quora puts related questions and display ads in a right column: hide it, and hide sponsored answer cards.
    document.querySelectorAll("div").forEach((e) => { const r = e.getBoundingClientRect(); if (r.left > window.innerWidth * 0.6 && r.width < window.innerWidth * 0.4 && r.height > 200) e.style.display = "none"; });
    document.querySelectorAll("div").forEach((e) => { if (/^(Sponsored by|Promoted by)/.test((e.innerText || "").trim()) && e.innerText.length < 1500) e.style.display = "none"; });
  } else {
    hide("reddit-header-large, header, reddit-sidebar-nav, #left-sidebar-container, left-nav-top-section, #right-sidebar-container, aside, shreddit-async-loader, shreddit-comments-sort-dropdown, shreddit-ad-post, shreddit-comments-page-ad, [id*='ad-'], [data-testid*='ad'], shreddit-gallery-carousel, [slot='post-media-container'], [slot='credit-bar'], [slot='post-body-text-ad']");
    if (keep) document.querySelectorAll("shreddit-comment").forEach((c) => { const t = c.querySelector('[slot="comment"]')?.textContent || ""; if (!new RegExp(keep, "i").test(t)) c.style.display = "none"; });
  }
  window.scrollTo(0, 0);
}, { keep: JOB.keep || null, site: JOB.site });
await page.waitForTimeout(1500);
await page.screenshot({ path: JOB.out, fullPage: true });
console.log("OK", JOB.out);
