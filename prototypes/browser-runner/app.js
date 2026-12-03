import { PyRunner, EXERCISES } from "./runner.js";
const $ = (id) => document.getElementById(id);
const TIMEOUT_MS = 5000;
const DOWNLOAD_MB = 6; // gzip -9 total of the runtime files is 6.35 MB (see investigation doc)
const out = $("output"), status = $("status"), runBtn = $("run"), stopBtn = $("stop"), checkBtn = $("check");
$("secs").textContent = TIMEOUT_MS / 1000;

function add(text, cls) {
  const s = document.createElement("span");
  if (cls) s.className = cls;
  s.textContent = text;
  out.appendChild(s);
}
function clear() { out.textContent = ""; }

let loadTimer = null;
const IDLE_MSG = `Python is not loaded yet. Pressing Run downloads about ${DOWNLOAD_MB} MB once (then cached).`;
const runner = new PyRunner({
  timeoutMs: TIMEOUT_MS,
  onOutput: (t, stream) => add(t, stream === "stderr" ? "stderr" : ""),
  onState: (s) => {
    clearInterval(loadTimer);
    if (s === "loading") {
      const t0 = Date.now();
      const tick = () => { status.textContent = `Downloading and starting Python (about ${DOWNLOAD_MB} MB, first time only)... ${Math.round((Date.now() - t0) / 1000)} s`; };
      tick(); loadTimer = setInterval(tick, 1000);
    } else {
      status.textContent = { idle: IDLE_MSG, ready: "Ready.", running: "Running...", failed: "Python could not start in this browser." }[s];
    }
    runBtn.disabled = checkBtn.disabled = s === "running" || s === "failed" || s === "loading";
    stopBtn.disabled = s !== "running";
  },
});

function show(res) {
  const e = res.error;
  if (res.status === "timeout") add(`Stopped: your code ran longer than ${res.seconds} seconds (maybe an endless loop). Python was restarted.\n`, "errline");
  else if (res.status === "stopped") add("Stopped. Python was restarted.\n", "errline");
  else if (res.status === "check_passed") add("Correct!\n", "ok");
  else if (res.status === "check_failed") add("Not yet. Hint: " + res.hint + "\n", "errline");
  else if (e) {
    if (e.line) add(`Problem on line ${e.line} of your code:\n`);
    add(e.last_line + "\n", "errline");
    if (e.kind === "TypeError") add("Tip: a TypeError often means two different types were mixed, such as text and a number. Convert with str(), int() or float().\n");
  }
}

async function go(withCheck) {
  clear();
  const ex = EXERCISES[$("exercise").value];
  const res = await runner.run($("code").value, withCheck && ex ? ex.check : null);
  document.body.dataset.finished = String((+document.body.dataset.finished || 0) + 1); // test hook
  show(res);
  }
runBtn.addEventListener("click", () => go(false));
checkBtn.addEventListener("click", () => go(true));
stopBtn.addEventListener("click", () => runner.stop());

const sel = $("exercise");
for (const [k, v] of Object.entries(EXERCISES)) sel.add(new Option(v.title, k));
sel.addEventListener("change", () => {
  const ex = EXERCISES[sel.value];
  checkBtn.hidden = !ex;
  $("task").textContent = ex ? ex.task : "";
  if (ex) $("code").value = ex.starter;
});
window.__runner = runner; // for tests
