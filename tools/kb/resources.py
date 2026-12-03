"""Resource catalogue validation and (optional, network) link checking."""
from __future__ import annotations

import datetime as dt
import time
import urllib.error
import urllib.request
from collections import Counter

from .common import Report, schema_issues

KNOWN_NONOPEN = {"proprietary", "unknown"}
PUBLIC_DOMAIN = {"CC0-1.0", "PDDL-1.0", "Unlicense"}  # no attribution legally required
STALE_DAYS = 180
VERIFIED_STATES = ("licence-source-verified", "url-and-licence-verified")


def licence_confirmed(res: dict) -> bool:
    """True when the licence was observed (the hosted URL may not have been)."""
    return res.get("status") in VERIFIED_STATES


def fully_verified(res: dict) -> bool:
    """True only when both the licence and the hosted URL were checked."""
    return res.get("status") == "url-and-licence-verified"


def validate_catalogue(data: dict, manifest: dict | None = None, today: dt.date | None = None) -> Report:
    r = Report("resource catalogue")
    schema_issues("resource-catalogue", data, "catalogue", r)
    if r.errors:
        return r
    today = today or dt.date.today()
    items = data["resources"]
    for ident, n in Counter(x["id"] for x in items).items():
        if n > 1:
            r.error("duplicate-id", ident, f"resource id used {n} times")
    for url, n in Counter(x["url"] for x in items).items():
        if n > 1:
            r.warn("duplicate-url", url, f"URL listed {n} times")
    lesson_ids = None
    if manifest:
        lesson_ids = {l["id"] for m in manifest["modules"] for l in m["lessons"]}
    for x in items:
        w, lic = x["id"], x["license"]
        st = x["status"]
        if st in VERIFIED_STATES:
            if not x["license_checked"]:
                r.error("verification", w, f"{st} resources need license_checked")
            if not (x["evidence"] or "").strip():
                r.error("verification", w, f"{st} resources need licence evidence text")
            if lic == "unknown":
                r.error("verification", w, f"{st} requires a known licence, not 'unknown'")
        if st == "url-and-licence-verified":
            if not x["url_checked"]:
                r.error("url-verification", w, "url-and-licence-verified needs url_checked")
            if not (x["url_check_method"] or "").strip():
                r.error("url-verification", w, "url-and-licence-verified needs url_check_method")
        if x["url_checked"] and st not in ("url-and-licence-verified", "needs_recheck", "dead"):
            r.error("url-claim", w, f"status '{st}' must not claim url_checked")
        if x["reuse"] == "redistribute" and lic not in PUBLIC_DOMAIN:
            r.error("redistribute-licence", w, "reuse 'redistribute' is only for public-domain licences")
        if x["cost_access"] == "open-licence" and lic in KNOWN_NONOPEN:
            r.error("open-without-licence", w, "'open-licence' requires a recorded licence (free is not open)")
        if x["reuse"] in ("adapt-with-attribution", "redistribute-with-attribution"):
            if lic in KNOWN_NONOPEN:
                r.error("reuse-without-licence", w, f"reuse '{x['reuse']}' needs a known licence, not '{lic}'")
            if not x["attribution"] and lic not in PUBLIC_DOMAIN:
                r.error("attribution-missing", w, "reuse with attribution needs an attribution string")
        if lic in KNOWN_NONOPEN and x["reuse"] not in ("link-only", "unknown"):
            r.error("reuse-without-licence", w, "unknown/proprietary licence allows link-only use")
        if lic.startswith("custom:") and not x.get("license_url"):
            r.warn("license-url", w, "custom licence should record license_url")
        if x["cost_access"] in ("paid", "trial"):
            r.warn("not-free", w, f"{x['cost_access']} resource cannot be a required learning resource")
        if x["cost_access"] == "free-with-account" and x["requires_account"] is not True:
            r.error("account-flag", w, "free-with-account must set requires_account: true")
        if x["kind"] == "dataset" and st in VERIFIED_STATES and lic == "unknown":
            r.error("dataset-licence", w, "a dataset cannot be verified with an unknown licence")
        for field in ("license_checked", "url_checked"):
            if not x[field]:
                continue
            try:
                day = dt.date.fromisoformat(x[field])
            except ValueError:
                r.error("invalid-date", w, f"{field} '{x[field]}' is not a real calendar date")
                continue
            age = (today - day).days
            if age < 0:
                r.error("future-date", w, f"{field} is in the future")
            elif age > STALE_DAYS:  # each check ages on its own: a fresh URL check does not hide a stale licence check
                r.warn("stale-check", w, f"{field} was {age} days ago; recheck")
        if lesson_ids is not None:
            for lid in x.get("lessons", []):
                if lid not in lesson_ids:
                    r.error("unknown-lesson", w, f"lesson {lid} does not exist")
    c = Counter(x["status"] for x in items)
    r.stats = {"resources": len(items), "by_status": dict(c),
               "datasets": sum(x["kind"] == "dataset" for x in items)}
    return r


def classify(status: int | None, error: str | None) -> str:
    """Map a link-check outcome to a catalogue recommendation. A transient failure is never 'dead'."""
    if status is not None and 200 <= status < 400:
        return "ok"
    if status in (404, 410):
        return "candidate-dead"  # confirm on the next scheduled run before marking dead
    return "needs_recheck"  # timeouts, DNS, 403/429/5xx: possibly transient or bot-blocking


def check_url(url: str, timeout: float = 15, retries: int = 2, opener=None) -> dict:
    opener = opener or urllib.request.build_opener()
    last: dict = {}
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "kb-link-check/0.1"})
        try:
            with opener.open(req, timeout=timeout) as resp:
                final = resp.geturl()
                last = {"url": url, "status": resp.status, "final_url": final if final != url else None, "error": None}
                break
        except urllib.error.HTTPError as e:
            last = {"url": url, "status": e.code, "final_url": None, "error": f"HTTP {e.code}"}
            if e.code in (404, 410):
                break
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last = {"url": url, "status": None, "final_url": None, "error": type(e).__name__}
        if attempt < retries:
            time.sleep(1.5 * (attempt + 1))
    last["recommendation"] = classify(last.get("status"), last.get("error"))
    return last


def check_links(data: dict, opener=None) -> Report:
    r = Report("resource link check")
    results = []
    for x in data["resources"]:
        res = check_url(x["url"], opener=opener)
        results.append(res)
        rec = res["recommendation"]
        if rec == "ok":
            if res["final_url"]:
                r.info("redirect", x["id"], f"redirects to {res['final_url']} (record redirect_url)")
        else:
            r.warn(rec, x["id"], f"{res['error'] or res['status']} -- recommendation: {rec}")
    r.stats = {"checked": len(results), "results": Counter(z["recommendation"] for z in results)}
    return r
