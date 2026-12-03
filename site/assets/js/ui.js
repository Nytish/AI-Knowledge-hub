// Exercise runner UI (classic script, so the page also works when opened as a file) for lesson pages. Loaded as a small module; the Python runtime is NOT loaded until the first Run.
// runner.js / worker.js are the browser-runner prototype files (copied at build time); Pyodide is self-hosted.
(function () {
const root = document.querySelector(".kb-runner");
if (root) init(root);

function init(root) {
  const $ = (id) => document.getElementById(id);
  const ui = root.querySelector(".kb-runner__ui");
  const data = JSON.parse($("kb-runner-data").textContent);
  const timeoutSecs = Number(root.dataset.timeout || 5);
  const sel = $("kb-exercise"), task = $("kb-task"), code = $("kb-code"), out = $("kb-output"), status = $("kb-status");
  const runBtn = $("kb-run"), checkBtn = $("kb-check"), stopBtn = $("kb-stop"), resetBtn = $("kb-reset");
  const DOWNLOAD = "about 6 MB";
  const IDLE = `Python is not loaded yet. Pressing Run downloads ${DOWNLOAD} once (then your browser keeps it).`;
  const drafts = {};
  let current = data[0];
  let runner = null, loadTimer = null;

  const blockedReason =
    root.dataset.runtime === "absent" ? "The Python runtime is not bundled in this build, so code cannot run here. Use the notebook (Google Colab or Jupyter) for the exercises."
    : root.dataset.runtime === "offline" ? "This is a downloaded copy of the site. The in-browser runner is only available on the online site. Use the notebook in Jupyter, or Google Colab."
    : location.protocol === "file:" ? "The runner cannot start from a page opened as a file. Serve the site over http (for example: python -m http.server) or use the online site."
    : "";

  function add(text, cls) {
    const s = document.createElement("span");
    if (cls) s.className = cls;
    s.textContent = text;
    out.appendChild(s);
  }
  function setButtons(state) {
    const busy = state === "running" || state === "loading";
    const blocked = !!blockedReason || state === "failed";
    runBtn.disabled = checkBtn.disabled = busy || blocked;
    stopBtn.disabled = state !== "running";
    resetBtn.disabled = busy;
  }
  function onState(s) {
    clearInterval(loadTimer);
    if (s === "loading") {
      const t0 = Date.now();
      const tick = () => { status.textContent = `Downloading and starting Python (${DOWNLOAD}, first time only)... ${Math.round((Date.now() - t0) / 1000)} s`; };
      tick(); loadTimer = setInterval(tick, 1000);
    } else {
      status.textContent = { idle: IDLE, ready: "Ready.", running: "Running...", failed: "Python could not start in this browser. Use the notebook instead." }[s] || "";
    }
    setButtons(s);
  }
  async function ensureRunner() {
    if (runner) return runner;
    const mod = await import("./runner.js"); // first Run only
    runner = new mod.PyRunner({
      timeoutMs: timeoutSecs * 1000,
      onOutput: (t, stream) => add(t, stream === "stderr" ? "stderr" : ""),
      onState,
    });
    window.__kbRunner = runner; // test hook
    return runner;
  }
  function show(res) {
    const e = res.error;
    if (res.status === "timeout") add(`Stopped: your code ran longer than ${res.seconds} seconds (maybe an endless loop). Python was restarted.\n`, "errline");
    else if (res.status === "stopped") add("Stopped. Python was restarted.\n", "errline");
    else if (res.status === "check_passed") { if (!out.textContent.includes("Correct!")) add("Correct!\n", "ok"); }
    else if (res.status === "check_failed") add("Not yet. Hint: " + String(res.hint).replace(/^Not yet\.?\s*(Hint:\s*)?/, "") + "\n", "errline");
    else if (e) {
      if (e.line) add(`Problem on line ${e.line} of ${res.status === "check_error" ? "the check" : "your code"}:\n`);
      add(e.last_line + "\n", "errline");
      if (e.kind === "TypeError") add("Tip: a TypeError often means two different types were mixed, such as text and a number. Convert with str(), int() or float().\n");
      if (e.kind === "NameError") add("Tip: a NameError means a name does not exist yet. Check the spelling and that your code creates it.\n");
    } else if (res.status === "ok" && !out.textContent) add("Finished. Your code printed nothing.\n");
  }
  async function go(withCheck) {
    if (blockedReason) return;
    out.textContent = "";
    drafts[current.id] = code.value;
    let r;
    try { r = await ensureRunner(); } catch (err) { status.textContent = "Could not load the runner: " + err.message; return; }
    const res = await r.run(code.value, withCheck ? current.check : null);
    out.dataset.finished = String((+out.dataset.finished || 0) + 1); // test hook
    show(res);
  }
  function choose(id) {
    drafts[current.id] = code.value;
    current = data.find((e) => e.id === id) || data[0];
    task.innerHTML = current.task_html;
    code.value = drafts[current.id] ?? current.starter;
    out.textContent = "";
  }

  for (const e of data) sel.add(new Option(`${e.level ? e.level[0].toUpperCase() + e.level.slice(1) + ": " : ""}${e.title}`, e.id));
  sel.addEventListener("change", () => choose(sel.value));
  runBtn.addEventListener("click", () => go(false));
  checkBtn.addEventListener("click", () => go(true));
  stopBtn.addEventListener("click", () => runner && runner.stop());
  resetBtn.addEventListener("click", () => { code.value = current.starter; delete drafts[current.id]; out.textContent = ""; });
  choose(data[0].id);
  ui.hidden = false;
  if (blockedReason) { status.textContent = blockedReason; setButtons("idle"); }
  else { status.textContent = IDLE; setButtons("idle"); }
}
})();
