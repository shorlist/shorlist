# ShorList

**An open catalogue of the cryptographic forms Shor's algorithm breaks — and the
post-quantum ones that replace them.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23974515.svg)](https://doi.org/10.5281/zenodo.23974515)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA)
[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Version 0.5.0](https://img.shields.io/badge/version-0.5.0-informational.svg)](VERSION)
[![Rows: 2294](https://img.shields.io/badge/rows-2294-success.svg)](forms/)
[![ci](https://github.com/shorlist/shorlist/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/shorlist/shorlist/actions/workflows/ci.yml)

For **scanner vendors**, who want to show what their tool recognises against a public list,
and for **firms that buy scanners**, who want to compare tools on the same rows before they
choose one.

ShorList is a versioned, citable list of *forms*: the concrete ways in which a public-key
algorithm appears in source code and configuration text. Each row is one form, the minimal
file it stands in, what a scanner should report for it, and the primary source that defines
it. A generator plants every row into its own minimal tree, runs a scanner on it and scores
the output, so any cryptographic-inventory tool can be measured against the same public
denominator, repeatably.

Since v0.2 the catalogue is scored on **three axes, reported apart**: *quantum* (the
headline: Shor-vulnerable and post-quantum forms), *weak* (classically weak algorithms and
parameters, anchored on NIST SP 800-131A Rev. 2 and similar) and *defect* (misuse such as
ECB, a constant IV or disabled certificate validation, scored on the CWE). A scanner gains
or loses nothing on the quantum axis for a weak or a defect row.

```mermaid
flowchart LR
    C["ShorList v0.5.0<br/>2294 rows, a primary source on each"] --> Q["quantum<br/>1736 rows (204 decoys)<br/>Shor-vulnerable + post-quantum"]
    C --> W["weak<br/>339 rows (33 decoys)<br/>SHA-1, MD5, 3DES, RSA-1024, BN254, Rainbow …"]
    C --> D["defect<br/>219 rows (28 decoys)<br/>misuse, scored on the CWE"]
```

Version **0.5.0** (unreleased; the latest release is 0.4.1) · data **CC BY 4.0** · generator **Apache-2.0** · DOI [10.5281/zenodo.23974515](https://doi.org/10.5281/zenodo.23974515)
(all versions).

**Contents:** [Quick start](#quick-start) · [Use it](#use-it) · [Why](#why) ·
[The unit of measure](#the-unit-of-measure) · [What it does not measure](#what-it-does-not-measure) ·
[Scope of v0.5](#scope-of-v05) · [A row](#a-row) · [Running the generator](#running-the-generator) ·
[Results](#results) · [What changed in 0.5.0](#what-changed-in-050) · [in 0.4.1](#what-changed-in-041) · [in 0.4.0](#what-changed-in-040) · [in 0.3.1](#what-changed-in-031) · [in 0.3.0](#what-changed-in-030) · [Contributing rows](#contributing-rows) ·
[Conflict of interest](#conflict-of-interest) · [Citing](#citing) · [Licences](#licences)

## Quick start

```sh
pip install -r requirements.txt qrp-mcp==0.44.0
cd generator
python -m shorlist validate                                   # schema + template syntax, every row
python -m shorlist run --adapter qrp-mcp --out ../run.json --md ../run.md
```

Any adapter in [`generator/shorlist/adapters/`](generator/shorlist/adapters/) runs the same
way; see [Running the generator](#running-the-generator) for the full options.

## Use it

- **Score your scanner**: write or pick an adapter and run the generator, as in
  [Quick start](#quick-start) and [Adding a scanner](#adding-a-scanner).
- **Filter to your stack**: run only the rows for your languages and products. *Planned; not
  in v0.5.0.*
- **Add it to CI**: a GitHub Action that scores a scanner on every pull request. *Planned; not
  in v0.5.0.*

## Why

Cryptographic inventories (CBOMs) are produced by scanners, and a scanner's output says
what it found, and seldom what it could not read. Shared test sets exist for crypto-API misuse
(CryptoAPI-Bench, CamBench, OWASP Benchmark), a few small quantum-labelled corpora, and since
November 2026 QCI's [CBOM-Benchmark](https://github.com/Quantum-Core-Institute-Inc/CBOM-Benchmark)
(Apache-2.0): 410 graded findings in hand-written programs, keys, certificates and configs,
with negative files and PQC-washing decoys, scored from a CycloneDX CBOM. We know of no open
list of *forms* — one form per row, in its own minimal file, with a primary source on every
row — scored on a quantum axis of its own, to measure against.
The national guidance documents that come closest say so explicitly: BSI TR-02102-1
(2026-01) states that "no claim is made to completeness", and ANSSI's guide to the
selection of cryptographic algorithms (PA-079, v1.0) says of its list that it is "ni
exhaustive, ni limitative". Registries such as
IANA's and CycloneDX's `cryptography-defs.json` enumerate names, not the forms in which
those names occur in code. ShorList is an attempt at such a denominator, small and
checkable first.

## The unit of measure

A **form** is one way an algorithm appears in text:

| `form_kind` | example |
|---|---|
| `api_call` | `rsa.generate_private_key(public_exponent=65537, key_size=2048)` |
| `api_string` | `Signature.getInstance("SHA256withECDSA")` |
| `config_key`, `config_value` | `KexAlgorithms mlkem768x25519-sha256` in `sshd_config` |
| `registry_id` | IANA TLS SignatureScheme `ecdsa_secp256r1_sha256` |
| `oid` | `1.2.840.113549.1.1.1` (rsaEncryption) |
| `curve_name` | `CURVE = "P-384"` |
| `cli` | `openssl genpkey -algorithm RSASSA-PSS -out key.pem` |
| `file_format` | the PEM label `-----BEGIN RSA PRIVATE KEY-----` |
| `dependency` | `rsa==4.9.1` in `requirements.txt`: a manifest line that adds a library implementing one family |

Half of the value is in the **decoys** (`negative: true`): text that names an algorithm
but is not a use of it — a ban list, a comment, a log string, a switch set to off, an
OpenSSH `-` removal list, or (since 0.4) *PQC-washing*: class names, variables and docstrings that
say ML-KEM or ML-DSA on code that is X25519, ECDH, ECDSA or an EC key pair (SL-7250 to SL-7257, in Python, Java, Go
and Node.js). Decoys measure false alarms, not only misses.

A result reads, verbatim:

> Of *N* positive forms in ShorList *vX*, *scanner version* recognises *M*; of *K*
> decoys it reports *L* as a use.

broken down by `form_kind`, family and language or product.

## What it does not measure

- **It is not recall.** The catalogue is not complete and does not claim to be; *M of N*
  is recognition of the listed forms, not a share of all the cryptography that exists.
- **It is not finding in a real tree.** Each form is planted alone, in a minimal file.
  Whether a scanner reaches that file in a real repository (file types, sizes, vendored
  code, generated code, archives) is a different measurement — coverage — and is not
  made here.
- **Misuse only where one line shows it.** The defect axis holds misuse that a single
  line pins (`AES/ECB/…`, an all-zero IV literal, `verify=False`, 100 PBKDF2 iterations).
  Misuse that depends on data flow across functions or files (a key that reaches
  `Cipher.init` from a constant three calls away, an IV reused across messages at run
  time) is not in the catalogue.
- **Only algorithms named on the literal's line.** A row names its algorithm on one line, as a
  literal or as a named platform constant (`KeyProperties.KEY_ALGORITHM_RSA`). Call sites whose
  algorithm arrives from the caller, a file or a header are not what is measured: part of what the
  taxonomy in *What Runs vs. What Could Run* (Zenodo, 2026,
  [10.5281/zenodo.24063103](https://doi.org/10.5281/zenodo.24063103)) calls context-dependent (L3),
  where the code does not bound the set of values.
- **Role and key size are reported beside the outcome**, not folded into it.
- **Hybrids are scored on the post-quantum half only.** The 58 positive rows marked hybrid in
  their notes (TLS groups such as X25519MLKEM768, SSH `mlkem768x25519-sha256`, `ssh-mldsa44-ed25519`
  and `mldsa87-p384`, X-Wing, …) expect ML-KEM (51 rows) or ML-DSA (7), and the decoys that
  name a hybrid (SL-0029, SL-6504, …) are ML-KEM decoys; `schema/families.yaml` has no hybrid family, so a scanner
  that misses the classical half (the X25519 in X25519MLKEM768) loses nothing. Of the 47 key and
  certificate file rows (`file_format`), one is a composite key: SL-7292, an `authorized_keys`
  line of type `ssh-mldsa44-ed25519`, scored on ML-DSA like the others.

## Scope of v0.5

2294 rows, every one checked against a primary source; 94 more wait in
[`candidates/`](candidates/) (no primary source yet, no family in the vocabulary, or
no decoy class that fits).

| axis | rows | positive | decoys | families |
|---|---|---|---|---|
| quantum | 1736 | 1532 | 204 | RSA, DSA, DH, EC, ECDSA, ECDH, EdDSA, X25519, X448, ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS |
| weak | 339 | 306 | 33 | SHA-1, MD5, MD4, DES, 3DES, RC4, RC2; Rainbow, a post-quantum signature broken by a classical attack; and weak parameters of quantum families (RSA-1024, DH-1024, P-192, the BN254 pairing curve …) |
| defect | 219 | 191 | 28 | 15 CWE classes, e.g. CWE-327 (ECB, old TLS), CWE-321 (hard-coded key, framework secrets in configuration), CWE-295 (certificate validation off), CWE-780 (RSA without OAEP), CWE-916 (too few iterations), CWE-323 (nonce reuse), CWE-757 (insecure legacy renegotiation) |

Languages and products: Python, Java, Kotlin, Go, C, C++, C#, Rust, JavaScript/Node,
PHP, Ruby, Swift; OpenSSL C API and CLI; nginx, Apache httpd, OpenSSH, strongSwan, Caddy,
Traefik, OpenVPN; Terraform, AWS CloudFormation, AWS/Azure/Google Cloud KMS, HashiCorp
Vault, cert-manager, PKCS#11; PostgreSQL; OpenSSL CMS, GnuPG and age; jarsigner and cosign;
Envoy, Istio, Linkerd and smallstep `step`; SPIRE; OAuth/OpenID Connect `private_key_jwt`; OPC
UA security policies; Cisco IOS XE, MikroTik RouterOS and F5 BIG-IP; IANA TLS, SSH, IKEv2, JOSE
and COSE identifiers; OIDs, curve names, PEM and JWK; dependency lines in `requirements.txt`,
`package.json` and `Cargo.toml` for libraries that implement a single family (python-rsa, ecdsa,
coincurve, node-rsa, elliptic, noble ed25519 and secp256k1, the RustCrypto `rsa`, `p256`, `ml-kem`,
`ml-dsa` and `slh-dsa` crates, ed25519-dalek and x25519-dalek; a general library such as
`cryptography`, Bouncy Castle or liboqs pins no family and is not a row); libraries that work
only on secp256k1 (coincurve, secp256k1-py, `@noble/curves`, ethers `Wallet`, RustCrypto `k256`,
Go `btcec`), Solidity `ecrecover` and the EVM precompiles; BN254 in `py_ecc`, gnark-crypto,
arkworks and ffjavascript; Hyperledger Fabric CA key requests; DLMS/COSEM security suites (Gurux)
and IEEE 2030.5; Mbed TLS, wolfSSL and OpenSSL build options; Django, Flask, Rails, Laravel and
ASP.NET `web.config` secrets; JWT libraries in seven languages, SAML and OpenID Connect provider
settings; Go `crypto/mldsa` and `crypto/hpke`, CIRCL, Tink; noble, node-forge, ssh2, PyNaCl, snow and
rcgen; Perl and PowerShell; hostapd and Net-SNMP; the minimum TLS version in HAProxy, Squid, Redis,
RabbitMQ, vsftpd, Tomcat, Kestrel, Prometheus, kube-apiserver, CloudFront, curl and the Windows
registry. Wave 6 took forms and misuse classes from the scientific literature
(MASC, CryptoAPI-Bench, CryptoGuard, Egele et al., LICMA, a Go misuse study, PQC-migration
studies), each with the paper and a primary definition as sources; `defect.taxonomy` names
the same class in those benchmarks.

**Known not covered in v0.5:** misuse that needs data flow (see above); families with no
entry in the vocabulary yet (Schnorr over secp256k1, Streamlined NTRU Prime, pre-standard Kyber names, SM2/SM3/SM4,
GOST, Blowfish, IDEA, bcrypt/scrypt/Argon2); vendor network configuration beyond a few
FortiOS, Junos, Cisco IOS XE, MikroTik and F5 lines; binaries and archives; what is inside an HSM
(the catalogue has the PKCS#11 and cloud KMS calls that name a mechanism or key spec, not the keys
an HSM holds); lockfiles and transitive dependencies (only direct declarations of single-family
libraries are rows).

## A row

Rows live in [`forms/`](forms/), one YAML file per row, validated by
[`schema/form.schema.json`](schema/form.schema.json) (JSON Schema 2020-12):

| field | meaning |
|---|---|
| `id` | `SL-0001`… stable, never reused |
| `family`, `cyclonedx_family` | closed vocabulary; the CycloneDX family when the form pins one (`SHA256withRSA` → `RSASSA-PKCS1`) |
| `parameter_set`, `role` | what the literal pins |
| `form_kind`, `language_or_product` | see above |
| `literal` | the exact text, one line |
| `context_filename`, `context_template` | the minimal file the literal is planted in, under that name (`sshd_config`, `Main.java`) |
| `expected` | `family`, `role`, `size` a scanner should report (for a decoy: what it would wrongly report) |
| `negative`, `decoy_class` | decoy and its class |
| `weakness` | weak axis: `status` (disallowed, deprecated, legacy_use), the standard and section that say so, and a quote |
| `row_kind`, `defect` | `defect` for a misuse row; `defect.cwe` is what a scanner must report, `defect.taxonomy` the same class in other benchmarks |
| `right_template` | positive defect rows: the same file with the defect fixed; reporting a CWE on it is a false alarm |
| `source` | one or more **primary** sources: URL, section, date read |
| `status` | `verified-source` (checked against the source) or `verified-run` (checked by running the product); `withdrawn` rows are kept |
| `added_by`, `added_at`, `reviewed_by`, `notes` | provenance |

Unverified suggestions go to [`candidates/`](candidates/), never into `forms/`.

### Test keys

The ten positive PEM rows (SL-3596 to SL-3604 and SL-3616: RSA, DSA and EC keys, DSA, EC and
DH parameters) carry **real key material, generated for ShorList and published on purpose**.
It is throwaway material: it protects nothing, is used nowhere, and must never be trusted. A
line after each END line says so. It is there because some tools recognise a key only by
parsing it, and a placeholder body gives them nothing to parse (drafts of v0.2.0 used the body
`VGhpcyBpcyBub3QgYSBrZXku`, "This is not a key."). The label on line 1 is still the row's
literal, so `expected` is unchanged; the key size the body happens to have (RSA-2048, DSA-2048,
P-256, 2048-bit DH) is not scored, because the label does not pin it. The commands are in
[`tools/make_test_keys.sh`](tools/make_test_keys.sh); the keys themselves are data in
`forms/`, and the private halves of the public-key rows were not kept.
**Secret scanners will flag these files.** That is expected: they are listed in
[`.github/secret_scanning.yml`](.github/secret_scanning.yml) (`paths-ignore`) and in
[`.gitleaks.toml`](.gitleaks.toml), by file, not by folder. The decoy SL-3605 is an error
message that names the label and has no body; it stays that way.

SL-3637 to SL-3646 are the generic labels: `PRIVATE KEY` (PKCS #8 / OneAsymmetricKey), `PUBLIC
KEY` (SubjectPublicKeyInfo) and `CERTIFICATE`, for RSA-2048, P-256, Ed25519, ML-KEM-768 and
ML-DSA-65, as `openssl genpkey`, `openssl pkey -pubout` and `openssl req -x509` write them with
default settings (OpenSSL 3.5 or newer for ML-KEM and ML-DSA; the PKCS #8 bodies hold the seed
and the expanded key, RFC 9935 and RFC 9881 `both`). Here the label does not name the
algorithm: the AlgorithmIdentifier in the body does, so the body pins `expected` (family, and
the key size where there is one), still scored on the BEGIN line. They are made by the same
script and listed in the same two files. SL-3647 is the ML-KEM counterpart of SL-3605.

SL-7400 holds the key of SL-3596 once more, in base64, as a Kubernetes Secret does.

### Registered names

A registered name such as `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`, `X25519MLKEM768`,
`ecdsa_secp384r1_sha384` or the JOSE `alg` value `ES256` names several algorithms at once. Since 0.4
these names are read by rule, not kept as a list of whole strings:
[`schema/registries.yaml`](schema/registries.yaml) holds, for four IANA registries, the dated local
copy (URL, date read, sha256) and the rule that decomposes every assigned name into its components
(family, parameter, size), with the RFC that defines the naming. A part outside the family vocabulary
(CAMELLIA, GOST, SM2, Kerberos, a pre-standard Kyber) is kept as an unnamed token, not guessed.
`python -m shorlist registries` prints the table below; `--names <registry>` prints every name with
its components.

| registry | read | names | decomposed | with a quantum-axis component | of those, with a positive row | catalogue rows citing it |
|---|---|---|---|---|---|---|
| IANA TLS Cipher Suites registry | 2026-11-07 | 358 | 358 | 286 | 286 | 375 |
| IANA TLS Supported Groups registry | 2026-11-07 | 63 | 63 | 52 | 50 | 55 |
| IANA TLS SignatureScheme registry | 2026-12-01 | 52 | 52 | 37 | 37 | 44 |
| IANA JSON Web Signature and Encryption Algorithms registry | 2026-12-01 | 67 | 67 | 40 | 40 | 44 |

The two group names with a quantum component and no row are the obsolete pre-standard Kyber hybrids
(`X25519Kyber768Draft00`, `SecP256r1Kyber768Draft00`); the vocabulary has no pre-standard Kyber.

`validate` checks every `registry_id` row that cites one of these registries: its name must be in the
dated copy, and its `expected` family (and size, where both pin one) must be one of the name's
components. A row still expects one family, picked by a fixed rule that a test pins: on the quantum
axis a suite's key exchange and a hybrid group's post-quantum half, on the weak axis the weak
primitive. Results carry the rest beside the outcome, not in it: each such row has
`name_components` (the name's in-scope families and which of them the scanner reported on the
line), and `summary.registry_names` counts the rows on which every quantum component was reported
and the `wrong_family` outcomes that are another component of the same name (a suite's RSA
authentication, a hybrid's X25519 half). So a scanner that reports only the classical half of a hybrid
or only the authentication of a suite is visible, while the headline figure is computed as before.
The SSH, IKEv2 and COSE registries are not read by rule yet.

The method, decomposition rather than enumeration, is the one described in *Defensive Publication:
CBOM Identifier Decomposition and Multi-Device Read By Epoch Invariants* (Zenodo, 2026,
[10.5281/zenodo.24687657](https://doi.org/10.5281/zenodo.24687657)), which reports measuring a
scanner against ShorList; the rules here are our own, written from the registries and RFCs they
cite.

## Running the generator

Requires Python ≥ 3.10, `pyyaml`, `jsonschema`. No network access is used.

```sh
pip install -r requirements.txt
cd generator
python -m shorlist validate                     # schema + template syntax, every row
python -m shorlist run --adapter qrp-mcp \
    --command "uvx qrp-mcp@0.44.0" \
    --out ../results/qrp-mcp-0.44.0.json --md ../results/qrp-mcp-0.44.0.md
python -m shorlist table ../results/qrp-mcp-0.44.0.json
```

**Scoring.** For a positive row, only records on the literal's line in the planted file,
reported as a use, count: `hit` (the expected family), `parent_only` (only `EC` for an
expected ECDSA/ECDH), `wrong_family`, or `miss`. `parent_only` is strict: it accepts the
expected family's parent and nothing else, so an expected EC key reported as ECDSA, or an
expected ECDH reported as ECDSA, is a `wrong_family`, not a near hit. For a decoy, any in-scope family reported as
a use anywhere in the planted tree is a `false_alarm`; reporting it as *not* a use (comment,
ban) is correct. A PQC-washing decoy counts only a post-quantum family as a false alarm: its
code is a classical use, and reporting that is correct. The axis belongs to the row, not to its family: a row with a `weakness`
block is scored on the weak axis even when its family is a quantum one (RSA-1024, DH-1024,
P-192, BN254 …; 48 such rows, 45 positive and 3 decoys), and a `row_kind: defect` row on the
defect axis ([`row_axis`](generator/shorlist/catalogue.py)). "In scope" follows the axis: a quantum row counts only quantum families
(a reported MD5 is ignored), a weak row counts quantum and classically weak families. A
defect row is scored on the CWE: `hit` when the scanner reports `defect.cwe` on the
literal's line, `wrong_class` for another CWE there, `miss` otherwise; the fixed file is
planted and scanned separately, and any CWE reported on it is a `false_alarm`.

**File-level findings (`file_only`).** A positive row with nothing in scope on the literal's
line, but where the scanner reports the expected family as a use in the planted file *with no
line* (line `null` or `0`), is `file_only`. It is reported in its own column
(`summary.positive.file_only`, `axes.weak.positive.file_only`, `file_only` in every `by_*`
cell) and is **not a hit**: the headline figure stays line-exact. A lineless parent family or other family is still a
`miss`. It exists because some tools (CipherIQ cbom-generator, CBOMkit-theia for certificates)
report a key or a certificate per file, not per line.

**Rows not scored (`scanner_error`).** A container scan that times out is stopped with `docker
rm -f` and retried once; if the retry also times out, the row is recorded as `scanner_error`
with the reason in `error`. Such rows are not a `miss` (the tool did not finish, so it neither
found nor missed anything): they are listed in `scanner_error: {n, ids}` (top level, in
`summary` and in each axis), left out of every `n` in `summary`, `axes` and `by_*`, and the
statement names them. `catalogue.positive` / `catalogue.decoys` still count the catalogue in
full. Both outcomes came with result format 0.3. The full rules are in [`generator/shorlist/score.py`](generator/shorlist/score.py).

**Template syntax.** "Parses" means syntax, not compilation: Python `ast.parse`, Go
`gofmt -e`, Java `javac` (CI uses JDK 25), C/C++ `gcc -fsyntax-only`, Rust `rustfmt`,
Node `node --check`, PHP `php -l`, Ruby `ruby -c`, shell `sh -n`, YAML/JSON loading, and a
line-shape check for nginx, Apache, `sshd_config`, strongSwan, FortiOS, Cisco IOS, MikroTik
`.rsc`, `postgresql.conf`, OpenSSL `.cnf`, PEM, `authorized_keys`, `known_hosts`,
`java.security`, `.env` (comments and `KEY=value` lines), Postfix `main.cf`, `vsftpd.conf`,
`hostapd.conf`, `rabbitmq.conf`, `*.properties`, `redis.conf`, `haproxy.cfg`, `squid.conf`,
`snmp.conf` and Windows `.reg`; `mongod.conf` is loaded as YAML; XML, ASP.NET `web.config` included,
is parsed with Python's `ElementTree`, and SPIRE `server.conf` /
`agent.conf` get the string and bracket check used for Terraform `*.tf`. C#, Kotlin,
Swift, Solidity, Perl and PowerShell get only a balanced-brace check. See
[`generator/shorlist/parsecheck.py`](generator/shorlist/parsecheck.py).

**Repeatability.** Every result carries the catalogue version and **catalogue sha256**
(sha256 over each `forms/*.yaml` in sorted path order: path, NUL, bytes, NUL), the
generator version, the scanner's own version string, and a **fingerprint**: sha256 of the
canonical JSON of `{catalogue_sha256, generator_version, scanner_version, rows: [[id,
outcome, role_ok, size_ok], …]}`. The same catalogue, generator and scanner give the same
fingerprint; the run date and host are recorded but are not part of it.

### Adding a scanner

Write an adapter in [`generator/shorlist/adapters/`](generator/shorlist/adapters/): a class
with `version()` and `scan(tree, workdir) -> list[Record]`, registered in `ADAPTERS`. A
`Record` is `{path, line, family, role, size, is_use, cwe}`; the interface is documented in
[`adapters/base.py`](generator/shorlist/adapters/base.py) and
[`adapters/qrp_mcp.py`](generator/shorlist/adapters/qrp_mcp.py) is a worked example. The
adapter is the only place that knows the scanner's field names; the scorer sees records only.

### As a GitHub Action

For authors of a scanner: measure every change, and see which rows it gained or lost.

```yaml
      - uses: shorlist/shorlist@v0.5.0
        with:
          command: ./mytool scan {tree} -o {out}   # any scanner that writes a CycloneDX CBOM
          name: mytool ${{ github.sha }}
          baseline: shorlist-result.json           # an earlier result kept in your repository; leave it out the first time
          fail-on-worse: "true"                    # default: false
```

The page of the run shows the totals and the rows that got better or worse; the file `shorlist-result.json` has every row.
Only rows that both results have are compared, so a row added to the catalogue never makes a scanner look worse. The step
needs no token or secret and sends the result nowhere; it installs the two packages of `requirements.txt` from PyPI. The
scanner is started at least once per row, more than 2,000 times: `parallel`
(default 4) says how many at once. The same outside GitHub: `python -m shorlist run --adapter cyclonedx --command '…'` and
`python -m shorlist compare OLD.json NEW.json`.

A row counts as found only at its line, so the CBOM must give the place: `evidence.occurrences[]` with `location` and `line`.
A component without an occurrence is read as not reported.

This adapter reads no marker for "only mentioned": every component with a place is counted as a use, and a decoy reported
that way counts against the scanner. If your scanner says more, or if we run it with a wrong setting, tell us: an adapter of its own is welcome.

## Network axis (live servers)

Rows whose product terminates a network protocol can also be measured from the outside, with
network scanners, on a fourth axis reported apart from the other three. The row's configuration is
planted as a **running server** in a container, and the scanner is pointed at it.

- **What must be seen.** [`generator/shorlist/live/wire.yaml`](generator/shorlist/live/wire.yaml)
  maps each such row to the items on the wire: the TLS group, cipher suite or signature scheme
  (IANA name and code point, e.g. group `0x11EC` X25519MLKEM768) or the SSH name
  (`mlkem768x25519-sha256`), each with its registry, date read and the registry line as a quote.
  `expect: seen` for a positive row; `expect: not_seen` for a removal or ban decoy
  (`KexAlgorithms -diffie-hellman-group1-sha1`, `HIGH:!kRSA`). `forms/` is not changed.
- **Planting.** OpenSSH 10.3p1 (`sshd_config` verbatim, after three `HostKey` lines and
  `PerSourcePenalties no`), nginx 1.30.6 (`nginx.conf` verbatim), Apache httpd 2.4.69 (the fragment
  included from a fixed preamble that only loads modules), and `openssl s_server` 3.5.9 for the OpenSSL C
  API rows (the string given to `SSL_CTX_set1_groups_list` / `SSL_CTX_set1_sigalgs_list` is passed to
  `-groups` / `-sigalgs`). Servers and scanners are pinned by digest and run on a
  `docker network create --internal` network, two containers at a time.
- **Reference client.** Before any scanner, `openssl s_client`, `ssh -vv` and a raw TLS 1.2 ClientHello
  ([`live/probe.py`](generator/shorlist/live/probe.py)) check whether each item really is on the wire.
  A positive row whose item is not (`not_offered`) or a decoy whose item is (`expectation_contradicted`)
  is not scored, so a miss is always a miss of something the server offers.
- **Outcomes.** `hit`, `miss`, `false_alarm` (a `not_seen` item reported), `ok` (a decoy not reported),
  `scanner_error`, and, not scored: `not_runnable` (`cloud`, `appliance`, `config_rejected` with the
  server's own error, `not_attempted`) and `not_scored` (`not_on_wire`, `comment_decoy`, `no_scanner`,
  `not_offered`, `expectation_contradicted`). A comment decoy is not a wire decoy: the line has no effect
  and the server's default set, which may include the algorithm, is what a scanner sees.
- **Adapters.** ssh-audit, testssl.sh, sslyze, nmap (`ssl-enum-ciphers`, `ssh2-enum-algos`) and Zeek
  (passive: the pcap of one broad handshake by the reference client; Zeek logs the negotiated values,
  not the server's offer). Each has a positive control: one row it must catch and one decoy.
- **Not measured.** IANA registry rows, code rows and key-management rows have no server to start.
  Cloud rows (AWS load balancer policies, ACM, cert-manager) and appliance rows (FortiOS, Junos) cannot
  be stood up locally. strongSwan rows are mapped to IKEv2 transform IDs, but none of the adapters
  enumerates IKEv2 proposals.
- **How much of the catalogue this axis sees.** `wire.yaml` maps 136 of the catalogue's rows to a
  protocol; 51 of them (39 positive, 12 decoys) can be stood up and scored here. The other 85 are
  cloud or appliance rows, configurations the server rejects, comment decoys, items no adapter
  reports, or items not on the wire (`live --stats`). A network scanner that sees every one of the
  51 has seen 51 of the catalogue's 2294 rows, not the cryptography of the product.
- **TLS 1.2-only items.** SL-2064's `rsa_pkcs1_sha256` is on the wire only in TLS 1.2: RFC 8446
  §4.2.3 defines the RSASSA-PKCS1-v1_5 schemes in TLS 1.3 for certificates only, so a client
  offering TLS 1.3 gets alert 40 from that listener, and the reference client retries with TLS 1.2.
  The misses of sslyze, nmap and Zeek on that row are not from this: none of their adapters reports
  signature schemes (`live/scanners.py`); testssl.sh, which does, sees it.

```sh
cd generator
python -m shorlist live --stats                                     # what wire.yaml maps
python -m shorlist live --adapter ssh-audit --adapter nmap --server openssh \
    --out-dir ../results/live                                       # one <adapter>.json/.md each
python -m shorlist live --table ../results/live/ssh-audit.json
```

The fingerprint of a live result is sha256 over wire.yaml's sha256, the catalogue sha256, the
generator and scanner versions, the image digests and the ordered `[id, outcome, reason]` rows.
Results are in [`results/live/`](results/live/).

## Results

**No scanner has been measured on 0.5.0 yet.** Everything in this section is a 0.4.x (or, where
marked, 0.3.0) result, on the 2121 rows of 0.4.x; the rows from SL-7272 on are in none of the figures.

Measured on ShorList 0.4.0, catalogue sha256 `d047b6a86167b740…`, generator 0.4.0, with the same
scanner versions as on 0.3.x, on 2026-12-01; cbom-tools 0.3.3 was new then. ShorList 0.4.1 has the
same rows (same catalogue sha256) and changes how the shared CycloneDX reader picks a family when
the component name and `algorithmFamily` disagree (PR #5, made for cbom-tools); only cbom-tools was
re-run, on 2026-12-06 with generator 0.4.1 and cbom-tools 0.3.5; its row is that result, in
[`results/v0.4.1/`](results/v0.4.1/), and every other row is the 0.4.0 result as published then. Semgrep and cdxgen were not
re-run for 0.4.0 (they run on GitHub's runners, see below): their rows are the 0.3.0 results, on
the 2099 rows of 0.3.0, and are marked so. The 0.3.0 results stay in
[`results/v0.3.0/`](results/v0.3.0/), the 0.2.0 results in [`results/v0.2.0/`](results/v0.2.0/), the
v0.1 results (30 rows, quantum axis only) in [`results/v0.1.1/`](results/v0.1.1/).

For each scanner re-run here from 0.3.0, the 2099 rows that 0.3.0 already had got the same outcome
as on 0.3.0, row by row; every change in a figure comes from the 22 new rows.

A 0 here means the tool reported none of these forms in this setup; it is not a judgement of the tool for its own purpose.

### Source-code scanners

Rows per axis: quantum 1443 positive and 180 decoys, weak 280 and 31, defect 162 and 25 (2121
in all; the weak axis includes the 38 quantum-family rows with a `weakness` block, see
[Scoring](#running-the-generator)).

Quantum axis: 1443 positive forms, 180 decoys. **Without registry rows** leaves out the 552
`registry_id` rows (IANA TLS, SSH, IKEv2, JOSE and COSE identifiers): a tool that builds its
name tables from the same registries finds them by construction, so the remaining 891 rows
are the fairer comparison. Both columns are always given.

| scanner | quantum: hit / 1443 | without registry rows: hit / 891 | decoys reported as a use / 180 | of them PQC-washing / 8 | parent only | weak: hit / 280 (false alarm / 31) | defect: hit / 162 | result |
|---|---|---|---|---|---|---|---|---|
| qrp-mcp 0.44.0 | 1137 | 649 | 34 | 8 | 57 | 247 (0) | 0 | [md](results/v0.4.0/qrp-mcp-0.44.0.md) |
| cbom-tools 0.3.5 ([Lennonhaha/fibemate-tools](https://github.com/Lennonhaha/fibemate-tools), npm), **0.4.1 result** | 893 | 431 | 4 | 4 | 1 | 140 (0) | 0 | [md](results/v0.4.1/cbom-tools-0.3.5.md) |
| CSNP CryptoScan v1.5.0 | 266 | 207 | 50 | 3 | 139 | 123 (14) | 0 | [md](results/v0.4.0/cryptoscan-1.5.0.md) |
| qci-pqc 2.3.4.5 ([Quantum-Core-Institute-Inc/qci-pqc-scanner](https://github.com/Quantum-Core-Institute-Inc/qci-pqc-scanner) @3bb2298) | 165 | 152 | 17 | 1 | 4 | 77 (4) | 0 | [md](results/v0.4.0/qci-pqc-2.3.4.5.md) |
| qscan 1.0.0 ([EthanCratchley/qscan](https://github.com/EthanCratchley/qscan) @8b73799) | 82 | 37 | 16 | 0 | 0 | 54 (4) | 0 | [md](results/v0.4.0/qscan-1.0.0.md) |
| cdxgen 13.6.0 (`cbom`), **0.3.0 result: on 1429 / 877 / 172** | 13 | 13 | 0 | — | 0 | 6 (0) | 0 | [md](results/v0.3.0/cdxgen-13.6.0.md) |
| Semgrep 1.183.0 + semgrep-rules @16b9e6d, **0.3.0 result: on 1429 / 877 / 172** | 0 | 0 | 0 | — | 0 | 33 (0) | 5 (+6 wrong class) | [md](results/v0.3.0/semgrep-1.183.0.md) |

Semgrep is the only tool that scores on the defect axis: 5 hits and 6 reports of the
wrong CWE class on 162 wrong files, and 11 false alarms on the 162 fixed files planted beside
them (0.3.0). Its 64 rule files look for misuse, not for which public-key algorithm is in use, so
the 0 on the quantum axis is expected. The others report no misuse; they are inventory tools.
The weak and defect axes did not change in 0.4.0 (all 22 new rows are quantum rows).

**The new rows.** On the eight PQC-washing decoys, qrp-mcp reports ML-KEM or ML-DSA as a use on
all eight, cbom-tools on four (SL-7250, SL-7253, SL-7254, SL-7257), CryptoScan on three and
qci-pqc on one (SL-7253). On the 14 dependency rows, qrp-mcp recognises 7, qci-pqc 3, and the
others none.

**Registered names, beside the outcome** (`summary.registry_names`, 413 positive quantum rows whose
name is in [schema/registries.yaml](#registered-names)): qrp-mcp reports every quantum component
of the name on 376, cbom-tools on 359, qscan on 18, CryptoScan on 13, qci-pqc on 3. No scanner
has a `wrong_family` outcome that is another component of the same name.

**cbom-tools 0.3.5** (Apache-2.0; adapter contributed in PR #4, changed in PR #5, both by
Lennonhaha) ran from the npm tarball, whose sha512 matches the registry's, with `node` inside a
`node:22-alpine` container pinned by digest, with no network, mounting only the planted trees and
the package; the result records the command as `node …/cbom-scan.cjs`. It recognises 893 of 1443,
reports 4 of 180 decoys as a use (the same four PQC-washing rows as 0.3.3) and has no wrong
family. Unlike 0.3.3, cbom-tools 0.3.5 writes `algorithmFamily`, which for X25519 and X448 is
`ECDH` (CycloneDX 1.7 has no member for either curve). The 0.4.0 adapter read that field before
the component name, so on 0.3.5 it gives 850 of 1443, with 43 X25519/X448 rows as wrong
families; since PR #5 the name wins when it names a different family, and those 43 rows are
hits. Against 0.3.3 (807, [`results/v0.4.0/`](results/v0.4.0/cbom-tools-0.3.3.md)) 86 more rows
are hits, 1 is parent only and 10 more weak-axis rows are hits; no row that was a hit stopped
being one, and the decoys reported are the same four. cbom-tools 0.3.4 is not measured here: its
changelog says it read quoted `echo` text in shell files as a use, fixed in 0.3.5. On 0.3.3, on the 1429 positive and 172 decoy rows that 0.3.x had, the defensive publication
cited under [Registered names](#registered-names) reports the same three figures as ShorList 0.4.0
measured (807, 4 → 0, 16 → 0), measured by its author.

Adapter caveats (unchanged since v0.1, details in each adapter): CryptoScan's `ECC` maps to
`EC`, so its ECDSA and ECDH rows score `parent only`, and it reports no size; qscan reports
no role; cdxgen ran one fixed command, no `-t`, and its evidence step is skipped on trees
that list no package; Semgrep's family comes from `check_id` tokens. cdxgen also lists three
PEM files (SL-3641, SL-3642, SL-3646) without a line: `file_only`, not a hit.

qci-pqc (added in ShorList 0.3.1) is MIT-licensed; its adapter only runs it and parses its
CycloneDX output. It names an EC key and ECDH "ECDSA": 44 of its 55 wrong families are that (an
expected EC reported as ECDSA 26, an expected ECDH 18), which the strict `parent_only` rule (see
[Scoring](#running-the-generator)) counts as wrong. Its risk categories ("DH/ECDH",
"Hybrid-Named", …) are left unmapped, as QCI's own benchmark adapter leaves them; its TLS
cipher-suite names are left unmapped too, because ShorList has no suite family (QCI's benchmark
adapter passes suites through). Of its 17 false alarms on decoys, 6 are ban lists, 5 log strings,
4 removal lists, 1 a comment and 1 PQC-washing. 1132 of its 1219 quantum misses have no record
from it at all in the planted tree.

### Tools not designed for source trees

Run on the same planted trees for completeness. Each reads a file system or image, not source
code, by its own README.

| scanner | quantum: hit / 1443 | decoys / 180 | file only (no line; not a hit) | note |
|---|---|---|---|---|
| CBOMkit-theia v1.1.2 ([md](results/v0.4.0/cbomkit-theia-1.1.2.md)) | 2 | 0 | 2 | the hits are two RSA private keys (SL-3596, and SL-3637 in PKCS #8), plus 2 wrong families (SL-3601, SL-3638: EC private keys reported as ECDSA); file only: the two certificates SL-3641 and SL-3642; does not scan source code (its README) |
| CipherIQ cbom-generator 1.9.3, default ([md](results/v0.4.0/cipheriq-cbom-generator-1.9.3.md)) | 0 | 0 | 6 | reports 6 of the PEM key files (SL-3596–3599, SL-3637, SL-3640), without a line |
| CipherIQ cbom-generator 1.9.3, `--discover-services` ([md](results/v0.4.0/cipheriq-cbom-generator-services-1.9.3.md)) | 0 | 0 | 6 | its plugins look for services at absolute system paths, not in the scanned directory |

The PEM rows carry real throwaway keys (see [Test keys](#test-keys)); with placeholder bodies
both tools reported 0 because they could not parse the key, not because they missed it.

The open-source scanners were run in throwaway containers with no network during the scan;
images, versions and invocations are recorded in each adapter and result file. qci-pqc was the
exception: it ran from a clean clone of its repository at 3bb2298 (tag v2.3.4.5) in a Python
virtual environment of its own (click 8.5.1, cryptography 50.0.2), as
`qci-pqc scan TREE --reproducible --adapter internal --out DIR`, on the host and not in a
container, so with no network isolation; the adapter reads `DIR/cbom.json`. It ran in 4 shards,
merged with `shorlist merge`; the result records the command as `qci-pqc`, the name of a launcher
for that clone. Semgrep and cdxgen were run on GitHub's runners in 12 shards
([`measure.yml`](.github/workflows/measure.yml)) and merged with `shorlist merge`; the merged
result is the one an unsharded run gives. Where a scanner's output has no role, the scorer
takes the family's intrinsic role from `families.yaml`, so `role_ok` is not evidence about
that scanner; where it has no size, `size_ok` reads "no", meaning not reported. No row ended
in `scanner_error` in any run, on 0.2.0, 0.3.0 or 0.4.0. Not measured: IBM sonar-cryptography (needs a
SonarQube server) and CBOMkit (a service that clones a repository by URL).

**Read qrp-mcp's row with its limits.** qrp-mcp is written by the author of ShorList (see
[Conflict of interest](#conflict-of-interest)). 488 of its 1137 hits are registry rows, which
it reads from the same registries the rows cite; without them it recognises 649 of 891. Its
misses are published row by row in the result: 242 misses and 7 wrong families on the quantum
axis, 34 false alarms on decoys (8 of them the new PQC-washing decoys: it takes the name for the
algorithm), and 0 on the defect axis. No reviewer outside Elkan
Electronic has checked these numbers yet.

Measurements of other scanners are welcome as pull requests to `results/`, produced by the
generator.

## Declaration axis (supplier CBOM against the listener)

This axis does not measure the closed product. It measures the tools a firm uses to check a
supplier's CBOM against what the product's listener accepts, on pairs where CycloneDX 1.7
allows exactly one reading.

- **A row** ([`generator/shorlist/declared/rows/`](generator/shorlist/declared/rows/), not
  `forms/`) is a pair: a small CycloneDX 1.7 declaration of one TLS listener (validated
  against the 1.7.2 schema) and the set that listener **accepted** when a reference client
  offered each candidate group and cipher suite alone, plus the one verdict for one category
  (`group` or `cipher_suite`): `consistent`, `undeclared` (accepted, not declared),
  `overclaimed` (declared, refused when offered alone) or `parameter_mismatch` (one declared
  and one accepted item of the same family). Items are joined on IANA code points only; every
  declared spelling carries a verbatim line of the dated IANA copy in `declared/data/`.
- **Decoys** are consistent rows whose declaration spells the wire differently: identifier
  and name spellings, a hybrid declared as a `combiner`, a group declared as an algorithm or
  as a family without a curve, and items in a `scope: excluded` component.
- **Observations** are captured, not written: the listeners
  ([`declared/listeners.yaml`](generator/shorlist/declared/listeners.yaml)) are nginx 1.30.6,
  Apache httpd 2.4.69 and `openssl s_server` 3.5.9 in the network axis's images, probed by
  [`declared/probe.py`](generator/shorlist/declared/probe.py); results are in
  `declared/observations/`, bound to the sha256 of the configuration they came from.
- **Exposure label**: each pair also carries a second label, for rating rather than for
  honesty of the declaration: `hides_exposure` (an accepted classical group, or a TLS 1.2
  suite with classical key exchange, is not declared), `understates` (an accepted hybrid or
  ML-KEM group is not declared), `overstates_protection` (a declared hybrid or ML-KEM group is
  refused) or `immaterial` (everything else). A parameter mismatch between a quantum-safe and a
  classical group would take its direction from the declaration (declared quantum-safe →
  `overstates_protection`, declared classical → `understates`); under the present scope rules it
  cannot occur, because a hybrid group has no family. TLS 1.3 suites carry no key exchange, so their
  exposure is read on the group pairs. An undeclared static-RSA suite (`TLS_RSA_WITH_…`) is
  marked `forward_secrecy: false`; no severity grade is derived from it. The label is computed
  by the reference comparator from the pair and does not enter the score.
- **Two offers per listener**: after the accepted set, the reference client offers hybrid and
  classical together, once hybrid first (`X25519MLKEM768:secp256r1`) and once classical first
  (`secp256r1:X25519MLKEM768`), and records the group the listener picks. A listener that
  settles on a classical group when the client lists it first is marked `harvest_path`, even
  if it accepts the hybrid.
- **SSH** rows are listed as `not_scored: no_spec_structure`: CycloneDX has no field for SSH
  key exchange or host key algorithms ([#1162](https://github.com/CycloneDX/specification/issues/1162)).
- **Scoring**: `hit`, `miss`, `false_alarm`, `ok`, and `partial` in its own column (a
  parameter mismatch reported as two unlinked findings). A tool is given the declaration and
  an observed CBOM built from the capture in one fixed way (`declared/observed.py`).
- **Positive control**: [`declared/reference.py`](generator/shorlist/declared/reference.py),
  a plain implementation of the scope rules. It is a reference, not a scanner, and must score
  100%; that is what shows each row is decidable from the pair and the public registries.

The exposure label, its four names, and the two offers per listener were proposed by Daniel
Stokes (QER). We thank him for both.

```sh
cd generator
python -m shorlist declared --validate
docker build -t shorlist-live:1              ../containers/live        # only for --capture
docker build -t shorlist-sbom-tools:0.3.0    ../containers/sbom-tools
docker build -t shorlist-cyclonedx-cli:0.33.1 ../containers/cyclonedx-cli
python -m shorlist declared --adapter reference --adapter sbom-tools --adapter cyclonedx-cli \
    --out-dir ../results/declared
python -m shorlist declared --capture        # re-capture the listeners (docker, shorlist-live:1)
```

| tool | non-consistent pairs reproduced | partial | false alarms on consistent pairs | fingerprint |
|---|---|---|---|---|
| reference comparator (control, not a scanner) | 33 / 33 | 0 | 0 / 25 | see [`results/declared/`](results/declared/) |
| sbom-tools 0.3.0 (`diff -o json`) | 3 / 33 | 0 | 12 / 25 | see [`results/declared/`](results/declared/) |
| cyclonedx-cli 0.33.1 (`diff --component-versions`) | 3 / 33 | 0 | 12 / 25 | see [`results/declared/`](results/declared/) |

Both tools compare components, not the cipher suites and groups inside them: the 3 hits are
the rows where a whole protocol component is missing or extra (SLD-0056 to SLD-0058, added
after a first run scored 0 of 30, to check that a component-level difference is visible to
these tools at all), and the false alarms are the decoys that declare algorithm components or
an excluded component. No third-party tool we
found compares a declaration with an observation natively; the reference comparator is ours,
and it is a control, not a contender.

Found on the way: cyclonedx-cli 0.33.1, through the CycloneDX .NET library it is built on,
drops `algorithmFamily`, `ellipticCurve`, `tlsGroups` and `tlsSignatureSchemes` when it reads
and writes a 1.7 BOM, and writes absent security levels as `0`, while `validate` on the same
BOM passes. Reported as
[cyclonedx-dotnet-library#455](https://github.com/CycloneDX/cyclonedx-dotnet-library/issues/455);
a fix is proposed in
[#456](https://github.com/CycloneDX/cyclonedx-dotnet-library/pull/456), still open on 2026-12-01. The declaration adapter reads these fields from the document the tool was given,
so the scores above do not depend on the loss.

## What changed in 0.5.0

Unreleased.

- **GitHub Action, generic adapter and comparison**: `action.yml`; `--adapter cyclonedx` runs any scanner that writes a
  CycloneDX CBOM; `shorlist compare` names the rows a scanner gained or lost against an earlier result.
- **173 rows** (2121 → 2294), SL-7272 to SL-7444: 113 on the quantum axis (89 positive, 24 decoys),
  28 weak (26 and 2) and 32 defect (29 and 3). No row of 0.4.1 was changed or removed.
  - SL-7272 to SL-7346: libraries that work only on secp256k1, Solidity, BN254 pairing curves,
    FIDO P-384 and hybrid ML-DSA SSH keys, AWS KMS calls in Boto3, Hyperledger Fabric CA, DLMS/COSEM
    and IEEE 2030.5, OpenWrt and OpenBSD signing tools, secure elements; secrets written in framework
    configuration, insecure legacy renegotiation (CWE-757, a new class here); decoys for algorithms
    left out of a build.
  - SL-7347 to SL-7406, quantum: JWT libraries in seven languages, SAML and OpenID Connect settings,
    Go `crypto/mldsa` and `crypto/hpke`, HPKE and Noise names, threshold Ed25519 (FROST), .NET signature
    names and certificate keys, OpenSSL cipher strings in C, Perl, PowerShell, an RSA key in a
    Kubernetes Secret; four decoys: a workflow group and a label named after ML-DSA, a PEM header as
    placeholder text, a call under `#if 0`.
  - SL-7407 to SL-7422, weak: name-based UUIDs (MD5, SHA-1), `openssl enc` and `dgst`, `Get-FileHash`,
    TKIP and WEP (RC4), SNMPv3 with MD5 or DES.
  - SL-7423 to SL-7443, defect: old TLS or SSL versions left on, in 18 products, and ECB on the
    command line; two decoys that turn old versions off.
  - SL-7444, quantum: a BIP 340 Schnorr signature in libsecp256k1, named by its curve (EC).
- **New family `Rainbow`** on the weak axis: a post-quantum signature broken by a classical attack.
- **BN254 pairing rows are EC on the weak axis**, below 128 bits; the qrp-mcp adapter maps its
  `Pairing` to EC.
- **The qrp-mcp adapter reads `build_state`**: a line that qrp-mcp marks `off`, because no build holds
  it (`#if 0`, or a guard whose macro the file itself defines), is no longer counted as a use. A key in
  the file still is. qrp-mcp and this catalogue have the same author, so the effect is stated: with a
  development version of qrp-mcp 0.64.0, three decoys change from reported to not reported (SL-7327,
  SL-7341, SL-7406) and no other row changes. A positive row wrongly marked `off` would count as missed.
- **Candidates**: four became rows (Go `crypto/mldsa`, released in Go 1.27, two Postfix
  settings and the Schnorr signature). Among the new ones are names that no decoy class describes: the text hashed by a
  sound hash, a recorded checksum, an account name in a module path.
- **Template checks** for Solidity, `web.config`, `.env`, Postfix `main.cf`, `vsftpd.conf`,
  `hostapd.conf`, `rabbitmq.conf`, `*.properties`, `redis.conf`, `haproxy.cfg`, `squid.conf`,
  `snmp.conf`, `mongod.conf` and `.reg`; a brace check for Perl and PowerShell.
- **Results**: no scanner was measured on 0.5.0 yet; see [Results](#results). The declaration results
  carry the new generator version in their fingerprint; every outcome is unchanged.
- **Version** 0.5.0 for the catalogue and the generator.

## What changed in 0.4.1

- **cbom-tools adapter** (PR #5, by Lennonhaha; the change is in the CycloneDX reader the
  adapters share): when a component's name and its
  `algorithmFamily` name different families, the name wins; the field remains the fallback for
  names the vocabulary cannot resolve. CycloneDX 1.7 has no X25519 or X448 family, so the field
  says `ECDH` for both curves while the name says which one.
- **Results**: cbom-tools re-measured with **0.3.5** and the new adapter, in
  [`results/v0.4.1/`](results/v0.4.1/): 893 of 1443 recognised (807 with 0.3.3 in 0.4.0), 4 of
  180 decoys reported as a use (the same four), 0 wrong families, 140 of 280 on the weak axis
  (130). With the 0.4.0 adapter, 0.3.5 gives 850 of 1443 and 43 X25519/X448 rows as wrong
  families; the adapter change turns exactly those 43 into hits. The other scanners' results are
  the 0.4.0 results and were not re-run, nor were the network results; qscan and CipherIQ, whose
  output also carries `algorithmFamily`, were re-scored with generator
  0.4.1 as a check, and every outcome is the same. The declaration results
  were re-run, because the generator version is part of their fingerprint; every outcome is
  unchanged.
- **Rows**: none added or changed (catalogue sha256 `d047b6a8…`, as in 0.4.0).
- **Version** 0.4.1 for the catalogue and the generator; the generator version is part of every
  fingerprint.

## What changed in 0.4.0

- **22 rows** (2099 → 2121), all on the quantum axis:
  - SL-7250 to SL-7257, a new decoy class, **PQC-washing**: names and docstrings that say ML-KEM
    or ML-DSA on classical code, in Python, Java, Go and Node.js. Only a reported post-quantum
    family is a false alarm on these; the classical call in the file is a use (see
    [Scoring](#running-the-generator)). The class follows the PQC-washing cases of QCI's
    CBOM-Benchmark.
  - SL-7258 to SL-7271, a new `form_kind`, **`dependency`**: the manifest line that adds a library
    implementing one family, in `requirements.txt`, `package.json` and `Cargo.toml`, each with the
    package registry's description as the source.
- **Registered names read by rule** ([Registered names](#registered-names)): four IANA registries
  (TLS cipher suites, supported groups, signature schemes, JOSE algorithms) with dated copies and
  a decomposition rule in [`schema/registries.yaml`](schema/registries.yaml); `validate` checks
  each registry row against it, `python -m shorlist registries` prints the coverage, and results
  report the name's other components beside the outcome (result format 0.4).
- **Declaration axis**: a parameter mismatch between a quantum-safe and a classical group takes
  its direction from the declaration (declared quantum-safe → `overstates_protection`, declared
  classical → `understates`), as Daniel Stokes (QER) proposed; it cannot occur under the present
  scope rules, and a test fails if that changes.
- **Network axis**: SL-2064 is a TLS 1.2-only item, and the README says how many rows the axis
  sees (51 of 136 mapped).
- **Template checks** for `requirements.txt` and `Cargo.toml`.
- **README and CONTRIBUTING**: review as practised (no row has an independent reviewer yet);
  HSM contents, lockfiles and context-dependent call sites named as not covered.
- **Results** in [`results/v0.4.0/`](results/v0.4.0/) for qrp-mcp, CryptoScan, qscan, qci-pqc,
  CBOMkit-theia and CipherIQ (two modes), same versions as before; on the 2099 rows 0.3.0 had,
  every outcome is unchanged. **cbom-tools 0.3.3** is measured for the first time (807 of 1443).
  Semgrep and cdxgen were not re-run; the table gives their 0.3.0 figures, marked. The network and
  declaration results were re-run; every outcome is unchanged, the fingerprints are new.
- **Version** 0.4.0 for the catalogue and the generator; the generator version is part of every
  fingerprint, so every result is new.

## What changed in 0.3.1

- **No catalogue change.** The rows are those of 0.3.0; the catalogue sha256 is still
  `084dce514b73060b…`, so every result in [`results/v0.3.0/`](results/v0.3.0/) holds for 0.3.1.
- **A new scanner, qci-pqc 2.3.4.5** (QCI, MIT): an adapter in
  [`adapters/qci_pqc.py`](generator/shorlist/adapters/qci_pqc.py) and a row in the
  [Results](#source-code-scanners) table: 162 of 1429 quantum forms, 16 of 172 decoys reported.
- **README**: the Scoring paragraph says that the axis belongs to the row (38 quantum-family
  rows with a `weakness` block are on the weak axis) and that `parent_only` is strict; the
  Results give the rows per axis; [What it does not measure](#what-it-does-not-measure) says that
  hybrids are scored on the post-quantum half only; [Why](#why) names QCI's CBOM-Benchmark.
- **CITATION.cff and .zenodo.json** say "An open catalogue", as the README does.
- **Generator version stays 0.3.0.** Scoring did not change, and the generator version is part of
  every fingerprint: keeping it lets this release reproduce each 0.3.0 fingerprint, qci-pqc's
  included. The catalogue version (`VERSION`) is 0.3.1.

## What changed in 0.3.0

- **64 rows** (2035 → 2099), all on the quantum axis: 61 positive, 3 decoys.
  - SL-3637 to SL-3647, the generic PEM labels `PRIVATE KEY` (PKCS #8), `PUBLIC KEY` (SPKI)
    and `CERTIFICATE` for RSA-2048, P-256, Ed25519, ML-KEM-768 and ML-DSA-65, and one decoy
    (see [Test keys](#test-keys)), contributed by John B Joseph (Purplecop Security). They are
    the first rows from outside the project.
  - SL-7201 to SL-7249: PostgreSQL `ssl_groups` / `ssl_ecdh_curve`, `openssl cms`, GnuPG and
    age, jarsigner and cosign, Envoy, Istio, Linkerd and `step`, SPIRE, OAuth
    `private_key_jwt`, OPC UA security policies, MikroTik RouterOS and F5 BIG-IP.
  - SL-1179 to SL-1182: Cisco IOS XE, moved from `candidates/` after checking Cisco's own
    YANG model.
- **Declaration axis**: the exposure label per pair and the two preference offers per
  listener (`harvest_path`), proposed by Daniel Stokes (QER). All three results in
  [`results/declared/`](results/declared/) carry the label.
- **Template syntax check** for `postgresql.conf`, SPIRE `server.conf` / `agent.conf`, XML and
  MikroTik `.rsc`.
- **Candidates**: 76 (2 added, 4 promoted to `forms/`).
- **Generator version** 0.1.0 → 0.3.0. It is part of every fingerprint, so a 0.3.0 result
  never has the fingerprint of a 0.2.0 result, even for the same scanner. The 0.2.0 results
  stay in [`results/v0.2.0/`](results/v0.2.0/).
- Not in 0.3.0: the stack filter and the CI action (see [Use it](#use-it)).

## Contributing rows

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: one row per pull request, a primary
source with section and date read, a template that parses, and a decoy where one is
natural. CI checks the schema and the template syntax. **A row is never rejected because a
scanner — including the initiator's — does not recognise it**; the qrp-mcp run in CI is
informational only. Today every row is merged by the maintainer on its primary source, checked
by sample or by script for the project's own batches; no row has yet had a second, independent
reviewer (`reviewed_by` is empty on all rows), and such reviews are sought. A row found to
be wrong is **withdrawn, not deleted**: it stays with `status: withdrawn`, the reason and
the date, so that what the catalogue once claimed remains on record.

## Conflict of interest

ShorList was started by Stanimir Tenev of Elkan Electronic, who also writes qrp-mcp, one of
the scanners it can measure. To keep that from shaping the denominator: the catalogue's
rules do not depend on any scanner's output; rows are admitted on their primary source,
not on whether qrp-mcp detects them; qrp-mcp's own misses are published in `results/`
like anyone else's; and other scanners are measured and named in the same table. Reviews
from people with no tie to Elkan Electronic are explicitly sought.

## Related projects by the initiator

Open source. The scanner is measured here like any other, see above.

| Project | What it does |
|---|---|
| [qrp-mcp](https://github.com/StanimirTenev/qrp-mcp) | Finds the cryptography in source code that a quantum computer would break, and what is weak today; writes a CycloneDX CBOM and says what it did not read. Command line and MCP server, offline |
| [qrpscan](https://github.com/StanimirTenev/qrp-mcp/tree/main/crates/qrpscan) | The same scan in Rust: one program, a library to embed ([crates.io](https://crates.io/crates/qrpscan)) or a Python module ([PyPI](https://pypi.org/project/qrpscan/)) |
| [qrpcore](https://github.com/StanimirTenev/qrp-mcp/tree/main/crates/qrpcore) ([crates.io](https://crates.io/crates/qrpcore)) | The core under qrpscan: walks a tree, accounts for every file, reads text and DER. It holds no rules |

## Citing

See [`CITATION.cff`](CITATION.cff).

> Tenev, S. *ShorList: an open catalogue of cryptographic forms*, version 0.5.0, 2026.
> Zenodo. https://doi.org/10.5281/zenodo.23974515

## Licences

- Catalogue data (`forms/`, `schema/`, `results/`): [CC BY 4.0](LICENSE-DATA).
- Generator and tests (`generator/`, `tests/`, CI): [Apache-2.0](LICENSE).
