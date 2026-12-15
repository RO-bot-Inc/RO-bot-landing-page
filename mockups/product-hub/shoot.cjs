const { chromium } = require('/Users/davidsonders/ro-bot/app/node_modules/playwright');
const OUT = '/private/tmp/claude-501/s/305922634505/scratchpad/dd/img/';
const B = 'http://localhost:4392/proto/';
const CSS = 'astro-dev-toolbar{display:none!important}.animate-on-scroll,.animate-scale-in,[class*="stagger"]{opacity:1!important;transform:none!important;transition:none!important;animation:none!important}';
async function shot(browser, path, file, w, h, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, ...(opts.mobile ? { isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : {}) });
  const pg = await ctx.newPage();
  await pg.goto(B + path + '/', { waitUntil: 'networkidle' });
  await pg.addStyleTag({ content: CSS });
  await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); });
  await pg.waitForTimeout(700);
  if (opts.before) await opts.before(pg);
  if (opts.el) { const r = await pg.locator(opts.el).first().boundingBox(); console.log(file, 'el', JSON.stringify(r)); }
  await pg.screenshot({ path: OUT + file, fullPage: !!opts.full });
  await ctx.close();
}
(async () => {
  const b = await chromium.launch();
  for (const v of ['a', 'b', 'c']) await shot(b, 'hub-' + v, `Q1-${v.toUpperCase()}.png`, 1536, 730, { full: true });
  await shot(b, 'hub-a', 'Q1-A-1920.png', 1920, 911, { full: true });
  await shot(b, 'hub-a', 'Q1-A-1366.png', 1366, 650, { full: true });
  await shot(b, 'hub-a', 'Q1-A-phone.png', 390, 844, { full: true, mobile: true });
  for (const v of ['beside', 'replace', 'band']) await shot(b, 'home-' + v, `Q2-${v}.png`, 1536, 730, { full: true, el: v === 'band' ? 'section.bg-surface.py-14' : '[id="3cs"]' });
  for (const v of ['dropdown', 'top']) await shot(b, 'nav-' + v, `Q3-${v}.png`, 1366, 650, { before: async (pg) => { if (v === 'dropdown') { await pg.hover('#product-btn'); await pg.waitForTimeout(400); } } });
  await shot(b, 'nav-top', 'Q3-top-phone.png', 390, 844, { mobile: true, before: async (pg) => { await pg.click('#mobile-menu-btn'); await pg.waitForTimeout(300); } });
  await shot(b, 'nav-dropdown', 'Q3-dropdown-phone.png', 390, 844, { mobile: true, before: async (pg) => { await pg.click('#mobile-menu-btn'); await pg.waitForTimeout(300); } });
  await b.close();
})();
