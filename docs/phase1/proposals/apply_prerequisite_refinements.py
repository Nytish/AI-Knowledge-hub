# Owner-gated proposal P1-26. Dry-run by default: prints the validation result for the proposed manifest.
# To apply after owner approval, run with --apply (writes curriculum/manifest.yaml; review the diff, then make validate).
import sys, yaml, copy, json
sys.path.insert(0, "tools")
from kb.curriculum import validate_manifest
from pathlib import Path
CHANGES = {  # lesson: new prerequisites (Audit B section 2 recommendations)
 "M00-L04": ["M00-L02"], "M00-L05": ["M00-L02"],
 "M02-L01": ["M01-L08", "M00-L03"], "M02-L02": ["M02-L01", "M01-L07"],
 "M03-L04": ["M03-L01", "M02-L03"], "M03-L07": ["M03-L03"],
 "M04-L06": ["M04-L04", "M03-L04"], "M04-L07": ["M04-L04"],
 "M05-L02": ["M05-L01", "M04-L05"], "M05-L05": ["M03-L04", "M00-L03"], "M05-L06": ["M00-L03", "M03-L04"],
 "M06-L03": ["M06-L01", "M05B-L03"], "M06-L05": ["M06-L02"], "M06-L06": ["M06-L02"], "M06-L07": ["M06-L01"],
 "M07-L01": ["M05-L04", "M05-L06"],
 "CX-L03": ["M05-L01", "M02-L06"], "CX-L04": ["CX-L01", "M01-L08"],
}
RECOMMENDED = {"M07-L01": ["CX-L01"]}
# Projects: with dependency semantics, "last lesson of the module" no longer implies the whole module, so each
# module project requires every lesson of its module (filled in below).
PROJECTS = {}
m = yaml.safe_load(open("curriculum/manifest.yaml"))
new = copy.deepcopy(m)
rows = []
for mod in new["modules"]:
    for l in mod["lessons"]:
        if l["id"] in CHANGES:
            rows.append((l["id"], l["prerequisites"], CHANGES[l["id"]])); l["prerequisites"] = CHANGES[l["id"]]
        if l["id"] in RECOMMENDED:
            l["recommended"] = RECOMMENDED[l["id"]]
for p in new["projects"]:
    mod = next(x for x in new["modules"] if x["id"] == p["module"])
    PROJECTS[p["id"]] = [l["id"] for l in mod["lessons"]]
    if p["tier"] == "portfolio":  # D-040: portfolio rubrics score communication -> charts/storytelling required
        PROJECTS[p["id"]].append("M03-L07")
    p["prerequisites"] = PROJECTS[p["id"]]
r = validate_manifest(new, Path("."), yaml.safe_load(open("resources/catalogue.yaml")))
edges = sum(len(l["prerequisites"]) for mod in new["modules"] for l in mod["lessons"])
used = {p for mod in new["modules"] for l in mod["lessons"] for p in l["prerequisites"]}
dead = [l["id"] for mod in new["modules"] for l in mod["lessons"] if l["id"] not in used]
print(r.render().splitlines()[-1]); print("edges", edges, "dead-ends", dead)
for row in rows: print(row)
if "--apply" in sys.argv:
    text = open("curriculum/manifest.yaml").read()
    header = "".join(l for l in text.splitlines(True) if l.startswith("#"))
    class D(yaml.SafeDumper): pass
    D.add_representer(type(None), lambda d, _: d.represent_scalar("tag:yaml.org,2002:null", ""))
    open("curriculum/manifest.yaml", "w").write(header + yaml.dump(new, Dumper=D, sort_keys=False, allow_unicode=True,
                                                                     width=110, default_flow_style=None))
    print("applied")
