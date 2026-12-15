import { test } from 'node:test';
import assert from 'node:assert/strict';
import { sitemapUrls, distFileFor, pageHash, changedUrls, indexNowBody, KEY } from '../lib.mjs';

test('sitemapUrls reads every loc, deduped and sorted', () => {
  const xml = '<urlset><url><loc>https://tenthgear.ai/b/</loc></url><url><loc>https://tenthgear.ai/</loc></url></urlset>';
  assert.deepEqual(sitemapUrls([xml, xml]), ['https://tenthgear.ai/', 'https://tenthgear.ai/b/']);
});

test('distFileFor maps directory URLs to index.html', () => {
  assert.equal(distFileFor('/d', 'https://tenthgear.ai/'), '/d/index.html');
  assert.equal(distFileFor('/d', 'https://tenthgear.ai/blog/x/'), '/d/blog/x/index.html');
});

test('pageHash ignores Astro asset hash churn but sees copy changes', () => {
  const a = '<link href="/_astro/Base.abc123.css"><h1>Hi</h1>';
  const b = '<link href="/_astro/Base.zzz999.css"><h1>Hi</h1>';
  const c = '<link href="/_astro/Base.abc123.css"><h1>Hello</h1>';
  assert.equal(pageHash(a), pageHash(b));
  assert.notEqual(pageHash(a), pageHash(c));
});

test('changedUrls: new, changed and removed pages; first run sends all', () => {
  const prev = { pages: { 'u/a': '1', 'u/b': '2', 'u/gone': '3' } };
  const next = { pages: { 'u/a': '1', 'u/b': 'X', 'u/new': '4' } };
  assert.deepEqual(changedUrls(prev, next), ['u/b', 'u/gone', 'u/new']);
  assert.deepEqual(changedUrls(null, next), ['u/a', 'u/b', 'u/new']);
  assert.deepEqual(changedUrls(next, next), []);
});

test('indexNowBody points at the hosted key file', () => {
  const body = indexNowBody(['https://tenthgear.ai/']);
  assert.equal(body.host, 'tenthgear.ai');
  assert.equal(body.keyLocation, `https://tenthgear.ai/${KEY}.txt`);
});
