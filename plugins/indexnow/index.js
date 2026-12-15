// IndexNow on deploy: after a PRODUCTION deploy, tell Bing, Yandex, Seznam,
// Naver etc. (api.indexnow.org fans out) which pages are new, changed or gone.
//
// How the diff works: every deploy publishes /indexnow-manifest.json (a hash
// per sitemap URL). Before this deploy goes live, onPostBuild fetches the live
// manifest, i.e. the PREVIOUS production deploy, and diffs it with the new one.
// onSuccess (runs after the deploy is published) sends the changed URLs.
// Deploy previews and branch deploys never ping. Nothing here fails the build.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { SITE, MANIFEST_PATH, sitemapUrls, buildManifest, changedUrls, indexNowBody } from './lib.mjs';

const PENDING = join(process.cwd(), '.netlify', 'indexnow-pending.json');
const isProduction = () => process.env.CONTEXT === 'production';

export const onPostBuild = async ({ constants }) => {
  try {
    const dist = constants.PUBLISH_DIR;
    const xml = readdirSync(dist)
      .filter((f) => /^sitemap-\d+\.xml$/.test(f))
      .map((f) => readFileSync(join(dist, f), 'utf8'));
    const manifest = buildManifest(dist, sitemapUrls(xml));
    writeFileSync(join(dist, MANIFEST_PATH), JSON.stringify(manifest));
    console.log(`indexnow: manifest written, ${Object.keys(manifest.pages).length} pages`);

    if (!isProduction()) {
      console.log(`indexnow: context ${process.env.CONTEXT || 'unknown'}, no ping`);
      return;
    }

    let prev = null;
    const res = await fetch(`${SITE}/${MANIFEST_PATH}`, { signal: AbortSignal.timeout(15000) });
    if (res.ok) prev = await res.json();
    else console.log(`indexnow: no live manifest (HTTP ${res.status}), sending every page once`);

    const urls = changedUrls(prev, manifest);
    mkdirSync(join(process.cwd(), '.netlify'), { recursive: true });
    writeFileSync(PENDING, JSON.stringify(urls));
    console.log(`indexnow: ${urls.length} changed URL(s) queued for after deploy`);
  } catch (err) {
    console.log(`indexnow: skipped (${err.message})`);
  }
};

export const onSuccess = async () => {
  if (!isProduction()) return;
  try {
    const urls = JSON.parse(readFileSync(PENDING, 'utf8'));
    if (urls.length === 0) {
      console.log('indexnow: nothing changed, no ping');
      return;
    }
    const res = await fetch('https://api.indexnow.org/indexnow', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json; charset=utf-8' },
      body: JSON.stringify(indexNowBody(urls.slice(0, 10000))),
      signal: AbortSignal.timeout(15000),
    });
    console.log(`indexnow: sent ${urls.length} URL(s), HTTP ${res.status}`);
    for (const u of urls) console.log(`  ${u}`);
  } catch (err) {
    console.log(`indexnow: ping failed (${err.message})`);
  }
};
