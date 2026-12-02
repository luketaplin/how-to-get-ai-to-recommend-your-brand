// Ping IndexNow (Bing and other engines) with every URL in a sitemap, or with given paths.
//
// One-time setup: make a key (any 8-128 letters/numbers, e.g. from `openssl rand -hex 16`)
// and host it as a text file at https://yourbrand.com/<key>.txt containing just the key.
//
// Usage:
//   node indexnow.mjs --host yourbrand.com --key <key> --sitemap ./sitemap.xml
//   node indexnow.mjs --host yourbrand.com --key <key> /new-page /updated-page
//   (or set INDEXNOW_HOST and INDEXNOW_KEY instead of the flags)
import { readFileSync } from 'node:fs';

const args = process.argv.slice(2);
const flag = (name) => { const i = args.indexOf(`--${name}`); return i >= 0 ? args.splice(i, 2)[1] : undefined; };
const HOST = flag('host') || process.env.INDEXNOW_HOST;
const KEY = flag('key') || process.env.INDEXNOW_KEY;
const SITEMAP = flag('sitemap');

if (!HOST || !KEY) {
  console.error('Need --host and --key (or INDEXNOW_HOST and INDEXNOW_KEY).');
  process.exit(1);
}

let urls;
if (args.length) {
  urls = args.map((p) => new URL(p, `https://${HOST}`).href);
} else if (SITEMAP) {
  const xml = SITEMAP.startsWith('http') ? await (await fetch(SITEMAP)).text() : readFileSync(SITEMAP, 'utf8');
  urls = [...xml.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)].map((m) => m[1]);
} else {
  const xml = await (await fetch(`https://${HOST}/sitemap.xml`)).text();
  urls = [...xml.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)].map((m) => m[1]);
}

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList: urls }),
});

console.log(`IndexNow: HTTP ${res.status} for ${urls.length} URL(s)`);
urls.forEach((u) => console.log(`  ${u}`));
if (!res.ok) { console.error(await res.text()); process.exit(1); }
