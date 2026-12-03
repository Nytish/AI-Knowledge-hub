"""Curriculum manifest validation: IDs, references, outcome mapping, prerequisite graph, paths and status evidence."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

from .common import Report, iter_lessons, schema_issues
from .resources import fully_verified
from .status import at_least, evidence_issues


def _find_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {n: WHITE for n in graph}
    stack: list[str] = []

    def visit(n: str) -> list[str] | None:
        colour[n] = GREY
        stack.append(n)
        for m in graph.get(n, []):
            if m not in colour:
                continue
            if colour[m] == GREY:
                return stack[stack.index(m):] + [m]
            if colour[m] == WHITE:
                found = visit(m)
                if found:
                    return found
        stack.pop()
        colour[n] = BLACK
        return None

    for n in sorted(graph):
        if colour[n] == WHITE:
            found = visit(n)
            if found:
                return found
    return None


def validate_manifest(manifest: dict, root: Path, catalogue: dict | None = None, check_paths: bool = True) -> Report:
    r = Report("curriculum manifest")
    if not isinstance(manifest, dict):
        r.error("schema", "manifest", "manifest is not a mapping")
        return r
    schema_issues("manifest", manifest, "manifest", r)
    if r.errors:  # structural problems make the semantic checks unreliable
        return r

    rules = manifest["lesson_rules"]
    modules = manifest["modules"]
    lessons = [l for _, l in iter_lessons(manifest)]
    module_of = {l["id"]: m for m, l in iter_lessons(manifest)}
    outcomes = {o["id"]: o for o in manifest["outcomes"]}
    order = {m["id"]: m["order"] for m in modules}
    lesson_by_id = {l["id"]: l for l in lessons}
    resources = {x["id"]: x for x in (catalogue or {}).get("resources", [])} if catalogue else None

    # --- unique identifiers and paths
    for kind, items in (("module", modules), ("lesson", lessons), ("outcome", manifest["outcomes"]),
                        ("project", manifest["projects"])):
        for ident, n in Counter(i["id"] for i in items).items():
            if n > 1:
                r.error("duplicate-id", ident, f"{kind} id used {n} times")
    for p, n in Counter(l["path"] for l in lessons).items():
        if n > 1:
            r.error("duplicate-path", p, f"lesson path used {n} times")
    for o, n in Counter(m["order"] for m in modules).items():
        if n > 1:
            r.error("duplicate-order", str(o), "module order value used more than once")

    # --- module / lesson structure
    for m in modules:
        for idx, l in enumerate(m["lessons"], start=1):
            if not l["id"].startswith(m["id"] + "-L"):
                r.error("lesson-module-mismatch", l["id"], f"lesson listed under module {m['id']}")
            elif l["id"] != f"{m['id']}-L{idx:02d}":
                r.error("lesson-numbering", l["id"], f"expected {m['id']}-L{idx:02d} at position {idx}")
            if not l["path"].startswith(m["path"] + "/"):
                r.error("lesson-path", l["id"], f"path {l['path']} is not inside module path {m['path']}")
        active = [l for l in m["lessons"] if l["status"] != "proposed"]
        if active and m["status"] == "proposed":
            r.warn("module-status", m["id"], "module is 'proposed' but has lessons in progress")

    # --- outcomes <-> lessons
    used: Counter = Counter()
    for l in lessons:
        for oid in l["outcomes"]:
            if oid not in outcomes:
                r.error("unknown-outcome", l["id"], f"outcome {oid} is not defined")
                continue
            used[oid] += 1
            if outcomes[oid]["module"] != module_of[l["id"]]["id"]:
                r.warn("cross-module-outcome", l["id"], f"outcome {oid} belongs to module {outcomes[oid]['module']}")
    for oid, o in outcomes.items():
        if not oid.startswith(f"OUT-{o['module']}-"):
            r.error("outcome-module-mismatch", oid, f"outcome declared for module {o['module']}")
        if o["module"] not in order:
            r.error("unknown-module", oid, f"module {o['module']} does not exist")
        if used[oid] == 0:
            r.error("orphan-outcome", oid, "no lesson covers this outcome")
        expected = {"benchmark": {"unverified", "verified"}, "extension": {"not-applicable"}}[o["origin"]]
        if o["benchmark_mapping"] not in expected:
            r.error("benchmark-mapping", oid, f"origin {o['origin']} cannot have mapping {o['benchmark_mapping']}")

    # --- prerequisites
    graph: dict[str, list[str]] = {}
    for l in lessons:
        graph[l["id"]] = []
        for key in ("prerequisites", "recommended"):
            seen = set()
            for p in l[key]:
                if p == l["id"]:
                    r.error("self-prerequisite", l["id"], f"lesson lists itself in {key}")
                elif p not in lesson_by_id:
                    r.error("unknown-prerequisite", l["id"], f"{key} {p} does not exist")
                elif p in seen:
                    r.error("duplicate-prerequisite", l["id"], f"{p} listed twice in {key}")
                else:
                    seen.add(p)
                    if key == "prerequisites":
                        graph[l["id"]].append(p)
                        if order[module_of[p]["id"]] > order[module_of[l["id"]]["id"]]:
                            r.info("forward-prerequisite", l["id"],
                                   f"depends on {p} from a later module (learners are pointed to it explicitly)")
            if key == "prerequisites" and set(l["prerequisites"]) & set(l["recommended"]):
                r.error("prereq-and-recommended", l["id"], "a lesson cannot be both required and recommended")
    cycle = _find_cycle(graph)
    if cycle:
        r.error("prerequisite-cycle", cycle[0], " -> ".join(cycle))

    # --- per-lesson metadata, files, evidence, publication order
    for l in lessons:
        d = l.get("duration_minutes")
        if d is not None and not rules["duration_minutes"]["min"] <= d <= rules["duration_minutes"]["max"]:
            r.error("duration", l["id"], f"{d} min outside {rules['duration_minutes']['min']}-{rules['duration_minutes']['max']}")
        if check_paths:
            evidence_issues(l, root, rules, r)
        if l["status"] == "published":
            for p in l["prerequisites"]:
                if lesson_by_id.get(p, {}).get("status") != "published":
                    r.error("unpublished-prerequisite", l["id"], f"published lesson depends on unpublished {p}")
        if resources is not None:
            for rid in l["resources"]:
                if rid not in resources:
                    r.error("unknown-resource", l["id"], f"resource {rid} not in resources/catalogue.yaml")
                elif at_least(l["status"], "published") and not fully_verified(resources[rid]):
                    r.error("unverified-resource", l["id"],
                            f"published lesson uses {rid} with status {resources[rid]['status']} "
                            "(publication needs url-and-licence-verified)")

    # --- projects
    pm = Counter(p["module"] for p in manifest["projects"])
    for p in manifest["projects"]:
        if p["module"] not in order:
            r.error("unknown-module", p["id"], f"module {p['module']} does not exist")
        if p["id"] != f"PRJ-{p['module']}":
            r.error("project-id", p["id"], f"expected PRJ-{p['module']}")
        for q in p["prerequisites"]:
            if q not in lesson_by_id:
                r.error("unknown-prerequisite", p["id"], f"prerequisite {q} does not exist")
        if p["status"] in ("reviewed", "published"):  # D-068: reviewed needs passing educational review + technical QA
            ev = p.get("evidence") or {}
            author = (p.get("authoring") or {}).get("drafted_by")
            for key in ("educational_review", "technical_qa"):
                rv = ev.get(key)
                if not rv or rv.get("result") != "pass":
                    r.error("missing-evidence", p["id"], f"status {p['status']} needs evidence.{key} with result pass")
                elif author and rv.get("reviewer") == author:
                    r.error("reviewer-is-author", p["id"], f"{key} reviewer must differ from the author")
            if check_paths and p.get("path") and not (root / p["path"] / "brief.md").exists():
                r.error("project-path", p["id"], f"{p['path']}/brief.md does not exist")
    for mod, n in pm.items():
        if n > 1:
            r.error("duplicate-project", mod, f"{n} projects for one module")

    statuses = Counter(l["status"] for l in lessons)
    r.stats = {
        "modules": len(modules),
        "lessons": len(lessons),
        "outcomes": len(outcomes),
        "benchmark_outcomes": sum(o["origin"] == "benchmark" for o in outcomes.values()),
        "projects": len(manifest["projects"]),
        "portfolio_projects": sum(p["tier"] == "portfolio" for p in manifest["projects"]),
        "prerequisite_edges": sum(len(v) for v in graph.values()),
        "lesson_status": dict(statuses),
    }
    return r
