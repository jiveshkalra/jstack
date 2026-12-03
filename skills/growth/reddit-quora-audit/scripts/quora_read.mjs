const fs = await import("node:fs/promises");
// EDIT: question URLs from quora_search output (strip ?topAns=...)
const urls=[
"https://www.quora.com/<question-slug>"];
let done={}; try{done=JSON.parse(await fs.readFile("/tmp/audit/qthreads.json","utf8"));}catch{}
const task = await taskSpace("audit-quora");
const page = task.page("p1");
for(const u of urls){
  if(done[u])continue;
  try{
    await page.goto(u); await page.waitForTimeout(5000+Math.random()*2000);
    for(let k=0;k<3;k++){await page.evaluate(()=>window.scrollBy(0,500+Math.random()*500));await page.waitForTimeout(2000+Math.random()*2500);}
    const d=await page.evaluate(()=>({title:document.querySelector('h1')?.innerText||document.title,url:location.href,txt:document.body.innerText.slice(0,9000)}));
    done[u]=d; console.log("OK",u.slice(0,80),d.txt.length);
  }catch(e){console.log("FAIL",u,String(e.message).slice(0,80));break;}
  await fs.writeFile("/tmp/audit/qthreads.json",JSON.stringify(done,null,1));
  await page.waitForTimeout(30000+Math.random()*30000);
}
console.log("DONE");
