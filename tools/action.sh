#!/usr/bin/env bash
# Body of action.yml. Needs python3 (3.10 or newer) with venv; everything else goes into a temporary directory.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
printf -v start %q "$PWD"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
[[ $SL_PARALLEL =~ ^[1-9][0-9]?$ ]] || { echo "parallel must be a number from 1 to 99" >&2; exit 2; }
out=$(realpath -m -- "$SL_OUT")
if [[ -n $SL_BASELINE && ! -f $SL_BASELINE ]]; then echo "baseline not found: $SL_BASELINE" >&2; exit 2; fi
# A copy: the new result may be written over the file it is compared with.
[[ -z $SL_BASELINE ]] || { cp -- "$SL_BASELINE" "$tmp/baseline"; SL_BASELINE=$tmp/baseline; }
# SHORLIST_PYTHON: a Python that already has requirements.txt (our tests use it).
py=${SHORLIST_PYTHON:-}
if [[ -z $py ]]; then
  python3 -m venv "$tmp/venv"
  py=$tmp/venv/bin/python
  "$py" -m pip install -q -r "$here/requirements.txt"
fi
# A command given by a relative path (./mytool) is meant from the workspace; the rows run elsewhere.
case $SL_COMMAND in ./*|../*) SL_COMMAND="$start/$SL_COMMAND" ;; esac
cd "$here/generator"
pids=()
for ((i = 0; i < SL_PARALLEL; i++)); do
  "$py" -m shorlist run --adapter "$SL_ADAPTER" --command "$SL_COMMAND" \
    --shard "$i/$SL_PARALLEL" --out "$tmp/$i.json" &
  pids+=($!)
done
failed=0
for p in "${pids[@]}"; do wait "$p" || failed=1; done
((failed == 0)) || { echo "the measurement did not finish" >&2; exit 2; }
"$py" -m shorlist merge --out "$out" --md "$tmp/all.md" "$tmp"/[0-9]*.json > /dev/null
summary=${GITHUB_STEP_SUMMARY:-/dev/stdout}
# The tables of a result run to thousands of rows; the page of the run gets the head, the file has the rest.
sed '/^| id | decoy | outcome/,$d' "$tmp/all.md" >> "$summary"
[[ -z ${GITHUB_OUTPUT:-} ]] || echo "result=$out" >> "$GITHUB_OUTPUT"
if "$py" -c 'import json,sys; r=json.load(open(sys.argv[1])); sys.exit(r["scanner_error"]["n"] < len(r["rows"]))' "$out"; then
  echo "the scanner gave no readable result on any row; see raw output: the command may be wrong" >&2; exit 2
fi
if [[ -n $SL_BASELINE ]]; then
  flag=(); [[ $SL_FAIL != true ]] || flag=(--fail-on-worse)
  "$py" -m shorlist compare "$SL_BASELINE" "$out" --md "$tmp/cmp.md" ${flag[@]+"${flag[@]}"} && rc=0 || rc=$?
  cat "$tmp/cmp.md" >> "$summary"
  exit "$rc"
fi
