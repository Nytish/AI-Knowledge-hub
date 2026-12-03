import datetime as dt
import urllib.error

import pytest

from kb.resources import (VERIFIED_STATES, check_url, classify, fully_verified, licence_confirmed,
                         validate_catalogue)

TODAY = dt.date(2026, 11, 19)


def res(**kw):
    base = {"id": "RES-A", "title": "A", "provider": "P", "url": "https://example.org/a", "kind": "documentation",
            "topics": ["python"], "level": "beginner", "languages": ["en"], "cost_access": "free-to-access",
            "requires_account": False, "license": "CC-BY-4.0", "reuse": "adapt-with-attribution",
            "attribution": "A by P, CC BY 4.0", "license_checked": "2026-11-19", "url_checked": None, "url_check_method": None,
            "status": "licence-source-verified",
            "evidence": "Fetched licence file; observed 'CC BY 4.0'."}
    base.update(kw)
    return {"schema_version": 1, "resources": [base]}


def errs(cat):
    return validate_catalogue(cat, today=TODAY).codes("error")


def test_real_catalogue_valid(real_catalogue, real_manifest):
    # real data: validate against the real calendar date (fixed TODAY is only for synthetic entries)
    r = validate_catalogue(real_catalogue, real_manifest, today=max(dt.date.today(), dt.date(2026, 11, 20)))
    assert r.ok, r.render()


def test_valid_resource():
    assert not errs(res())


def test_licence_verified_needs_evidence_and_date():
    assert "verification" in errs(res(evidence=""))
    assert "verification" in errs(res(license_checked=None))


def test_licence_verified_needs_known_licence():
    assert "verification" in errs(res(license="unknown", reuse="link-only"))


FULL = dict(status="url-and-licence-verified", url_checked="2026-11-19", url_check_method="browser")


def test_full_verification_valid_and_requires_url_fields():
    assert not errs(res(**FULL))
    assert "url-verification" in errs(res(**{**FULL, "url_checked": None}))
    assert "url-verification" in errs(res(**{**FULL, "url_check_method": None}))


def test_unverified_must_not_claim_url_checked():
    assert "url-claim" in errs(res(status="unverified", url_checked="2026-11-19", url_check_method="browser",
                                   license_checked=None, license="unknown", reuse="link-only"))
    assert "url-claim" in errs(res(url_checked="2026-11-19"))
    assert "url-claim" not in errs(res(status="needs_recheck", url_checked="2026-11-19", url_check_method="browser"))
    assert "url-claim" not in errs(res(status="dead", url_checked="2026-11-19", url_check_method="browser"))


def test_old_status_and_field_rejected():
    assert errs(res(status="verified"))


def test_redistribute_only_public_domain():
    assert "redistribute-licence" in errs(res(reuse="redistribute"))
    for lic in ("CC0-1.0", "PDDL-1.0", "Unlicense"):
        assert not errs(res(reuse="redistribute", license=lic, attribution=None))


def test_requires_account_null_allowed_but_free_with_account_needs_true():
    assert not errs(res(requires_account=None))
    assert "account-flag" in errs(res(cost_access="free-with-account", requires_account=None))
    assert not errs(res(cost_access="free-with-account", requires_account=True))


def test_future_date_errors():
    assert "future-date" in errs(res(license_checked="2026-12-31"))
    assert "future-date" in errs(res(**{**FULL, "url_checked": "2026-12-31"}))


def test_fresh_url_check_does_not_hide_stale_licence_check():
    # Behaviour changed by P1-25-REVIEW R-05: each check date ages on its own.
    old = res(**{**FULL, "license_checked": "2025-01-01", "url_checked": "2026-11-01"})
    assert "stale-check" in validate_catalogue(old, today=TODAY).codes("warning")


def test_helpers():
    assert VERIFIED_STATES == ("licence-source-verified", "url-and-licence-verified")
    for s, lc, fv in [("licence-source-verified", True, False), ("url-and-licence-verified", True, True),
                      ("unverified", False, False), ("needs_recheck", False, False), ("dead", False, False)]:
        assert licence_confirmed({"status": s}) is lc and fully_verified({"status": s}) is fv


