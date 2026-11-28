"""Adapter for cbom-tools (https://github.com/Lennonhaha/fibemate-tools, `cbom-tools` on npm).

cbom-tools is a dependency-free Node.js scanner that writes CycloneDX 1.7 (or 1.6) CBOM JSON.
It reads source files (`.js/.cjs/.mjs/.ts/.tsx/.jsx`, `.c/.cc/.cpp/.cxx/.h/.hh/.hpp`, `.py`,
`.java`, `.go`, `.kt/.kts`, `.cs`, `.rs`, `.swift`, `.rb`, `.php`), `.yaml/.yml`, `.json` and
`.toml`, and `package.json` dependencies (README, "Scans" and "What this tool does NOT do" at
v0.3.2). Comment text is read too: the scanner reports a name wherever it appears, and it has
no not-a-use marker, so every Record here carries is_use=True.

Output read: `components[]` of type `cryptographic-asset`, with the source position in
`evidence.occurrences[]` (`location` relative to the scanned tree, `line`). CycloneDX 1.7
`algorithmProperties.algorithmFamily` is not emitted by this scanner (it emits `primitive`
only, e.g. `pke` for RSA/EC keys and `hash` for digests), so the family comes from the
component name through the shared vocabulary in `_cyclonedx.py` ("RSA", "ML-KEM-768",
"AES-256-GCM"); names outside `schema/families.yaml` ("HMAC", "PBKDF2") stay as they are and
the scorer ignores them.

Role: `primitive` is `pke` for both RSA and EC keys, which does not say which role the key
has, so `_cyclonedx.component_role` returns None for those; the scorer then falls back to the
family's intrinsic role from `families.yaml`. `signature` and `kem` are mapped as usual.

Size: cbom-tools emits no `relatedCryptoMaterialProperties.size` at 0.3.2, so `size` is None
and rows whose `expected.size` is a number score `size_ok: false`. Key sizes that appear only
in the call (`key_size=2048`) are not lifted into the component; that is a gap of the scanner,
not of this adapter, and is left visible rather than guessed.

CWE: no CWE is emitted, so the defect axis scores as miss by construction. Also left visible.

Invocation: one fixed command per row, no per-row flags:
`node <path to cbom-scan.cjs> --dir <tree> --out <workdir>/cbom.json --spec 1.7`.
Resolution order for the scanner: an explicit `--command` (argv words), else
`$CBOM_TOOLS_SCAN` (path to `cbom-scan.cjs`, run with `node`), else `cbom-scan` on PATH,
else `cbom-tools` on PATH (with the `scan` subcommand). No network, no container: the scanner
is pure Node.js with zero dependencies.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

from . import _cyclonedx
from .base import Adapter, Record, ScannerTimeout

TIMEOUT = 120


def _resolve_command() -> list[str]:
    env = os.environ.get("CBOM_TOOLS_SCAN")
    if env:
        return ["node", env]
    for name, args in (("cbom-scan", []), ("cbom-tools", ["scan"])):
        exe = shutil.which(name)
        if exe:
            return [exe] + args
    raise RuntimeError(
        "cbom-tools not found: pass --command \"node <cbom-scan.cjs>\" or set CBOM_TOOLS_SCAN, "
        "or put cbom-scan / cbom-tools on PATH")


class CbomToolsAdapter(Adapter):
    name = "cbom-tools"

    def __init__(self, command: list[str] | None = None):
        super().__init__(command or _resolve_command())

    def _version(self) -> str:
        """The version in the package.json beside the scanner, else `node`'s one-line --eval."""
        if self.command[0] == "node" and Path(self.command[1]).suffix in (".cjs", ".js"):
            pkg = Path(self.command[1]).resolve().parent / "package.json"
            if pkg.exists():
                try:
                    return str(json.loads(pkg.read_text(encoding="utf-8"))["version"])
                except (ValueError, KeyError):
                    pass
        return "unknown"

    def version(self) -> str:
        return f"cbom-tools {self._version()}"

    def scan(self, tree: Path, workdir: Path) -> list[Record]:
        out = workdir / "cbom.json"
        argv = self.command + ["--dir", str(tree), "--out", str(out), "--spec", "1.7"]
        try:
            p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=TIMEOUT, cwd=str(workdir))
        except subprocess.TimeoutExpired:
            raise ScannerTimeout(f"{self.name}: {tree.parent.name} timed out after {TIMEOUT} s")
        (workdir / "stderr.txt").write_text((p.stderr or "") + (p.stdout or ""), encoding="utf-8")
        if not out.exists():
            raise RuntimeError(f"{self.name} wrote no BOM (exit {p.returncode}): "
                               f"{(p.stderr or '').strip()[-500:]}")
        return self.parse(json.loads(out.read_text(encoding="utf-8")))

    @staticmethod
    def parse(bom: dict) -> list[Record]:
        return _cyclonedx.records(bom)
