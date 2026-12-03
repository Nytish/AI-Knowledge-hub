// Run: NODE_PATH=$(npm root -g) node prototypes/browser-runner/test_runner.mjs
import { createRequire } from "node:module";
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const root = path.dirname(fileURLToPath(import.meta.url));
const MIME = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".wasm": "application/wasm", ".json": "application/json", ".zip": "application/zip" };

let served = 0; // bytes the static server sent (no compression)
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html"));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  served += fs.statSync(p).size;
  res.writeHead(200, { "content-type": MIME[path.extname(p)] || "application/octet-stream" });
  fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const origin = `http://127.0.0.1:${server.address().port}`;

let failed = 0;
const ok = (c, m) => { console.log((c ? "PASS " : "FAIL ") + m); if (!c) failed++; };

const SOL = {
  "warm-up": 'city = "Lisbon"\ntemperature = 18.5\nrainy_days = 7\nis_raining = False\n',
  practice: 'price_text = "249.50"\nquantity_text = "3"\ntotal_cost = float(price_text) * int(quantity_text)\n',
  challenge: 'runs = 45\n# summary = "Runs: " + runs\nsummary = "Runs: " + str(runs)\n',
};

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 320, height: 700 } });
const reqs = []; let bytes = 0;
page.on("request", (r) => reqs.push(r.url()));
const errors = []; page.on("pageerror", (e) => errors.push(String(e)));

const t0 = Date.now();
await page.goto(origin + "/");
await page.waitForTimeout(1500); // give any eager loading a chance to start
const IDLE = "Python is not loaded yet. Pressing Run downloads about 6 MB once (then cached).";
const bytesAtOpen = served, reqsAtOpen = reqs.length;
console.log("page-open: requests", reqsAtOpen, "bytes (uncompressed)", bytesAtOpen, reqs.map((u) => u.replace(origin, "")).join(" "));
ok(!reqs.some((u) => /pyodide|\.wasm|python_stdlib/.test(u)), "0a. lazy: no pyodide/wasm/stdlib request before Run");
ok((await page.textContent("#status")) === IDLE, "0b. idle status shows download notice");
ok(bytesAtOpen < 50000, "0c. page-open bytes < 50 KB (" + bytesAtOpen + ")");
ok(await page.evaluate(() => window.__runner.worker === null), "0d. no worker created before Run");
const readyP = () => page.waitForFunction(() => document.getElementById("status").textContent === "Ready.", null, { timeout: 120000 });
// first Run click starts the load
await page.click("#run");
await page.waitForFunction(() => /^Downloading and starting Python/.test(document.getElementById("status").textContent), null, { timeout: 10000 });
ok(true, "0e. first Run shows loading status: " + JSON.stringify(await page.textContent("#status")));
await page.waitForFunction(() => +document.body.dataset.finished > 0, null, { timeout: 120000 });
const tLoad = Date.now() - t0;
ok(reqs.some((u) => u.endsWith("pyodide.asm.wasm")), "0f. wasm requested after Run");
ok((await page.textContent("#output")).trim() === "int", "0g. default code output from the very first Run is int");
console.log("bytes after first Run (uncompressed):", served, "requests so far:", reqs.length);

async function setCode(c) { await page.fill("#code", c); }
async function run(btn = "#run") {
  const t = Date.now();
  const n = +(await page.evaluate(() => document.body.dataset.finished || 0));
  await page.click(btn);
  await page.waitForFunction((n) => +document.body.dataset.finished > n, n, { timeout: 30000 });
  return { text: await page.textContent("#output"), ms: Date.now() - t };
}

// 1
await setCode("x = 5\nprint(type(x).__name__)\n");
const r1 = await run();
console.log("cold first run ms:", r1.ms, "| page-load-to-ready ms:", tLoad, "| output:", JSON.stringify(r1.text));
ok(r1.text.trim() === "int", "1. type(x).__name__ prints int");
await setCode("print(1+1)");
const r1b = await run();
console.log("second run ms:", r1b.ms);
ok(r1b.text.trim() === "2", "1b. second run works");

// 2 exercises
for (const k of Object.keys(SOL)) {
  await page.selectOption("#exercise", k);
  const starter = await page.inputValue("#code");
  const f = await run("#check");
  console.log(`${k} starter ->`, JSON.stringify(f.text));
  ok(/^Not yet\. Hint:/.test(f.text.trim()), `2. ${k}: check FAILS on starter`);
  await setCode(SOL[k]);
  const p = await run("#check");
  ok(p.text.trim() === "Correct!", `2. ${k}: check PASSES on solution (${JSON.stringify(p.text.trim())})`);
}
// wrong type in practice
await page.selectOption("#exercise", "practice");
await setCode('price_text = "249.50"\nquantity_text = "3"\ntotal_cost = 748\n');
const wt = await run("#check");
ok(/float/.test(wt.text) || /748\.5/.test(wt.text), "2b. int 748 rejected: " + JSON.stringify(wt.text.trim()));
await page.selectOption("#exercise", "");

