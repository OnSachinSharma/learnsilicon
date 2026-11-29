const {chromium}=require('playwright');(async()=>{const [h,pdf]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage();await p.goto('file://'+h);await p.waitForTimeout(400);
await p.pdf({path:pdf,printBackground:true,preferCSSPageSize:true});await b.close()})()
