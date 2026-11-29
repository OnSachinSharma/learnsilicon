const {chromium}=require('playwright');(async()=>{const [h,pdf,png]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1123,height:794},deviceScaleFactor:1});await p.goto('file://'+h);await p.waitForTimeout(500);
await p.pdf({path:pdf,preferCSSPageSize:true,printBackground:true});
const els=await p.$$('.page');
for(let i=0;i<els.length;i++){await els[i].screenshot({path:png.replace('.png',`-p${i+1}.png`)});}
await b.close()})()
