// Pure helpers for the IndexNow build plugin (see index.js).
import { createHash } from 'node:crypto';
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

export const SITE = 'https://tenthgear.ai';
export const KEY = '622cbb069e4d8be799f6c03d820fcb3e';
export const MANIFEST_PATH = 'indexnow-manifest.json';

// Every <loc> in the built sitemap files (sitemap-0.xml, sitemap-1.xml, ...).
export function sitemapUrls(xmlFiles) {
  const urls = new Set();
  for (const xml of xmlFiles) {
    for (const [, loc] of xml.matchAll(/<loc>([^<]+)<\/loc>/g)) urls.add(loc.trim());
  }
  return [...urls].sort();
}

// https://tenthgear.ai/foo/ -> <dist>/foo/index.html
export function distFileFor(distDir, url) {
  const path = new URL(url).pathname.replace(/^\//, '');
  return join(distDir, path.endsWith('/') || path === '' ? `${path}index.html` : path);
}

// Hash a page so a rebuild with no real change keeps the same hash. Astro's
// hashed asset names (/_astro/Foo.a1b2c3.css) change whenever any shared CSS or
// JS changes, which would otherwise mark every page as changed.
export function pageHash(html) {
  const normalized = html.replace(/\/_astro\/[^"'\s)]+/g, '/_astro/*');
  return createHash('sha256').update(normalized).digest('hex').slice(0, 16);
}

export function buildManifest(distDir, urls) {
  const pages = {};
  for (const url of urls) {
    const file = distFileFor(distDir, url);
    if (existsSync(file)) pages[url] = pageHash(readFileSync(file, 'utf8'));
  }
  return { version: 1, pages };
}

// URLs to tell IndexNow about: new pages, changed pages, and removed pages
// (search engines recrawl and drop a removed URL when it 404s).
// With no previous manifest (first run), every page counts as new.
export function changedUrls(prev, next) {
  const before = prev?.pages ?? {};
  const after = next.pages;
  const out = [];
  for (const [url, hash] of Object.entries(after)) if (before[url] !== hash) out.push(url);
  for (const url of Object.keys(before)) if (!(url in after)) out.push(url);
  return out.sort();
}

export function indexNowBody(urlList) {
  return {
    host: new URL(SITE).host,
    key: KEY,
    keyLocation: `${SITE}/${KEY}.txt`,
    urlList,
  };
}
