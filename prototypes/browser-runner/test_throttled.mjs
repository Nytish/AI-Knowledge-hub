// Throttled lazy-load measurement. Run: NODE_PATH=$(npm root -g) node prototypes/browser-runner/test_throttled.mjs
// Static server with gzip -9 Content-Encoding and long-lived cache for vendor/ (no external deps).
// Chromium + CDP: Network.emulateNetworkConditions (1.6 Mbps down, 750 kbps up, 150 ms latency),
// Emulation.setCPUThrottlingRate 4. Page, worker and cache behaviour as in production-like hosting.
import { createRequire } from "node:module";
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const root = path.dirname(fileURLToPath(import.meta.url));
const MIME = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".wasm": "application/wasm", ".json": "application/json", ".zip": "application/zip" };

const gz = new Map();
let wire = 0; const log = []; // wire = compressed bytes sent
const server = http.createServer((req, res) => {
  const u = decodeURIComponent(new URL(req.url, "http://x").pathname);
  const p = path.join(root, u.replace(/\/$/, "/index.html"));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  if (!gz.has(p)) gz.set(p, zlib.gzipSync(fs.readFileSync(p), { level: 9 }));
  const body = gz.get(p);
  wire += body.length; log.push({ t: Date.now(), url: u, bytes: body.length });
  const h = { "content-type": MIME[path.extname(p)] || "application/octet-stream", "content-encoding": "gzip", "content-length": body.length };
  h["cache-control"] = u.startsWith("/vendor/") ? "public, max-age=31536000, immutable" : "no-cache";
  res.writeHead(200, h); res.end(body);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const origin = `http://127.0.0.1:${server.address().port}`;

let failed = 0;
const ok = (c, m) => { console.log((c ? "PASS " : "FAIL ") + m); if (!c) failed++; };

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 360, height: 700 } });
const page = await ctx.newPage();
const cdp = await ctx.newCDPSession(page);
await cdp.send("Network.enable");
await cdp.send("Network.emulateNetworkConditions", { offline: false, latency: 150, downloadThroughput: (1.6e6) / 8, uploadThroughput: (0.75e6) / 8 });
await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });
const reqs = []; page.on("request", (r) => reqs.push(r.url()));
const errors = []; page.on("pageerror", (e) => errors.push(String(e)));

const finished = () => page.evaluate(() => +document.body.dataset.finished || 0);
async function click(btn) {
  const n = await finished(); const t = Date.now();
  await page.click(btn);
  await page.waitForFunction((n) => +document.body.dataset.finished > n, n, { timeout: 300000 });
  return { ms: Date.now() - t, text: await page.textContent("#output") };
}

// 1. page open
let t = Date.now();
await page.goto(origin + "/", { waitUntil: "load" });
const openMs = Date.now() - t;
await page.waitForTimeout(2000);
const openWire = wire, openReqs = reqs.length;
console.log(`page open: ${openMs} ms, ${openReqs} requests, ${openWire} wire bytes (gzip)`);
ok(!reqs.some((u) => /pyodide|\.wasm|python_stdlib/.test(u)), "T1. no runtime request before Run");
ok(openWire < 20000, `T1. page-open wire bytes < 20 KB (${openWire})`);

// 2. first Run (includes runtime download); code timeout must not fire during loading
await page.fill("#code", "x = 5\nprint(type(x).__name__)\n");
const wireBefore = wire;
const r1 = await click("#run");
console.log(`first Run click -> first output: ${r1.ms} ms, runtime wire bytes ${wire - wireBefore}, output ${JSON.stringify(r1.text)}`);
ok(r1.text.trim() === "int", "T2. first Run output is 'int'");
ok(!/longer than 5 seconds|Stopped/.test(r1.text), "T2. no timeout message although loading took " + (r1.ms / 1000).toFixed(1) + " s (> 5 s)");
ok(r1.ms > 5000, "T2. loading really exceeded the 5 s code timeout (throttling effective): " + r1.ms + " ms");
// 3. second run
const r2 = await click("#run");
console.log(`second Run: ${r2.ms} ms`);
ok(r2.text.trim() === "int", "T3. second run works");
// 4. timeout still works under throttling, and the restart reloads from cache (no big re-download)
await page.fill("#code", "while True: pass");
const w4 = wire;
const r4 = await click("#run");
console.log(`timeout run: ${r4.ms} ms ${JSON.stringify(r4.text.trim())}`);
ok(/longer than 5 seconds/.test(r4.text), "T4. endless loop stopped by 5 s timeout (throttled)");
await page.waitForFunction(() => document.getElementById("status").textContent === "Ready.", null, { timeout: 120000 });
const tRestart = Date.now();
await page.fill("#code", "print('alive')");
const r5 = await click("#run");
console.log(`run after timeout (worker re-created from HTTP cache): ${r5.ms} ms, extra wire bytes since timeout run start: ${wire - w4}`);
ok(r5.text.trim() === "alive", "T4. runner works after timeout");
ok(wire - w4 < 100000, `T4. restart did not re-download the runtime (wire +${wire - w4} B; only worker.js etc.)`);
ok(reqs.every((u) => u.startsWith(origin + "/")), "T5. only same-origin requests");
ok(errors.length === 0, "no page errors " + errors.join(";"));
console.log("total wire bytes (gzip):", wire);
await browser.close(); server.close();
console.log(failed ? `${failed} FAILED` : "ALL PASSED");
process.exit(failed ? 1 : 0);
