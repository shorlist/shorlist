"""A scanner for the tests: names RSA on every line that holds the three letters. argv: tree, out, [mode]."""
import json
import pathlib
import sys

tree, out = pathlib.Path(sys.argv[1]), sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else ""
if mode == "broken":
    sys.exit("no licence found")
comps = [] if mode == "blind" else [
    {"type": "cryptographic-asset", "name": "RSA", "cryptoProperties": {"assetType": "algorithm"},
     "evidence": {"occurrences": [{"location": str(f.relative_to(tree)), "line": n}]}}
    for f in sorted(tree.rglob("*")) if f.is_file()
    for n, line in enumerate(f.read_text(errors="replace").splitlines(), 1) if "RSA" in line.upper()]
bom = json.dumps({"bomFormat": "CycloneDX", "specVersion": "1.6", "components": comps})
print(bom) if out == "-" else pathlib.Path(out).write_text(bom)
sys.exit(1 if mode == "gate" else 0)
