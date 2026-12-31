// Tells search engines about new and changed pages, by itself, on every publish.
//   node lib/notify-search.mjs diff   before going live: compares the new build with the live site
//   node lib/notify-search.mjs send   after going live: PAGES='["https://..."]' and, for Google, GSC_TOKEN
// It never stops a publish: problems are printed as warnings.
import { readFile, appendFile } from "node:fs/promises";

const SITE = "https://vikoredditexperts.com";
// Not secret: IndexNow asks for this key to be readable on the site (src/static/<key>.txt).
const KEY = "36c9c75dab208601dd9f93e2c5caf4be";
const PROPERTY = "sc-domain:vikoredditexperts.com";
const warn = (m) => console.log(`::warning::${m}`);
const get = (u, o = {}) => fetch(u, { ...o, signal: AbortSignal.timeout(20000) });
const words = (html) =>
  (html.match(/<main[\s\S]*<\/main>/i)?.[0] ?? html)
    .replace(/<(script|style)[\s\S]*?<\/\1>/gi, " ").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();

async function diff() {
  const xml = await readFile("_site/sitemap.xml", "utf8");
  const urls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  const changed = [];
  for (const u of urls) {
    const now = await readFile(`_site${new URL(u).pathname}index.html`, "utf8");
    try {
      const r = await get(u, { headers: { "cache-control": "no-cache" } });
      if (r.status === 404 || (r.ok && words(await r.text()) !== words(now))) changed.push(u);
    } catch { warn(`Could not compare ${u}`); }
  }
  console.log(`${changed.length} of ${urls.length} pages are new or changed`, changed);
  if (process.env.GITHUB_OUTPUT) await appendFile(process.env.GITHUB_OUTPUT, `pages=${JSON.stringify(changed)}\n`);
}

async function step(name, fn) {
  try {
    const r = await fn();
    if (r.ok) console.log(`${name}: accepted (${r.status})`);
    else warn(`${name}: refused (${r.status}) ${(await r.text()).slice(0, 300)}`);
  } catch (e) { warn(`${name}: ${e.message}`); }
}

async function send() {
  const pages = JSON.parse(process.env.PAGES || "[]");
  if (!pages.length) return console.log("Nothing new to announce");
  // Wait until the new version is really live, so nobody is sent to an old or missing page.
  for (let i = 0; i < 20; i++) {
    const ok = (await Promise.all([...pages.slice(0, 5), `${SITE}/${KEY}.txt`].map((u) => get(u).then((r) => r.ok, () => false)))).every(Boolean);
    if (ok) break;
    await new Promise((r) => setTimeout(r, 15000));
  }
  await step("Bing and the other IndexNow engines", () => get("https://api.indexnow.org/indexnow", {
    method: "POST", headers: { "content-type": "application/json; charset=utf-8" },
    body: JSON.stringify({ host: new URL(SITE).host, key: KEY, keyLocation: `${SITE}/${KEY}.txt`, urlList: pages }),
  }));
  await step("Article feed (WebSub, read by Google)", () => get("https://pubsubhubbub.appspot.com/", {
    method: "POST", body: new URLSearchParams({ "hub.mode": "publish", "hub.url": `${SITE}/feed.xml` }),
  }));
  if (!process.env.GSC_TOKEN) return warn("Google sitemap: could not sign in to Google");
  await step("Google sitemap", () => get(
    `https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(PROPERTY)}/sitemaps/${encodeURIComponent(`${SITE}/sitemap.xml`)}`,
    { method: "PUT", headers: { authorization: `Bearer ${process.env.GSC_TOKEN}` } }));
}

await (process.argv[2] === "diff" ? diff() : send());
