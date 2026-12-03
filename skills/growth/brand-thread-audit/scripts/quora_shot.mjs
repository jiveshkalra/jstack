const out="/tmp/audit/out/screenshots/";
// EDIT: [file name, question URL]
const jobs=[["quora_01_<slug>.png","https://www.quora.com/<question-slug>"]];
const task = await taskSpace("audit-quora");
const page = task.page("p1");
const tidy=(kill)=>{
  // hide fixed/sticky bars (top nav, side rails), ad blocks, and anything by promoted/sponsored
  document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e); if((s.position==='fixed'||s.position==='sticky')) e.style.display='none';});
  document.querySelectorAll('[class*="ad_"],[id*="ad"],aside,[role="complementary"],header,nav').forEach(e=>e.style.display='none');
  window.scrollTo(0,0);
};
for(const [f,u] of jobs){
  try{
    await page.goto(u); await page.waitForTimeout(6000+Math.random()*2000);
    for(let k=0;k<2;k++){await page.evaluate(()=>window.scrollBy(0,500));await page.waitForTimeout(2000);}
    await page.evaluate(tidy); await page.waitForTimeout(1500);
    await page.screenshot({path:out+f,fullPage:false}); console.log("OK",f);
  }catch(e){console.log("FAIL",f,String(e.message).slice(0,80));break;}
  await page.waitForTimeout(35000+Math.random()*25000);
}
console.log("DONE");
