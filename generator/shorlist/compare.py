"""Compare two results of one scanner, row by row.

Only rows that are in both results are compared: a row added to the catalogue later never makes
a scanner look worse. Every row counts on its own axis; the axes are not added up.
"""
from __future__ import annotations

GOOD = {"hit", "ok"}


def _state(s: dict) -> str:
    """The outcome, and for a defect row also what was said about the fixed file."""
    fix = s.get("fix", {}).get("outcome")
    return s["outcome"] + (f", fixed file {fix}" if fix and fix != "ok" else "")


def _good(s: dict) -> bool:
    return s["outcome"] in GOOD and s.get("fix", {}).get("outcome", "ok") == "ok"


def compare(base: dict, new: dict) -> dict:
    a, b = ({r["id"]: r for r in x["rows"]} for x in (base, new))
    shared = sorted(a.keys() & b.keys())
    changed = [{"id": i, "axis": b[i]["axis"], "decoy": b[i]["negative"], "before": _state(a[i]), "after": _state(b[i]),
                "change": "better" if _good(b[i]) else "worse"} for i in shared if _good(a[i]) != _good(b[i])]
    return {"shared": len(shared), "only_in_base": len(a.keys() - b.keys()), "only_in_new": len(b.keys() - a.keys()),
            "same_catalogue": base["catalogue"]["sha256"] == new["catalogue"]["sha256"],
            "better": [c for c in changed if c["change"] == "better"],
            "worse": [c for c in changed if c["change"] == "worse"]}


def markdown(c: dict, limit: int = 100) -> str:
    L = [f"**Against the baseline: {len(c['better'])} row(s) better, {len(c['worse'])} worse, of {c['shared']} in both.**", ""]
    if not c["same_catalogue"]:
        L += [f"The catalogue is not the same one: {c['only_in_new']} row(s) are new and {c['only_in_base']} gone; neither is "
              "compared. A row kept under its id may have been corrected.", ""]
    for key in ("worse", "better"):
        if c[key]:
            L += [f"| {key} | axis | decoy | before | after |", "|---|---|---|---|---|"]
            L += [f"| {r['id']} | {r['axis']} | {'yes' if r['decoy'] else ''} | {r['before']} | {r['after']} |" for r in c[key][:limit]]
            if len(c[key]) > limit:
                L.append(f"| … {len(c[key]) - limit} more | | | | |")
            L.append("")
    return "\n".join(L) + "\n"
