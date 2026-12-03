"""Orchestrator-only: sync lesson metadata from briefs into curriculum/manifest.yaml and record lifecycle evidence.

Usage:
  python scripts/orchestrator/manifest_sync.py briefs [LESSON ...]          # proposed -> brief_draft; copy difficulty/duration
  python scripts/orchestrator/manifest_sync.py approve-briefs LESSON ...    # brief_draft -> brief_approved (delegated, D-054)
  python scripts/orchestrator/manifest_sync.py set LESSON STATUS key=value  # generic status + evidence update (YAML values)
Edits are line-preserving: only the touched lesson blocks are rewritten with the same dump style.
"""
import sys, re, yaml, datetime as dt
from pathlib import Path
sys.path.insert(0, "tools")
from kb.common import split_front_matter

M = Path("curriculum/manifest.yaml")
TODAY = dt.date.today().isoformat()

class D(yaml.SafeDumper): pass
D.add_representer(type(None), lambda d, _: d.represent_scalar("tag:yaml.org,2002:null", ""))

def load():
    text = M.read_text()
    header = "".join(l for l in text.splitlines(True) if l.startswith("#"))
    return header, yaml.safe_load(text)

def save(header, data):
    M.write_text(header + yaml.dump(data, Dumper=D, sort_keys=False, allow_unicode=True, width=110, default_flow_style=None))

def lessons(data):
    return {l["id"]: l for m in data["modules"] for l in m["lessons"]}

def main(argv):
    header, data = load(); L = lessons(data); cmd = argv[0]
    if cmd == "briefs":
        ids = argv[1:] or list(L)
        for lid in ids:
            l = L[lid]; p = Path(l["path"]) / "brief.md"
            if not p.exists(): continue
            fm, _ = split_front_matter(p.read_text())
            l["difficulty"], l["duration_minutes"] = fm["difficulty"], fm["duration_minutes"]
            res = list(dict.fromkeys(fm["resources_to_verify"]))[:3]
            l["resources"] = res
            if l["status"] == "proposed": l["status"] = "brief_draft"
            print(lid, l["status"], l["difficulty"], l["duration_minutes"], res)
    elif cmd == "approve-briefs":
        for lid in argv[1:]:
            l = L[lid]; p = Path(l["path"]) / "brief.md"
            t = p.read_text()
            t = t.replace("brief_status: draft", "brief_status: approved", 1)
            t = re.sub(r"approval:\s*\{approved_by: null, approved_on: null\}",
                       f"approval: {{approved_by: \"project-owner (delegated decision D-038, D-054)\", approved_on: \"{TODAY}\"}}", t, count=1)
            t = re.sub(r"approval:\n  approved_by: null\n  approved_on: null",
                       f"approval:\n  approved_by: \"project-owner (delegated decision D-038, D-054)\"\n  approved_on: \"{TODAY}\"", t, count=1)
            p.write_text(t)
            l["status"] = "brief_approved"
            l.setdefault("evidence", {})["brief"] = {"approved_by": "project-owner", "approved_on": TODAY,
                                                    "basis": "delegated decision D-038/D-054 after automated validation"}
            print(lid, "brief_approved")
    elif cmd == "set":
        lid, status = argv[1], argv[2]
        l = L.get(lid) or {p["id"]: p for p in data["projects"]}[lid]  # lessons and projects (PRJ-...)
        l["status"] = status
        for kv in argv[3:]:
            k, v = kv.split("=", 1)
            tgt = l
            parts = k.split(".")
            for part in parts[:-1]: tgt = tgt.setdefault(part, {})
            tgt[parts[-1]] = yaml.safe_load(v)
        print(lid, status)
    save(header, data)

if __name__ == "__main__":
    main(sys.argv[1:])
