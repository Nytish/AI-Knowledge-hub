// PyRunner: owns the Web Worker, enforces a timeout by terminating and re-creating it.
export class PyRunner {
  constructor({ timeoutMs = 5000, onOutput = () => {}, onState = () => {} } = {}) {
    this.timeoutMs = timeoutMs;
    this.onOutput = onOutput;
    this.onState = onState; // "idle" | "loading" | "ready" | "running" | "failed"
    this.info = null;
    this.worker = null; // lazy: the worker (and the ~6 MB runtime download) starts on the first run()
    this.busy = false;
    this.onState("idle");
  }
  _start() {
    this.worker = new Worker(new URL("./worker.js", import.meta.url), { type: "module" });
    this.pending = null;
    this.onState("loading");
    this.ready = new Promise((resolve, reject) => { this._readyRes = resolve; this._readyRej = reject; });
    this.ready.catch(() => {});
    const w = this.worker;
    w.onmessage = (ev) => {
      if (w !== this.worker) return;
      const m = ev.data;
      if (m.type === "ready") { this.info = m; this.onState("ready"); this._readyRes(m); }
      else if (m.type === "fatal") { this.onState("failed"); this._readyRej(new Error(m.message)); }
      else if (m.type === "output") this.onOutput(m.text, m.stream);
      else if (m.type === "done" && this.pending && this.pending.id === m.id) {
        clearTimeout(this.pending.timer);
        const p = this.pending; this.pending = null;
        this.onState("ready");
        p.resolve(m.result);
      }
    };
    w.onerror = (e) => { if (w === this.worker) { this.onState("failed"); this._readyRej(new Error(e.message || "worker error")); } };
  }
  _restart() { this.worker.terminate(); this._start(); }
  // Returns {status, ...}. status: ok | error | check_failed | check_passed | check_error | timeout | stopped
  async run(code, check = null) {
    if (this.pending || this.busy) return { status: "error", error: { kind: "Busy", message: "Already running", last_line: "Already running", line: null } };
    if (!this.worker) this._start(); // first Run click: download + start Python (not counted toward the code timeout)
    this.busy = true;
    try { await this.ready; } catch (e) { this.busy = false; return { status: "error", error: { kind: "LoadError", message: e.message, last_line: "Could not start Python: " + e.message, line: null } }; }
    const id = (this._id = (this._id || 0) + 1);
    this.busy = false;
    return new Promise((resolve) => {
      // the timeout starts only now, after the runtime is ready
      const timer = setTimeout(() => {
        this.pending = null; this._restart();
        resolve({ status: "timeout", seconds: this.timeoutMs / 1000 });
      }, this.timeoutMs);
      this.pending = { id, timer, resolve };
      this.onState("running");
      this.worker.postMessage({ id, code, check });
    });
  }
  stop() {
    if (!this.pending) return false;
    clearTimeout(this.pending.timer);
    const p = this.pending; this.pending = null;
    this._restart();
    p.resolve({ status: "stopped" });
    return true;
  }
}

// Exercise-check mode: runs learner code, then the check snippet in the same namespace.
export function checkExercise(runner, code, checkCode) { return runner.run(code, checkCode); }

// Exercises mirror the notebook convention: starter with `...`, check cell with assert + hint.
export const EXERCISES = {
  "warm-up": {
    title: "Warm-up: four variables",
    task: "Create city (text) = \"Lisbon\", temperature (decimal) = 18.5, rainy_days (whole number) = 7, is_raining (true/false) = False.",
    starter: "city = ...\ntemperature = ...\nrainy_days = ...\nis_raining = ...\n",
    check:
`assert city == "Lisbon" and isinstance(city, str), "city must be the text \\"Lisbon\\" (put it in quotes)."
assert temperature == 18.5 and isinstance(temperature, float), "temperature must be the decimal number 18.5."
assert rainy_days == 7 and type(rainy_days) is int, "rainy_days must be the whole number 7 (no decimal point)."
assert is_raining is False, "is_raining must be False (no quotes, capital F)."
`,
  },
  practice: {
    title: "Practice: convert and calculate",
    task: "price_text and quantity_text arrive as text. Convert them and compute total_cost as a float.",
    starter: "price_text = \"249.50\"\nquantity_text = \"3\"\ntotal_cost = ...\n",
    check:
`assert total_cost == 748.5, "total_cost should be 748.5 (price times quantity). Convert with float() and int() first."
assert isinstance(total_cost, float), "total_cost should be a float."
`,
  },
  challenge: {
    title: "Challenge: fix the scorecard line",
    task: "The commented line would crash with TypeError. Write summary so it equals \"Runs: 45\" exactly.",
    starter: "runs = 45\n# summary = \"Runs: \" + runs   # TypeError: text + number\nsummary = ...\n",
    check:
`assert summary == "Runs: 45", "summary must be exactly \\"Runs: 45\\". Convert the number to text with str()."
assert isinstance(runs, int), "runs must still be a whole number (int)."
`,
  },
};
