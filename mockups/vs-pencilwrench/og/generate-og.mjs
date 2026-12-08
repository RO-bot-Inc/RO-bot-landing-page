import { chromium } from 'playwright';
import fs from 'fs';
const dir='/private/tmp/claude-501/s/780293948828/scratchpad/og/';
const b64=f=>fs.readFileSync(dir+f).toString('base64');
const W=`data:image/svg+xml;base64,${b64('horizontal-white.svg')}`, K=`data:image/svg+xml;base64,${b64('horizontal-black.svg')}`, G=`data:image/webp;base64,${b64('story-grade.webp')}`;
const head=`<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;800&display=swap" rel="stylesheet"><style>*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;font-family:'DM Sans',sans-serif;overflow:hidden}</style>`;
const V={
'2a-scorecard-black':`<div style="height:630px;background:#000000;color:#ffffff;padding:64px 80px;display:flex;flex-direction:column;justify-content:space-between">
 <img src="${W}" style="height:40px;align-self:flex-start">
 <h1 style="font-size:76px;line-height:1.02;font-weight:800;letter-spacing:-.02em">TenthGear vs Pencilwrench</h1>
 <div style="display:grid;grid-template-columns:300px 1fr 130px;gap:22px 28px;align-items:center;font-size:32px;font-weight:700">
  <span>TenthGear</span><div style="height:28px;border-radius:14px;background:#333132"><div style="width:${18/22*100}%;height:100%;border-radius:14px;background:#ffffff"></div></div><span style="text-align:right">18 / 22</span>
  <span style="color:#9b9799">Pencilwrench</span><div style="height:28px;border-radius:14px;background:#333132"><div style="width:${9/22*100}%;height:100%;border-radius:14px;background:#9b9799"></div></div><span style="text-align:right;color:#9b9799">9 / 22</span>
 </div>
 <p style="font-size:24px;color:#9b9799">22 features compared, sources linked &middot; tenthgear.ai</p></div>`,
'2b-scorecard-charcoal':`<div style="height:630px;background:#333132;color:#ffffff;padding:64px 80px;display:flex;flex-direction:column;justify-content:space-between">
 <img src="${W}" style="height:40px;align-self:flex-start">
 <h1 style="font-size:76px;line-height:1.02;font-weight:800;letter-spacing:-.02em">TenthGear vs Pencilwrench</h1>
 <div style="display:grid;grid-template-columns:300px 1fr 130px;gap:22px 28px;align-items:center;font-size:32px;font-weight:700">
  <span>TenthGear</span><div style="height:28px;border-radius:14px;background:#000000"><div style="width:${18/22*100}%;height:100%;border-radius:14px;background:#ffffff"></div></div><span style="text-align:right">18 / 22</span>
  <span style="color:#dedcdd">Pencilwrench</span><div style="height:28px;border-radius:14px;background:#000000"><div style="width:${9/22*100}%;height:100%;border-radius:14px;background:#9b9799"></div></div><span style="text-align:right;color:#dedcdd">9 / 22</span>
 </div>
 <p style="font-size:24px;color:#dedcdd">22 features compared, sources linked &middot; tenthgear.ai</p></div>`,
'2c-scorecard-white':`<div style="height:630px;background:#ffffff;color:#000000;padding:64px 80px;display:flex;flex-direction:column;justify-content:space-between">
 <img src="${K}" style="height:40px;align-self:flex-start">
 <h1 style="font-size:76px;line-height:1.02;font-weight:800;letter-spacing:-.02em">TenthGear vs Pencilwrench</h1>
 <div style="display:grid;grid-template-columns:300px 1fr 130px;gap:22px 28px;align-items:center;font-size:32px;font-weight:700">
  <span>TenthGear</span><div style="height:28px;border-radius:14px;background:#dedcdd"><div style="width:${18/22*100}%;height:100%;border-radius:14px;background:#000000"></div></div><span style="text-align:right">18 / 22</span>
  <span style="color:#333132">Pencilwrench</span><div style="height:28px;border-radius:14px;background:#dedcdd"><div style="width:${9/22*100}%;height:100%;border-radius:14px;background:#9b9799"></div></div><span style="text-align:right;color:#333132">9 / 22</span>
 </div>
 <p style="font-size:24px;color:#333132">22 features compared, sources linked &middot; tenthgear.ai</p></div>`,
};
const br=await chromium.launch(); const p=await br.newPage({viewport:{width:1200,height:630}});
for(const [k,h] of Object.entries(V)){ await p.setContent(head+h,{waitUntil:'networkidle'}); await p.screenshot({path:dir+`og-${k}.png`}); }
// sheet: each at feed size (552px wide) with label
const imgs=Object.keys(V).map(k=>`<div><p style="font:600 18px DM Sans;margin:0 0 8px">${k.replace(/^(\d)-/,'$1. ')}</p><img src="data:image/png;base64,${b64('og-'+k+'.png')}" style="width:552px;border:1px solid #ddd;border-radius:8px"></div>`).join('');
const s=await br.newPage({viewport:{width:1200,height:800}});
await s.setContent(`${head.replace('height:630px;','').replace('overflow:hidden','')}<body style="padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:28px;background:#fff">${imgs}</body>`,{waitUntil:'networkidle'});
await s.screenshot({path:dir+'og-sheet-2-brand.png',fullPage:true});
await br.close();
