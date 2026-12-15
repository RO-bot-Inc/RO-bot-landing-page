// AEO baseline runner (docs/seo/aeo-tracker.md). Logged out, one fresh browser context per question,
// so answers are not personalized. Stops on any human check; never solve one.
// usage (from the website repo root): node scripts/aeo/run.mjs <chatgpt|gemini|perplexity> [from] [to]
// writes docs/seo/aeo-raw/<YYYY-MM>/<tool>-<n>.json; playwright comes from the app repo.
import { chromium } from '/Users/davidsonders/ro-bot/app/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const HERE = new URL('.', import.meta.url).pathname;
const OUT = `docs/seo/aeo-raw/${new Date().toISOString().slice(0, 7)}`; fs.mkdirSync(OUT, { recursive: true });
const [tool, from = 1, to = 27] = process.argv.slice(2);
const URLS = { chatgpt: 'https://chatgpt.com/', perplexity: 'https://www.perplexity.ai/', gemini: 'https://gemini.google.com/app' };
const qs = fs.readFileSync(HERE + 'questions.txt', 'utf8').trim().split('\n').map(l => l.split('|')).filter(([n]) => +n >= +from && +n <= +to);
const b = await chromium.launch({ headless: false });
for (const [n, q] of qs) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  try {
    await p.goto(URLS[tool], { timeout: 90000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000);
    const before = (await p.innerText('body')).length;
    const box = p.locator('[contenteditable="true"], textarea').filter({ visible: true }).first();
    await box.click(); await p.keyboard.type(q, { delay: 5 }); await p.waitForTimeout(500); await p.keyboard.press('Enter');
    await p.waitForTimeout(10000);
    let last = -1, same = 0; const t0 = Date.now();
    while (Date.now() - t0 < 180000) { const L = (await p.innerText('body')).length; same = L === last ? same + 1 : 0; if (same >= 3) break; last = L; await p.waitForTimeout(3000); }
    let srcLinks = [];
    if (tool === 'perplexity') { try { await p.getByText('Links', { exact: true }).first().click(); await p.waitForTimeout(3000); srcLinks = await p.$$eval('a[href]', as => as.map(a => a.href).filter(h => !h.includes('perplexity.ai'))); } catch (e) { console.log('links tab', e.message.slice(0,60)); } }
    const body = await p.innerText('main').catch(() => p.innerText('body'));
    const links = [...new Set([...srcLinks, ...await p.$$eval('a[href]', as => as.map(a => a.href))])];
    const challenge = /verify you are human|captcha|unusual activity|are you a robot/i.test(body);
    fs.writeFileSync(`${OUT}/${tool}-${n}.json`, JSON.stringify({ tool, n: +n, q, date: new Date().toISOString(), challenge, body, links }, null, 1));
    console.log(tool, n, 'len', body.length, 'links', links.length, challenge ? 'CHALLENGE' : '', /tenth ?gear/i.test(body) ? 'TG' : '');
    if (challenge) { await p.screenshot({ path: `${OUT}/${tool}-${n}-challenge.png` }); break; }
  } catch (e) { console.log(tool, n, 'ERR', e.message.slice(0, 120)); await p.screenshot({ path: `${OUT}/${tool}-${n}-err.png` }).catch(() => {}); }
  await ctx.close();
}
await b.close();
