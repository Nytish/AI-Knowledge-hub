// Manual browser check of the built site (run after `sitegen build`):
//   NODE_PATH=$(npm root -g) node tools/sitegen/browser_check.mjs [--site build/site] [--shots build/reports/shots]
// Serves the site with `python3 -m http.server` (so MIME types are those a plain static host gives), then checks:
// pages load, search finds the pilot, the runner solves the warm-up and shows Correct!, lazy runtime loading,
// Stop works, no external requests, no horizontal scroll at 320/768/1280 px, skip link and focus, axe (if installed).
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const arg = (n, d) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : d; };
const siteDir = path.resolve(arg("--site", "build/site"));
const shots = path.resolve(arg("--shots", "build/reports/shots"));
fs.mkdirSync(shots, { recursive: true });
const port = 8700 + Math.floor(Math.random() * 200);
const srv = spawn("python3", ["-m", "http.server", String(port), "--bind", "127.0.0.1", "-d", siteDir], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 1200));
const origin = `http://127.0.0.1:${port}`;
const LESSON = "/modules/m01-python-fundamentals/m01-l01-variables-and-data-types/";
const PAGES = ["/", "/learning-path/", "/modules/m01-python-fundamentals/", LESSON, "/modules/m01-python-fundamentals/m01-l02-strings/", "/about/",
  "/projects/", "/projects/prj-m01/", "/modules/m05b-neural-networks-bridge/m05b-l04-transformer-intuition/"];

let failed = 0;
const ok = (c, m) => { console.log((c ? "PASS " : "FAIL ") + m); if (!c) failed++; };
const browser = await chromium.launch();
const external = [];
const requests = [];
async function newPage(width = 1280, height = 900) {
  const ctx = await browser.newContext({ viewport: { width, height } });
  const page = await ctx.newPage();
  page.on("request", (r) => { const u = r.url(); requests.push(u); if (!u.startsWith(origin) && !u.startsWith("data:") && !u.startsWith("blob:") && !u.startsWith("file:")) external.push(u); });
  page.on("pageerror", (e) => { ok(false, "page error: " + e.message); });
  return page;
}

