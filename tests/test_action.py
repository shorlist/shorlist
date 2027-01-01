"""The generic CycloneDX adapter, the comparison of two results, and the body of action.yml."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generator"))
from shorlist.adapters import ADAPTERS  # noqa: E402
from shorlist.adapters.base import ScannerFailed  # noqa: E402
from shorlist.compare import compare, markdown  # noqa: E402

FAKE = str(ROOT / "tests/fixtures/fake_scanner.py")


def adapter(*tail):
    return ADAPTERS["cyclonedx"]([sys.executable, FAKE, "{tree}", *tail])


@pytest.fixture
def place(tmp_path):
    tree, work = tmp_path / "t r e e", tmp_path / "work"
    tree.mkdir(), work.mkdir()
    (tree / "a.py").write_text("x = 1\nrsa.generate()\n")
    return tree, work


@pytest.mark.parametrize("tail", [("{out}",), ("-",), ("{out}", "gate")])
def test_reads_the_cbom_from_the_file_or_stdout_whatever_the_exit_code(place, tail):
    assert [(r.path, r.line, r.family, r.is_use) for r in adapter(*tail).scan(*place)] == [("a.py", 2, "RSA", True)]


def test_no_cbom_is_an_error_of_the_row_and_says_why(place):
    with pytest.raises(ScannerFailed, match="(?s)exit 1.*no licence found"):
        adapter("{out}", "broken").scan(*place)


def test_json_that_is_no_cbom_is_an_error_and_not_an_empty_result(place):
    a = ADAPTERS["cyclonedx"]([sys.executable, "-c", "print('{}')", "{tree}"])
    with pytest.raises(ScannerFailed, match="not a CycloneDX document"):
        a.scan(*place)


def test_a_command_that_cannot_start_stops_the_run(place):
    with pytest.raises(OSError):
        ADAPTERS["cyclonedx"](["/no/such/scanner", "{tree}"]).scan(*place)


def test_the_command_needs_the_tree():
    with pytest.raises(SystemExit, match="{tree}"):
        ADAPTERS["cyclonedx"](["mytool"])


def test_the_name_is_the_users(monkeypatch):
    monkeypatch.setenv("SHORLIST_SCANNER", "mytool 1.2")
    assert adapter("{out}").version() == "mytool 1.2"
    monkeypatch.delenv("SHORLIST_SCANNER")
    assert adapter("{out}").version() == "unnamed scanner"


def result(sha, **rows):
    return {"catalogue": {"sha256": sha}, "rows": [
        {"id": i.replace("_", "-"), "axis": "quantum", "negative": o in ("ok", "false_alarm"), "outcome": o}
        for i, o in rows.items()]}


def test_only_shared_rows_are_compared():
    c = compare(result("a", SL_1="hit", SL_2="miss", SL_3="ok", SL_4="hit", SL_5="miss"),
                result("b", SL_1="miss", SL_2="hit", SL_3="false_alarm", SL_5="file_only", SL_9="miss"))
    assert [r["id"] for r in c["worse"]] == ["SL-1", "SL-3"] and [r["id"] for r in c["better"]] == ["SL-2"]
    assert (c["shared"], c["only_in_base"], c["only_in_new"], c["same_catalogue"]) == (4, 1, 1, False)
    assert "not the same one" in markdown(c)


def test_a_row_the_scanner_no_longer_finishes_is_worse():
    assert compare(result("a", SL_1="hit"), result("a", SL_1="scanner_error"))["worse"]


def test_a_defect_still_named_in_the_fixed_file_is_not_good():
    a, b = result("a", SL_1="hit"), result("a", SL_1="hit")
    a["rows"][0]["fix"], b["rows"][0]["fix"] = {"outcome": "ok"}, {"outcome": "false_alarm"}
    assert compare(a, b)["worse"][0]["after"] == "hit, fixed file false_alarm"


def test_no_input_is_put_into_the_script_text():
    for step in yaml.safe_load((ROOT / "action.yml").read_text())["runs"]["steps"]:
        assert "${{" not in step.get("run", "")


def test_the_descriptions_hold_no_expression():
    """GitHub evaluates them too and refuses the whole action (seen on the first run there, 2027-01-01)."""
    d = yaml.safe_load((ROOT / "action.yml").read_text())
    assert not [k for k, v in d["inputs"].items() if "${{" in v["description"] + str(v.get("default", ""))]


@pytest.mark.skipif(sys.platform != "linux", reason="the action is a bash script")
def test_the_action_end_to_end(tmp_path):
    """A small catalogue, so that it takes seconds: every 40th file of forms/, the real schema and generator."""
    import shutil
    small = tmp_path / "cat"
    shutil.copytree(ROOT, small, ignore=shutil.ignore_patterns(".git", "forms", "results", "candidates", "__pycache__"))
    for f in sorted((ROOT / "forms").rglob("*.yaml"))[::80]:
        to = small / f.relative_to(ROOT)
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(f, to)
    ws = tmp_path / "work space"
    ws.mkdir()
    (ws / "scan.sh").write_text(f'#!/bin/sh\nexec "{sys.executable}" "{FAKE}" "$@"\n')
    (ws / "scan.sh").chmod(0o755)

    def go(mode, **env):
        out, summary = ws / "out", ws / "summary"
        out.write_text(""), summary.write_text("")
        p = subprocess.run(["bash", str(small / "tools/action.sh")], cwd=ws, capture_output=True, text=True, env={
            **os.environ, "SL_COMMAND": "./scan.sh {tree} {out} " + mode, "SHORLIST_SCANNER": "fake 1", "SL_ADAPTER": "cyclonedx",
            "SL_BASELINE": "", "SL_FAIL": "false", "SL_PARALLEL": "3", "SL_OUT": "r.json", "SHORLIST_PYTHON": sys.executable,
            "GITHUB_OUTPUT": str(out), "GITHUB_STEP_SUMMARY": str(summary), **env})
        return p, out.read_text(), summary.read_text()

    p, out, summary = go("")
    assert p.returncode == 0, p.stderr
    assert out == f"result={ws}/r.json\n" and "fake 1 recognises" in summary and "| SL-" not in summary
    r = json.loads((ws / "r.json").read_text())
    assert r["scanner"]["version"] == "fake 1" and r["summary"]["positive"]["hit"] > 0
    (ws / "r.json").rename(ws / "base.json")

    p, _, summary = go("blind", SL_BASELINE="base.json")
    worse = int(re.search(r"(\d+) worse", summary)[1])
    assert p.returncode == 0 and worse >= r["summary"]["positive"]["hit"]
    assert go("blind", SL_BASELINE="base.json", SL_FAIL="true")[0].returncode == 1
    assert go("", SL_BASELINE="base.json", SL_FAIL="true")[0].returncode == 0
    assert go("", SL_BASELINE="none.json")[0].returncode == 2
    # The example in the README: the result is written over the baseline it was compared with.
    shutil.copy(ws / "base.json", ws / "r.json")
    assert go("blind", SL_BASELINE="r.json", SL_FAIL="true")[0].returncode == 1
    p = go("broken")[0]
    assert p.returncode == 2 and "no readable result on any row" in p.stderr
    assert go("", SL_PARALLEL="2; id")[0].returncode == 2
