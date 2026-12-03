const out="/tmp/audit/out/screenshots/";
const task = await taskSpace("audit-reddit");
const page = task.page("p1");
const tidy = (keepRe) => {
  const hide = sel => document.querySelectorAll(sel).forEach(e=>e.style.display="none");
  hide("reddit-header-large, header, reddit-sidebar-nav, #left-sidebar-container, left-nav-top-section, #right-sidebar-container, aside, shreddit-async-loader, shreddit-comments-sort-dropdown, shreddit-ad-post, shreddit-comments-page-ad, [id*='ad-'], [data-testid*='ad'], shreddit-gallery-carousel, [slot='post-media-container'], [slot='credit-bar'], [slot='post-body-text-ad']");
  if (keepRe) document.querySelectorAll("shreddit-comment").forEach(c=>{ const t=c.querySelector('[slot="comment"]')?.textContent||""; if(!new RegExp(keepRe,"i").test(t)) c.style.display="none"; });
  window.scrollTo(0,0);
};
const R="https://www.reddit.com/r/";
// EDIT: [file name, thread URL, regex of brand names to keep in comments or null to keep all]
const jobs=[
 ["reddit_01_<slug>.png",R+"<subreddit>/comments/<id>/<slug>/",null],
];
for (const [f,u,re] of jobs){
  try{
    await page.goto(u); await page.waitForTimeout(6000+Math.random()*2000);
    await page.evaluate(()=>window.scrollBy(0,400)); await page.waitForTimeout(2500);
    await page.evaluate(tidy, re); await page.waitForTimeout(1500);
    await page.screenshot({path: out+f, fullPage:true}); console.log("OK",f);
  }catch(e){ console.log("FAIL",f,String(e.message).slice(0,80)); break; }
  await page.waitForTimeout(55000+Math.random()*25000);
}
console.log("DONE");
