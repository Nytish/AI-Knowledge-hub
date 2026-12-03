"""Orchestrator-only: merge verified resource entries (YAML list) into resources/catalogue.yaml, appending new ids and
replacing existing ids. Usage: python scripts/orchestrator/merge_resources.py resources/pending/verified-*.yaml"""
import sys, yaml
from pathlib import Path
C = Path("resources/catalogue.yaml")
text = C.read_text()
header = "".join(l for l in text.splitlines(True) if l.startswith("#"))
cat = yaml.safe_load(text)
by = {r["id"]: i for i, r in enumerate(cat["resources"])}
n_new = n_upd = 0
for f in sys.argv[1:]:
    for r in yaml.safe_load(Path(f).read_text()) or []:
        if r["id"] in by: cat["resources"][by[r["id"]]] = r; n_upd += 1
        else: by[r["id"]] = len(cat["resources"]); cat["resources"].append(r); n_new += 1
class D(yaml.SafeDumper): pass
D.add_representer(type(None), lambda d, _: d.represent_scalar("tag:yaml.org,2002:null", ""))
C.write_text(header + yaml.dump(cat, Dumper=D, sort_keys=False, allow_unicode=True, width=110))
print(f"new {n_new}, updated {n_upd}, total {len(cat['resources'])}")
