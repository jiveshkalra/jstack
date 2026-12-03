const fs = await import("node:fs/promises");
const task = await taskSpace("audit-reddit");
const page = task.page("p1");
// EDIT: 6 to 8 phrases (brand name, "<brand> review legit", category + "worth it", competitors, the common complaint)
const qs=["<brand>","<brand> review legit","<category> worth it India","<competitor> vs <brand>"];
const out={};
for (const q of qs){
  try{
  await page.goto("https://www.reddit.com/search/?q="+encodeURIComponent(q)+"&type=posts&sort=relevance&t=year");
  await page.waitForTimeout(6000+Math.random()*3000);
  await page.evaluate(()=>window.scrollBy(0,600));
  await page.waitForTimeout(3000);
  const r=await page.evaluate(()=>[...document.querySelectorAll('a[href*="/comments/"]')].map(a=>[a.href.split('?')[0],(a.textContent||"").trim().slice(0,110)]).filter(x=>x[1]));
  out[q]=[...new Map(r).entries()].slice(0,25);
  console.log("Q:",q,out[q].length);
  }catch(e){console.log("FAIL",q,String(e.message).slice(0,80));break;}
  await fs.writeFile("/tmp/audit/cands.json",JSON.stringify(out,null,1));
  await page.waitForTimeout(60000+Math.random()*30000);
}
console.log("DONE");
