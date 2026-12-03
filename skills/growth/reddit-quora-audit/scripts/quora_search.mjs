const fs = await import("node:fs/promises");
const task = await taskSpace("audit-quora");
const page = task.page("p1");
// EDIT: [phrase, "year" or "all"]
const qs=[["<brand>","year"],["<brand> review","all"]];
const out={};
for (const [q,t] of qs){
  try{
  await page.goto("https://www.quora.com/search?q="+encodeURIComponent(q)+(t==="year"?"&time=year":"")+"&type=question");
  await page.waitForTimeout(6000+Math.random()*3000);
  for(let k=0;k<3;k++){await page.evaluate(()=>window.scrollBy(0,600+Math.random()*400));await page.waitForTimeout(2500+Math.random()*2000);}
  const r=await page.evaluate(()=>[...document.querySelectorAll('a')].map(a=>[a.href.split('?')[0],(a.innerText||'').trim().replace(/\s+/g,' ').slice(0,140)]).filter(x=>x[1].length>20&&/quora\.com\/[A-Za-z0-9-]{20,}/.test(x[0])&&!x[0].includes('/profile/')));
  out[q+"|"+t]=[...new Map(r).entries()];
  console.log("Q:",q,t,out[q+"|"+t].length);
  }catch(e){console.log("FAIL",q,String(e.message).slice(0,80));break;}
  await fs.writeFile("/tmp/audit/qcands.json",JSON.stringify(out,null,1));
  await page.waitForTimeout(40000+Math.random()*30000);
}
console.log("DONE");
