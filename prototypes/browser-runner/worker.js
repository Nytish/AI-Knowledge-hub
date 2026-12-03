// Web Worker: loads self-hosted Pyodide and runs learner code. No network use except
// fetching Pyodide files from the same origin (vendor/pyodide/).
import { loadPyodide } from "./vendor/pyodide/pyodide.mjs";

const MAX_OUTPUT_CHARS = 20000; // protects the page from print-loops
let out = "";
let truncated = false;
function emit(text, stream) {
  if (truncated) return;
  out += text;
  if (out.length > MAX_OUTPUT_CHARS) {
    truncated = true;
    postMessage({ type: "output", stream, text: text.slice(0, 200) + "\n[output cut: too long]\n" });
    return;
  }
  postMessage({ type: "output", stream, text: text + "\n" });
}

const BOOT = `
import sys, builtins, json, traceback

def _no_input(prompt=""):
    raise RuntimeError("input() is not available in this browser runner. Put the value in a variable instead, e.g. name = 'Ada'.")
builtins.input = _no_input

USER_FILE = "<your code>"
CHECK_FILE = "<check>"

def _describe(e, tb_filename):
    line = None
    if isinstance(e, SyntaxError) and e.filename == tb_filename:
        line = e.lineno
    else:
        t = e.__traceback__
        while t is not None:
            if t.tb_frame.f_code.co_filename == tb_filename:
                line = t.tb_lineno
            t = t.tb_next
    last = traceback.format_exception_only(type(e), e)[-1].strip()
    return {"kind": type(e).__name__, "message": str(e), "last_line": last, "line": line}

def run_user(code, check=None):
    ns = {"__name__": "__main__"}
    try:
        exec(compile(code, USER_FILE, "exec"), ns)
    except BaseException as e:
        return json.dumps({"status": "error", "error": _describe(e, USER_FILE)})
    if check is None:
        return json.dumps({"status": "ok"})
    try:
        exec(compile(check, CHECK_FILE, "exec"), ns)
    except AssertionError as e:
        return json.dumps({"status": "check_failed", "hint": str(e) or "The check did not pass."})
    except BaseException as e:
        return json.dumps({"status": "check_error", "error": _describe(e, CHECK_FILE)})
    return json.dumps({"status": "check_passed"})
`;

let pyodide;
async function init() {
  pyodide = await loadPyodide({ indexURL: new URL("./vendor/pyodide/", import.meta.url).href });
  pyodide.setStdout({ batched: (s) => emit(s, "stdout") });
  pyodide.setStderr({ batched: (s) => emit(s, "stderr") });
  await pyodide.runPythonAsync(BOOT);
  postMessage({ type: "ready", version: pyodide.version, python: pyodide.runPython("import sys; sys.version.split()[0]") });
}

const ready = init().catch((e) => postMessage({ type: "fatal", message: String(e) }));

self.onmessage = async (ev) => {
  const { id, code, check } = ev.data;
  await ready;
  out = ""; truncated = false;
  try {
    const fn = pyodide.globals.get("run_user");
    const res = fn(code, check == null ? undefined : check);
    fn.destroy();
    postMessage({ type: "done", id, result: JSON.parse(res) });
  } catch (e) {
    postMessage({ type: "done", id, result: { status: "error", error: { kind: "InternalError", message: String(e), last_line: String(e), line: null } } });
  }
};
