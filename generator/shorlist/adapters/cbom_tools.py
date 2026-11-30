"""Adapter for cbom-tools (https://github.com/Lennonhaha/fibemate-tools, `cbom-tools` on npm).

Written against cbom-tools 0.3.3. It also parses 0.3.2 output, with one behavioural
difference: at 0.3.2 a name mentioned in a comment, a log argument or a deny-list was reported
as a use, and every such mention became a Record here.

cbom-tools is a dependency-free Node.js scanner that writes CycloneDX 1.7 (or 1.6) CBOM JSON.
It reads source files (`.js/.cjs/.mjs/.ts/.tsx/.jsx`, `.c/.cc/.cpp/.cxx/.h/.hh/.hpp`, `.py`,
`.java`, `.go`, `.kt/.kts`, `.cs`, `.rs`, `.swift`, `.rb`, `.php`), `.yaml/.yml`, `.json` and
`.toml`, and `package.json` dependencies (README, "Scans" and "What this tool does NOT do" at
v0.3.3). At 0.3.3 a mention is suppressed rather than reported (comment, log argument,
deny-list, off switch keyed by the name, `#undef`, an excluded cipher-list element, a Deny
policy object), and CycloneDX has no not-a-use marker, so every Record here carries
is_use=True: suppression is omission.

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

Size: 0.3.3 emits `relatedCryptoMaterialProperties.size` for a registered identifier
(`EC-secp384r1` -> 384, `ffdhe2048` -> 2048), which `_cyclonedx.component_size` already reads;
0.3.2 emitted none, so `size` was None there. Key sizes that appear only in the call
(`key_size=2048`) are still not lifted into the component: that is a gap of the scanner, not
of this adapter, so a row whose `expected.size` is a number and whose component carries none
stays `size_ok: false`, visible rather than guessed.

CWE: no CWE is emitted, so the defect axis scores as miss by construction. Also left visible.

Invocation: one fixed command per row, no per-row flags:
`node <path to cbom-scan.cjs> --dir <tree> --out <workdir>/cbom.json --spec 1.7`.
Resolution order for the scanner: an explicit `--command` (argv words), else
`$CBOM_TOOLS_SCAN` (path to `cbom-scan.cjs`, run with `node`), else `cbom-scan` on PATH,
else `cbom-tools` on PATH (with the `scan` subcommand). No network, no container: the scanner
is pure Node.js with zero dependencies. Version: the `package.json` beside a `node <script>`
invocation, else `cbom-tools --version` (cli.cjs prints `cbom-tools 0.3.3`) from the command,
from a pinned `npx cbom-tools@0.3.3` spec, or from PATH, so every resolution path reports the
same string.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from . import _cyclonedx
from .base import Adapter, Record, ScannerTimeout

TIMEOUT = 120
VERSION_TIMEOUT = 60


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
        """`package.json` beside a `node <script>` scanner, else `cbom-tools --version`."""
        if len(self.command) > 1 and self.command[0] == "node" \
                and Path(self.command[1]).suffix in (".cjs", ".js"):
            pkg = Path(self.command[1]).resolve().parent / "package.json"
            if pkg.exists():
                try:
                    return str(json.loads(pkg.read_text(encoding="utf-8"))["version"])
                except (ValueError, KeyError):
                    pass
        return _cli_version(self.command)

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


def _cli_version(command: list[str]) -> str:
    """`cbom-tools --version` -> "0.3.3", from the resolved command or the one on PATH.

    `cbom-scan` takes no --version: run it with that flag and it scans the current directory
    and prints a BOM instead, so only the `cbom-tools` entry point is asked.
    """
    argv = _pinned_argv(command)
    if argv is None and Path(command[0]).stem == "cbom-tools":
        argv = [command[0], "--version"]
    if argv is None:
        exe = shutil.which("cbom-tools")
        if not exe:
            return "unknown"
        argv = [exe, "--version"]
    try:
        p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=VERSION_TIMEOUT)
    except (OSError, subprocess.SubprocessError):
        return "unknown"
    m = re.search(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.]+)?", (p.stdout or "") + (p.stderr or ""))
    return m.group(0) if m else "unknown"


def _pinned_argv(command: list[str]) -> list[str] | None:
    """`npx --yes cbom-tools@0.3.3 scan` -> `npx --yes cbom-tools@0.3.3 --version`.

    A pinned npx run puts the package in a temporary tree that `shutil.which` never sees, so
    ask the same spec for its version instead. Returns None when the command carries no spec.
    """
    for i, w in enumerate(command):
        if w == "cbom-tools" or w.startswith("cbom-tools@"):
            return command[:i + 1] + ["--version"]
    return None