def test_real_catalogue_url_claims_are_evidenced(real_catalogue):
    """Only entries with a recorded URL check may claim url-and-licence-verified (D-041: automated browser check)."""
    verified = [x for x in real_catalogue["resources"] if x["status"] == "url-and-licence-verified"]
    assert {"RES-PYDOCS-TUTORIAL-INTRO", "RES-PY4E-BOOK-CH02"} <= {x["id"] for x in verified}
    for x in verified:
        assert x["url_checked"] and "browser" in x["url_check_method"] and x["evidence"]
    for x in real_catalogue["resources"]:
        if x["status"] != "url-and-licence-verified":
            assert x["url_checked"] is None


def test_free_is_not_open():
    assert "open-without-licence" in errs(res(cost_access="open-licence", license="unknown", reuse="unknown",
                                              status="unverified", license_checked=None))


def test_unknown_licence_is_link_only():
    assert "reuse-without-licence" in errs(res(license="unknown", reuse="adapt-with-attribution"))


def test_attribution_required_except_public_domain():
    assert "attribution-missing" in errs(res(attribution=None))
    assert "attribution-missing" not in errs(res(attribution=None, license="CC0-1.0"))


def test_account_flag():
    assert "account-flag" in errs(res(cost_access="free-with-account", requires_account=False))


def test_dataset_cannot_be_verified_with_unknown_licence():
    assert "dataset-licence" in errs(res(kind="dataset", license="unknown", reuse="link-only"))


def test_stale_check_warns():
    r = validate_catalogue(res(license_checked="2025-01-01"), today=TODAY)
    assert "stale-check" in r.codes("warning")


def test_unknown_lesson_reference(real_manifest):
    cat = res(lessons=["M01-L99"])
    assert "unknown-lesson" in validate_catalogue(cat, real_manifest, today=TODAY).codes("error")


@pytest.mark.parametrize("status,error,expected", [
    (200, None, "ok"), (301, None, "ok"), (404, "HTTP 404", "candidate-dead"), (410, "HTTP 410", "candidate-dead"),
    (503, "HTTP 503", "needs_recheck"), (429, "HTTP 429", "needs_recheck"), (None, "URLError", "needs_recheck"),
])
def test_classify(status, error, expected):
    assert classify(status, error) == expected


class _Opener:
    """Fake opener: raises the queued exceptions, then returns a response."""
    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = 0

    def open(self, req, timeout):
        self.calls += 1
        o = self.outcomes.pop(0)
        if isinstance(o, Exception):
            raise o
        return o


class _Resp:
    def __init__(self, status, url):
        self.status, self._url = status, url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_transient_failure_retried_then_ok(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    op = _Opener([urllib.error.URLError("timeout"), _Resp(200, "https://example.org/b")])
    out = check_url("https://example.org/a", opener=op)
    assert out["recommendation"] == "ok" and out["final_url"] == "https://example.org/b" and op.calls == 2


def test_404_not_retried_and_only_candidate_dead(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    op = _Opener([urllib.error.HTTPError("u", 404, "nf", {}, None)])
    out = check_url("https://example.org/a", opener=op)
    assert out["recommendation"] == "candidate-dead" and op.calls == 1


def test_persistent_network_error_is_needs_recheck(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    op = _Opener([urllib.error.URLError("x")] * 3)
    assert check_url("https://example.org/a", opener=op)["recommendation"] == "needs_recheck"


def test_impossible_date_reported_not_crash():
    assert "invalid-date" in errs(res(license_checked="2026-13-45"))


def test_each_check_date_ages_separately():
    r = validate_catalogue(res(status="url-and-licence-verified", license_checked="2025-01-01",
                               url_checked="2026-11-18", url_check_method="browser"), today=TODAY)
    stale = [i for i in r.warnings if i.code == "stale-check"]
    assert len(stale) == 1 and "license_checked" in stale[0].message