// 3
await setCode('print("before")\nx = "5" + 3\n');
const r3 = await run();
console.log("TypeError output:", JSON.stringify(r3.text));
ok(r3.text.includes("TypeError") && r3.text.includes("line 2") && r3.text.includes("before"), "3. \"5\"+3 shows TypeError, line number, earlier output");
ok(await page.evaluate(() => document.getElementById("run").disabled === false), "3. page still usable");
await setCode("input('x')");
const r3b = await run();
ok(r3b.text.includes("input() is not available"), "3b. input() gives friendly message");
await setCode("def f(:\n  pass");
const r3c = await run();
ok(r3c.text.includes("SyntaxError"), "3c. SyntaxError shown: " + JSON.stringify(r3c.text.trim()));

// 4
await setCode("while True: pass");
const t4 = Date.now();
const r4 = await run();
const dt4 = Date.now() - t4;
console.log("timeout run ms:", dt4, JSON.stringify(r4.text));
ok(r4.text.includes("longer than 5 seconds") && dt4 >= 5000 && dt4 < 9000, "4. infinite loop stopped by timeout");
await setCode("print('alive')");
const t4b = Date.now();
const r4b = await run();
console.log("run after timeout (worker re-created) ms:", Date.now() - t4b);
ok(r4b.text.trim() === "alive", "4. runner works after timeout");
// Stop button
await setCode("while True: pass");
await page.click("#run");
await page.waitForFunction(() => !document.getElementById("stop").disabled);
await page.click("#stop");
await page.waitForFunction(() => document.getElementById("output").textContent.includes("Stopped."));
await page.waitForFunction(() => document.getElementById("status").textContent === "Ready.", null, { timeout: 60000 });
await setCode("print('after stop')");
ok((await run()).text.trim() === "after stop", "4b. Stop button works and runner recovers");
// output flood
await setCode("for i in range(100000): print(i)");
const r5 = await run();
ok(r5.text.length < 30000 && r5.text.includes("output cut"), "4c. output flood truncated (len " + r5.text.length + ")");

// 5 network
const bad = reqs.filter((u) => !u.startsWith(origin + "/"));
console.log("requests:", reqs.length); reqs.forEach((u) => console.log("  ", u.replace(origin, "")));
ok(bad.length === 0, "5. all requests same-origin local server (offenders: " + bad.join(",") + ")");
ok(errors.length === 0, "no page errors " + errors.join(";"));

// 6
console.log("bytes served total (incl. 2 worker restarts re-requesting cached files):", served);

// 7 a11y
await page.reload();
await page.click("#run");
await readyP();
const order = [];
await page.focus("body");
for (let i = 0; i < 8; i++) { await page.keyboard.press("Tab"); order.push(await page.evaluate(() => document.activeElement.id || document.activeElement.tagName)); }
console.log("tab order (idle):", order.join(" > "));
ok(order.includes("code") && order.includes("run"), "7. tab reaches textarea and Run (idle)");
await setCode("while True: pass");
await page.click("#run");
await page.waitForFunction(() => !document.getElementById("stop").disabled);
await page.focus("#run");
const o2 = [];
for (let i = 0; i < 3; i++) { await page.keyboard.press("Tab"); o2.push(await page.evaluate(() => document.activeElement.id || document.activeElement.tagName)); }
console.log("tab order (while running, from Run):", o2.join(" > "));
ok(o2.includes("stop"), "7. Stop is keyboard reachable while running");
ok(await page.evaluate(() => document.getElementById("output").getAttribute("aria-live") === "polite" && document.getElementById("code").labels.length === 1), "7. output aria-live, textarea labelled");
ok(await page.evaluate(() => document.documentElement.scrollWidth <= 320), "7. no horizontal scroll at 320px");

// cold vs warm cache (new context, second load from HTTP cache is not shared; measure reload in same context)
const t8 = Date.now();
await page.reload();
await page.click("#run");
await readyP();
console.log("warm reload + Run click to ready ms:", Date.now() - t8);

await browser.close(); server.close();
console.log(failed ? `${failed} FAILED` : "ALL PASSED");
process.exit(failed ? 1 : 0);
