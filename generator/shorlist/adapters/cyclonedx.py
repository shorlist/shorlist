"""Adapter for any scanner that writes a CycloneDX CBOM (JSON, 1.6 or 1.7).

The command line comes from the user, with two placeholders:
    {tree}  the directory to scan (required)
    {out}   the file the scanner must write; without it the CBOM is read from stdout
e.g. --command 'mytool scan {tree} -o {out}'. It is started without a shell, in an empty work
directory, once per row.

Output read: what `_cyclonedx.py` reads (`cryptographic-asset` components, the family from
`algorithmFamily` or the name, the line from `evidence.occurrences[]`). No marker for
"only mentioned" is read (CycloneDX defines none for a single place), so every record is a use. A scanner that says more in its own properties
needs an adapter of its own.

A row on which the scanner writes no readable CBOM is recorded as scanner_error, with the exit
code and the end of stderr, and is not scored. A command that cannot be started stops the run.
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from . import _cyclonedx
from .base import Adapter, Record, ScannerFailed, ScannerTimeout

TIMEOUT = 120


class CycloneDXAdapter(Adapter):
    name = "cyclonedx"

    def __init__(self, command: list[str] | None = None):
        super().__init__(command)
        if not any("{tree}" in w for w in self.command):
            raise SystemExit("the cyclonedx adapter needs --command with {tree} in it, "
                             "e.g. 'mytool scan {tree} -o {out}'")

    def version(self) -> str:
        """The name and version the user gives; nothing is guessed from the command."""
        return os.environ.get("SHORLIST_SCANNER", "").strip() or "unnamed scanner"

    def scan(self, tree: Path, workdir: Path) -> list[Record]:
        out = workdir / "cbom.json"
        argv = [w.replace("{tree}", str(tree)).replace("{out}", str(out)) for w in self.command]
        try:
            p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=TIMEOUT, cwd=str(workdir))
        except subprocess.TimeoutExpired:
            raise ScannerTimeout(f"{self.name}: {tree.parent.name} timed out after {TIMEOUT} s")
        (workdir / "stderr.txt").write_text(p.stderr or "", encoding="utf-8")
        to_file = any("{out}" in w for w in self.command)
        try:
            bom = json.loads(out.read_text(encoding="utf-8") if to_file else p.stdout)
            if not isinstance(bom, dict) or bom.get("bomFormat") != "CycloneDX":
                raise ValueError("not a CycloneDX document")
        except (OSError, ValueError) as e:
            raise ScannerFailed(f"no CBOM (exit {p.returncode}; {e}): "
                                f"{(p.stderr or '').strip()[-300:]}")
        return _cyclonedx.records(bom)