try {
  // 1. every page loads
  const page = await newPage();
  for (const p of PAGES) {
    const resp = await page.goto(origin + p);
    ok(resp.status() === 200, `loads ${p} (${resp.status()}), title "${await page.title()}"`);
    ok((await page.locator("h1").count()) >= 1, `has an h1: ${p}`);
  }

  // 2. skip link + visible focus
  await page.goto(origin + LESSON);
  await page.keyboard.press("Tab");
  const first = await page.evaluate(() => { const a = document.activeElement; return { text: a.textContent.trim(), cls: a.className, outline: getComputedStyle(a).outlineStyle, rect: a.getBoundingClientRect().toJSON() }; });
  ok(/skip to content/i.test(first.text), `first Tab stop is the skip link ("${first.text}")`);
  await page.keyboard.press("Tab");
  const second = await page.evaluate(() => { const a = document.activeElement; return getComputedStyle(a).outlineStyle !== "none" && parseFloat(getComputedStyle(a).outlineWidth) >= 2; });
  ok(second, "focused control shows a visible outline");

  // 3. search
  await page.goto(origin + "/");
  await page.locator("input.md-search__input").click();
  await page.keyboard.type("variables", { delay: 40 });
  await page.waitForSelector(".md-search-result__item", { timeout: 15000 });
  const hits = await page.locator(".md-search-result__link").evaluateAll((els) => els.map((e) => e.getAttribute("href")));
  ok(hits.some((h) => h.includes("m01-l01-variables-and-data-types")), `search "variables" returns the pilot lesson (${hits.length} links, first: ${hits[0]})`);

  // 4. runner: lazy loading, solve warm-up, Stop, timeout
  const rp = await newPage();
  await rp.goto(origin + LESSON);
  await rp.waitForSelector(".kb-runner__ui:not([hidden])");
  const heavy = (u) => /pyodide\.asm\.wasm|python_stdlib\.zip|pyodide\.mjs|worker\.js|runner\.js/.test(u);
  ok(!requests.some(heavy), "runtime NOT requested when the lesson page opens (lazy)");
  const sol = 'city = "Lisbon"\ntemperature = 18.5\nrainy_days = 7\nis_raining = False\n';
  await rp.fill("#kb-code", sol);
  await rp.focus("#kb-check");
  await rp.keyboard.press("Enter"); // keyboard operation
  await rp.waitForFunction(() => document.getElementById("kb-output").dataset.finished === "1", null, { timeout: 90000 });
  const out = await rp.textContent("#kb-output");
  ok(out.includes("Correct!") && (out.match(/Correct!/g) || []).length === 1, `warm-up solution gives Correct! once (output: ${JSON.stringify(out.trim())})`);
  ok(requests.some((u) => /pyodide\.asm\.wasm/.test(u)), "runtime requested after the first Run");
  ok((await rp.getAttribute("#kb-output", "aria-live")) === "polite" && (await rp.getAttribute("#kb-output", "role")) === "log", "output is role=log aria-live=polite");
  await rp.fill("#kb-code", "city = 1\n"); // wrong starter-like answer
  await rp.click("#kb-check");
  await rp.waitForFunction(() => document.getElementById("kb-output").dataset.finished === "2", null, { timeout: 30000 });
  ok((await rp.textContent("#kb-output")).includes("Not yet"), "wrong answer shows a hint");
  await rp.fill("#kb-code", "while True:\n    pass\n");
  await rp.click("#kb-run");
  await rp.waitForSelector("#kb-stop:not([disabled])", { timeout: 20000 });
  await rp.click("#kb-stop");
  await rp.waitForFunction(() => document.getElementById("kb-output").dataset.finished === "3", null, { timeout: 30000 });
  ok((await rp.textContent("#kb-output")).includes("Stopped"), "Stop ends an endless loop");
  await rp.click("#kb-run");
  await rp.waitForFunction(() => document.getElementById("kb-output").dataset.finished === "4", null, { timeout: 30000 });
  ok((await rp.textContent("#kb-output")).includes("longer than 5 seconds"), "timeout stops an endless loop after 5 s");
  await rp.screenshot({ path: path.join(shots, "runner-1280.png"), fullPage: false });

  // 5. responsive: no horizontal scroll
  for (const w of [320, 768, 1280]) {
    const p = await newPage(w, 800);
    for (const u of ["/", LESSON, "/modules/m01-python-fundamentals/"]) {
      await p.goto(origin + u);
      const o = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth }));
      ok(o.sw <= o.iw, `no horizontal scroll at ${w}px on ${u} (scrollWidth ${o.sw} <= ${o.iw})`);
    }
    await p.goto(origin + LESSON);
    await p.screenshot({ path: path.join(shots, `lesson-${w}.png`) });
  }

  // 6. no external requests
  ok(external.length === 0, `no external requests across ${requests.length} requests` + (external.length ? ": " + [...new Set(external)].join(", ") : ""));

  // 7. axe (optional)
  try {
    const axePath = require.resolve("axe-core/axe.min.js");
    const ap = await newPage();
    for (const u of PAGES) {
      await ap.goto(origin + u);
      await ap.addScriptTag({ path: axePath });
      const res = await ap.evaluate(async () => (await axe.run(document, { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((v) => ({ id: v.id, impact: v.impact, n: v.nodes.length, ex: v.nodes[0].html.slice(0, 120) })));
      ok(res.length === 0, `axe wcag2a/aa on ${u}: ${res.length} violations ${JSON.stringify(res)}`);
    }
  } catch (e) { console.log("SKIP axe-core not installed (npm i axe-core; NODE_PATH must include it)"); }

  // 8. offline copy opened as file:// (needs `sitegen offline` first): pages, search, no network, runner explains itself
  const offDir = path.resolve(siteDir, "..", "site_offline");
  if (fs.existsSync(offDir)) {
    const op = await newPage();
    const before = external.length;
    const lesson = "file://" + path.join(offDir, "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/index.html");
    await op.goto("file://" + path.join(offDir, "index.html"));
    ok((await op.title()).startsWith("Home"), "offline copy opens from file://");
    await op.locator("input.md-search__input").click();
    await op.keyboard.type("variables", { delay: 40 });
    await op.waitForSelector(".md-search-result__item", { timeout: 15000 });
    const oh = await op.locator(".md-search-result__link").evaluateAll((els) => els.map((e) => e.getAttribute("href")));
    ok(oh.some((h) => h.includes("m01-l01-variables-and-data-types")), "offline search finds the pilot lesson over file://");
    await op.goto(lesson);
    await op.waitForSelector(".kb-runner__ui:not([hidden])");
    ok((await op.textContent("#kb-status")).includes("downloaded copy") && (await op.isDisabled("#kb-run")), "offline runner is disabled with an explanation");
    ok(external.length === before, "offline copy makes no external requests");
  } else console.log("SKIP offline checks (build/site_offline missing)");
} finally {
  await browser.close();
  srv.kill();
}
console.log(failed ? `\n${failed} FAILED` : "\nALL PASSED");
process.exit(failed ? 1 : 0);
