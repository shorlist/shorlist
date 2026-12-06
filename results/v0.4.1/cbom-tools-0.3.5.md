**Of 1443 positive forms in ShorList 0.4.1, cbom-tools 0.3.5 recognises 893; of 180 decoys it reports 4 as a use. This measures recognition of a form in a minimal context; it is not recall and not finding in a real tree.**

catalogue 0.4.1 sha256 `d047b6a86167b740…` · generator 0.4.1 · fingerprint `24cf76710fc7093f…`

| positive forms | hit | parent only | wrong family | file only (no line; not a hit) | miss | decoys | ok | false alarm |
|---|---|---|---|---|---|---|---|---|
| 1443 | 893 | 1 | 0 | 0 | 549 | 180 | 176 | 4 |

Registered names (413 positive rows whose literal is a name in schema/registries.yaml): every quantum component of the name reported on 359; wrong family that is another component of the same name on 0 (beside the outcome, not part of it).

| form_kind | positive: hit / n | file only | decoys: false alarm / n |
|---|---|---|---|
| api_call | 145 / 287 | 0 | 4 / 33 |
| api_string | 105 / 129 | 0 | 0 / 23 |
| cli | 82 / 115 | 0 | 0 / 13 |
| config_key | 3 / 5 | 0 | 0 / 4 |
| config_value | 38 / 196 | 0 | 0 / 34 |
| curve_name | 26 / 47 | 0 | 0 / 4 |
| dependency | 0 / 14 | 0 | 0 / 0 |
| file_format | 10 / 39 | 0 | 0 / 4 |
| oid | 22 / 59 | 0 | 0 / 3 |
| registry_id | 462 / 552 | 0 | 0 / 62 |

| family | positive: hit / n | file only | decoys: false alarm / n |
|---|---|---|---|
| DH | 125 / 192 | 0 | 0 / 26 |
| DSA | 20 / 40 | 0 | 0 / 10 |
| EC | 78 / 144 | 0 | 0 / 15 |
| ECDH | 162 / 218 | 0 | 0 / 25 |
| ECDSA | 91 / 151 | 0 | 0 / 18 |
| EdDSA | 48 / 91 | 0 | 0 / 5 |
| LMS | 1 / 10 | 0 | 0 / 0 |
| ML-DSA | 47 / 83 | 0 | 2 / 9 |
| ML-KEM | 67 / 114 | 0 | 2 / 16 |
| RSA | 177 / 277 | 0 | 0 / 50 |
| SLH-DSA | 30 / 33 | 0 | 0 / 1 |
| X25519 | 29 / 61 | 0 | 0 / 5 |
| X448 | 14 / 20 | 0 | 0 / 0 |
| XMSS | 4 / 9 | 0 | 0 / 0 |

| language / product | positive: hit / n | file only | decoys: false alarm / n |
|---|---|---|---|
| AWS CLI 2.39 / kms create-key | 2 / 7 | 0 | 0 / 1 |
| AWS CloudFormation / AWS::CertificateManager::Certificate | 2 / 3 | 0 | 0 / 0 |
| AWS CloudFormation / AWS::ElasticLoadBalancingV2::Listener | 0 / 13 | 0 | 0 / 0 |
| AWS CloudFormation / AWS::KMS::Key | 6 / 15 | 0 | 0 / 2 |
| AWS IAM policy / kms condition keys | 0 / 0 | 0 | 0 / 3 |
| Apache httpd mod_ssl | 0 / 3 | 0 | 0 / 1 |
| Azure CLI / az keyvault key create | 5 / 6 | 0 | 0 / 1 |
| Azure Key Vault REST 2025-07-01 | 15 / 16 | 0 | 0 / 1 |
| C / BoringSSL | 7 / 9 | 0 | 0 / 1 |
| C / Mbed TLS 3.6 | 12 / 22 | 0 | 0 / 3 |
| C / OpenSSL 3.5 | 26 / 37 | 0 | 0 / 4 |
| C / PKCS #11 3.2 (OASIS) | 11 / 53 | 0 | 0 / 4 |
| C / any | 1 / 4 | 0 | 0 / 0 |
| C / liboqs 0.16 | 4 / 7 | 0 | 0 / 1 |
| C / libsodium 1.0.22 | 3 / 10 | 0 | 0 / 1 |
| C / wolfSSL 5.9 | 5 / 16 | 0 | 0 / 2 |
| C# / .NET System.Security.Cryptography | 7 / 7 | 0 | 0 / 1 |
| C++ / Botan 3.14 | 8 / 14 | 0 | 0 / 1 |
| C++ / Crypto++ 8.9 | 9 / 11 | 0 | 0 / 1 |
| CLI / model_signing (sigstore/model-transparency) | 0 / 6 | 0 | 0 / 1 |
| Caddy 2.10 (JSON config) | 1 / 1 | 0 | 0 / 0 |
| Cisco IOS XE | 0 / 4 | 0 | 0 / 0 |
| Envoy v1.40 (YAML bootstrap) | 4 / 4 | 0 | 0 / 0 |
| F5 BIG-IP tmsh (v17) | 3 / 4 | 0 | 0 / 0 |
| Fortinet FortiOS | 0 / 3 | 0 | 0 / 0 |
| GnuPG 2.5 (gpg) | 0 / 3 | 0 | 0 / 0 |
| Go / cloudflare/circl | 1 / 1 | 0 | 0 / 0 |
| Go / crypto/tls | 0 / 0 | 0 | 0 / 1 |
| Go / crypto/tls 1.24 | 1 / 1 | 0 | 0 / 1 |
| Go / encoding/asn1 | 0 / 2 | 0 | 0 / 0 |
| Go / liboqs-go | 1 / 1 | 0 | 0 / 0 |
| Go / stdlib | 6 / 7 | 0 | 0 / 3 |
| Google Cloud KMS REST v1 | 0 / 2 | 0 | 0 / 1 |
| HashiCorp Vault v2.x / pki | 5 / 9 | 0 | 0 / 1 |
| HashiCorp Vault v2.x / ssh | 5 / 6 | 0 | 0 / 0 |
| HashiCorp Vault v2.x / transit | 13 / 13 | 0 | 0 / 1 |
| IANA COSE | 42 / 53 | 0 | 0 / 7 |
| IANA IKEv2 | 11 / 30 | 0 | 0 / 4 |
| IANA JOSE | 33 / 50 | 0 | 0 / 6 |
| IANA SSH | 37 / 46 | 0 | 0 / 6 |
| IANA TLS | 339 / 373 | 0 | 0 / 39 |
| Istio 1.32 (IstioOperator) | 1 / 1 | 0 | 0 / 0 |
| Istio 1.32 (IstioOperator, istiod) | 0 / 1 | 0 | 0 / 0 |
| Istio 1.32 (IstioOperator, pilot-agent) | 1 / 1 | 0 | 0 / 0 |
| JOSE JWK (RFC 7517) | 10 / 10 | 0 | 0 / 0 |
| Java / Bouncy Castle (JCA) | 0 / 2 | 0 | 0 / 0 |
| Java / Bouncy Castle JSSE 1.86 | 2 / 2 | 0 | 0 / 0 |
| Java / JCA | 2 / 5 | 0 | 0 / 5 |
| Java / JCA (JDK 24) | 3 / 3 | 0 | 0 / 1 |
| Java / JSSE (JDK 21) | 4 / 4 | 0 | 0 / 0 |
| Java / jarsigner (JDK 25) | 2 / 4 | 0 | 0 / 0 |
| Java / java.security | 0 / 0 | 0 | 0 / 2 |
| Java / java.security (JDK 24) | 0 / 0 | 0 | 0 / 4 |
| Java / keytool (JDK 24) | 15 / 17 | 0 | 0 / 2 |
| JavaScript / Node.js crypto | 9 / 10 | 0 | 2 / 3 |
| JavaScript / Node.js tls | 1 / 1 | 0 | 0 / 1 |
| JavaScript / Web Crypto API | 15 / 15 | 0 | 0 / 3 |
| JavaScript / npm package.json | 0 / 4 | 0 | 0 / 0 |
| Juniper Junos OS | 0 / 3 | 0 | 0 / 0 |
| Kotlin / Android JCA | 2 / 3 | 0 | 0 / 0 |
| Kotlin / Android Keystore | 5 / 10 | 0 | 0 / 2 |
| Linkerd 2 / smallstep step CLI | 0 / 1 | 0 | 0 / 0 |
| MikroTik RouterOS 7 | 0 / 5 | 0 | 0 / 0 |
| OMS bundle (pre-v1.1.0, model_signing <= 1.0.x) | 3 / 3 | 0 | 0 / 0 |
| OPC UA (UA-.NETStandard 2.0.1 ApplicationConfiguration XML) | 0 / 6 | 0 | 0 / 1 |
| OpenID Connect / OAuth client registration (JSON) | 2 / 2 | 0 | 0 / 0 |
| OpenSC pkcs11-tool 0.26.1 | 3 / 3 | 0 | 0 / 2 |
| OpenSSH 10.2 authorized_keys | 0 / 7 | 0 | 0 / 1 |
| OpenSSH 10.2 known_hosts | 0 / 2 | 0 | 0 / 1 |
| OpenSSH 10.2 ssh-keygen | 6 / 6 | 0 | 0 / 1 |
| OpenSSH sshd | 0 / 14 | 0 | 0 / 5 |
| OpenSSL 3.5 ASN1_generate_nconf config | 0 / 8 | 0 | 0 / 1 |
| OpenSSL CLI | 9 / 10 | 0 | 0 / 2 |
| OpenSSL CLI 3.5 (cms) | 0 / 2 | 0 | 0 / 0 |
| OpenVPN 2.6 (OpenSSL 3.5) | 1 / 1 | 0 | 0 / 0 |
| PEM / OpenSSL 3.5 | 0 / 20 | 0 | 0 / 2 |
| PHP / ext/openssl | 4 / 9 | 0 | 0 / 1 |
| PHP / ext/sodium | 0 / 6 | 0 | 0 / 1 |
| PHP / phpseclib 3.0 | 5 / 7 | 0 | 0 / 1 |
| PostgreSQL 17 (postgresql.conf) | 0 / 1 | 0 | 0 / 0 |
| PostgreSQL 18 (postgresql.conf) | 0 / 2 | 0 | 0 / 1 |
| PostgreSQL 18 (postgresql.conf, OpenSSL 3.5) | 0 / 1 | 0 | 0 / 0 |
| Python / Boto3 1.43 (acm) | 2 / 3 | 0 | 0 / 0 |
| Python / Boto3 1.43 (kms) | 12 / 19 | 0 | 0 / 1 |
| Python / PyCryptodome | 6 / 11 | 0 | 0 / 1 |
| Python / any | 44 / 88 | 0 | 0 / 5 |
| Python / liboqs-python | 2 / 2 | 0 | 0 / 0 |
| Python / logging | 0 / 0 | 0 | 0 / 1 |
| Python / model_signing (sigstore/model-transparency) | 0 / 6 | 0 | 0 / 1 |
| Python / pip requirements.txt | 0 / 3 | 0 | 0 / 0 |
| Python / pyca cryptography | 4 / 5 | 0 | 2 / 3 |
| Python / ssl | 6 / 7 | 0 | 0 / 2 |
| Ruby / RbNaCl 7.1 | 0 / 2 | 0 | 0 / 0 |
| Ruby / openssl | 14 / 15 | 0 | 0 / 3 |
| Rust / Cargo.toml | 0 / 7 | 0 | 0 / 0 |
| Rust / RustCrypto dsa 0.7 | 1 / 1 | 0 | 0 / 0 |
| Rust / RustCrypto k256 0.14 | 1 / 1 | 0 | 0 / 0 |
| Rust / RustCrypto ml-dsa 0.1 | 1 / 1 | 0 | 0 / 0 |
| Rust / RustCrypto ml-kem 0.3 | 1 / 1 | 0 | 0 / 0 |
| Rust / RustCrypto p256 0.14 | 2 / 2 | 0 | 0 / 0 |
| Rust / RustCrypto p384 0.14 | 1 / 1 | 0 | 0 / 0 |
| Rust / RustCrypto rsa 0.9 | 5 / 5 | 0 | 0 / 1 |
| Rust / RustCrypto slh-dsa 0.1 | 1 / 1 | 0 | 0 / 0 |
| Rust / aws-lc-rs 1.19 | 8 / 11 | 0 | 0 / 0 |
| Rust / ed25519-dalek 3 | 0 / 1 | 0 | 0 / 0 |
| Rust / ring 0.17 | 7 / 10 | 0 | 0 / 1 |
| Rust / rustls 0.23 | 11 / 11 | 0 | 0 / 3 |
| Rust / x25519-dalek 3 | 3 / 3 | 0 | 0 / 0 |
| SPIRE v1.16 (agent.conf) | 0 / 1 | 0 | 0 / 0 |
| SPIRE v1.16 (server.conf) | 0 / 3 | 0 | 0 / 0 |
| Sigstore trusted root JSON | 6 / 8 | 0 | 0 / 0 |
| Swift / Apple CryptoKit | 5 / 15 | 0 | 0 / 2 |
| Swift / Apple Security framework | 1 / 6 | 0 | 0 / 0 |
| Terraform / hashicorp/aws 6.72 | 0 / 14 | 0 | 0 / 2 |
| Terraform / hashicorp/azurerm 5.13 | 0 / 8 | 0 | 0 / 1 |
| Terraform / hashicorp/google 8.10 | 0 / 35 | 0 | 0 / 2 |
| Terraform / hashicorp/tls 4.4 | 0 / 9 | 0 | 0 / 1 |
| Traefik v3 (dynamic YAML) | 1 / 1 | 0 | 0 / 0 |
| YAML (model-signing pipeline policy) | 0 / 0 | 0 | 0 / 1 |
| age v1.3 | 0 / 2 | 0 | 0 / 0 |
| cert-manager 1.21 / Certificate | 6 / 14 | 0 | 0 / 3 |
| cosign v3.1 | 2 / 2 | 0 | 0 / 0 |
| gcloud CLI / kms keys create | 9 / 11 | 0 | 0 / 1 |
| nginx | 0 / 6 | 0 | 0 / 2 |
| smallstep step CLI | 1 / 1 | 0 | 0 / 0 |
| strongSwan swanctl | 0 / 6 | 0 | 0 / 1 |

**weak axis** (scored apart; not in the figures above)

| positive | hit | parent_only | wrong_family | file_only | miss | decoys | ok | false alarm |
|---|---|---|---|---|---|---|---|---|
| 280 | 140 | 0 | 2 | 0 | 138 | 31 | 31 | 0 |

**defect axis** (scored apart; not in the figures above)

| positive | hit | wrong_class | miss | decoys | ok | false alarm | fixed files | false alarm |
|---|---|---|---|---|---|---|---|---|
| 162 | 0 | 0 | 162 | 25 | 25 | 0 | 162 | 0 |

| id | decoy | outcome | reported as use | reported as not-use | role ok | size ok |
|---|---|---|---|---|---|---|
| SL-0001 |  | hit | RSA | — | — | no |
| SL-0002 |  | hit | ECDSA | — | yes | — |
| SL-0003 |  | hit | ML-KEM | — | yes | — |
| SL-0004 |  | hit | RSA | — | — | — |
| SL-0005 |  | miss | — | — | — | — |
| SL-0006 |  | hit | ML-KEM | — | yes | — |
| SL-0007 |  | miss | — | — | — | — |
| SL-0008 |  | hit | RSA | — | — | no |
| SL-0009 |  | hit | ECDSA | — | yes | — |
| SL-0010 |  | hit | ML-KEM | — | yes | — |
| SL-0011 |  | miss | — | — | — | — |
| SL-0012 |  | miss | — | — | — | — |
| SL-0013 |  | miss | — | — | — | — |
| SL-0014 |  | miss | — | — | — | — |
| SL-0015 |  | miss | — | — | — | — |
| SL-0016 |  | hit | EC, ECDSA | — | yes | no |
| SL-0017 |  | hit | RSA | — | no | — |
| SL-0018 |  | hit | ML-KEM | — | yes | — |
| SL-0019 |  | hit | RSA | — | no | — |
| SL-0020 |  | hit | ECDSA | — | yes | no |
| SL-0021 | yes | ok | — | — | — | — |
| SL-0022 | yes | ok | — | — | — | — |
| SL-0023 | yes | ok | — | — | — | — |
| SL-0024 | yes | ok | — | — | — | — |
| SL-0025 | yes | ok | — | — | — | — |
| SL-0026 | yes | ok | — | — | — | — |
| SL-0027 | yes | ok | — | — | — | — |
| SL-0028 | yes | ok | — | — | — | — |
| SL-0029 | yes | ok | — | — | — | — |
| SL-0030 | yes | ok | — | — | — | — |
| SL-0100 |  | hit | RSA | — | no | — |
| SL-0101 |  | hit | ECDSA | — | yes | — |
| SL-0102 |  | hit | RSA | — | no | — |
| SL-0103 |  | hit | RSA | — | no | — |
| SL-0104 |  | hit | RSA | — | no | — |
| SL-0105 |  | hit | EC, ECDSA | — | yes | no |
| SL-0106 |  | hit | RSA | — | no | — |
| SL-0107 |  | hit | RSA | — | no | — |
| SL-0108 |  | hit | EC, ECDSA | — | yes | no |
| SL-0109 |  | hit | RSA | — | no | — |
| SL-0110 |  | hit | RSA | — | no | — |
| SL-0111 |  | hit | RSA | — | no | — |
| SL-0112 |  | hit | EdDSA | — | yes | — |
| SL-0113 |  | hit | EdDSA | — | yes | — |
| SL-0114 |  | hit | RSA | — | no | — |
| SL-0115 |  | hit | RSA | — | no | — |
| SL-0116 |  | hit | RSA | — | no | — |
| SL-0117 |  | hit | ECDSA | — | yes | no |
| SL-0118 |  | hit | ECDSA | — | yes | no |
| SL-0119 |  | hit | ECDSA | — | yes | no |
| SL-0120 |  | hit | ML-DSA | — | yes | — |
| SL-0121 |  | hit | ML-DSA | — | yes | — |
| SL-0122 |  | hit | ML-DSA | — | yes | — |
| SL-0123 |  | hit | SLH-DSA | — | yes | — |
| SL-0124 |  | hit | SLH-DSA | — | yes | — |
| SL-0125 |  | hit | SLH-DSA | — | yes | — |
| SL-0126 |  | hit | SLH-DSA | — | yes | — |
| SL-0127 |  | hit | SLH-DSA | — | yes | — |
| SL-0128 |  | hit | SLH-DSA | — | yes | — |
| SL-0129 |  | hit | SLH-DSA | — | yes | — |
| SL-0130 |  | hit | SLH-DSA | — | yes | — |
| SL-0131 |  | hit | SLH-DSA | — | yes | — |
| SL-0132 |  | hit | SLH-DSA | — | yes | — |
| SL-0133 |  | hit | SLH-DSA | — | yes | — |
| SL-0134 |  | hit | SLH-DSA | — | yes | — |
| SL-0135 | yes | ok | — | — | — | — |
| SL-0136 | yes | ok | — | — | — | — |
| SL-0137 | yes | ok | — | — | — | — |
| SL-0138 | yes | ok | — | — | — | — |
| SL-0139 |  | hit | EC, ECDH | — | yes | yes |
| SL-0140 |  | hit | EC, ECDH | — | yes | yes |
| SL-0141 |  | hit | EC, ECDH | — | yes | yes |
| SL-0142 |  | hit | EC, ECDH | — | yes | yes |
| SL-0143 |  | hit | EC, ECDH | — | yes | yes |
| SL-0144 |  | hit | EC, ECDH | — | yes | yes |
| SL-0145 |  | hit | EC, ECDH | — | yes | yes |
| SL-0146 |  | hit | EC, ECDH | — | yes | yes |
| SL-0147 |  | hit | EC, ECDH | — | yes | yes |
| SL-0148 |  | hit | EC, ECDH | — | yes | yes |
| SL-0149 |  | hit | EC, ECDH | — | yes | yes |
| SL-0150 |  | hit | EC, ECDH | — | yes | yes |
| SL-0151 |  | hit | EC, ECDH | — | yes | yes |
| SL-0152 |  | hit | EC, ECDH | — | yes | yes |
| SL-0153 |  | hit | EC, ECDH | — | yes | yes |
| SL-0154 |  | hit | EC, ECDH | — | yes | yes |
| SL-0155 |  | hit | EC, ECDH | — | yes | yes |
| SL-0156 |  | hit | EC, ECDH | — | yes | yes |
| SL-0157 |  | hit | EC, ECDH | — | yes | yes |
| SL-0158 |  | hit | EC, ECDH | — | yes | yes |
| SL-0159 |  | hit | EC, ECDH | — | yes | yes |
| SL-0160 |  | hit | EC, ECDH | — | yes | yes |
| SL-0161 |  | hit | EC, ECDH | — | yes | yes |
| SL-0162 |  | hit | EC, ECDH | — | yes | yes |
| SL-0163 |  | hit | EC, ECDH | — | yes | yes |
| SL-0164 |  | hit | EC, ECDH | — | yes | yes |
| SL-0165 |  | hit | EC, ECDH | — | yes | yes |
| SL-0166 |  | hit | EC, ECDH | — | yes | yes |
| SL-0167 |  | hit | ECDH, X25519 | — | yes | — |
| SL-0168 |  | hit | ECDH, X448 | — | yes | — |
| SL-0169 |  | miss | — | — | — | — |
| SL-0170 |  | miss | — | — | — | — |
| SL-0171 |  | miss | — | — | — | — |
| SL-0172 |  | hit | DH | — | yes | yes |
| SL-0173 |  | hit | DH | — | yes | yes |
| SL-0174 |  | hit | DH | — | yes | yes |
| SL-0175 |  | hit | DH | — | yes | yes |
| SL-0176 |  | hit | DH | — | yes | yes |
| SL-0177 |  | hit | ML-KEM | — | yes | — |
| SL-0178 |  | hit | ML-KEM | — | yes | — |
| SL-0179 |  | hit | ML-KEM | — | yes | — |
| SL-0180 |  | hit | ECDH, ML-KEM, X25519 | — | yes | — |
| SL-0181 |  | hit | ML-KEM | — | yes | — |
| SL-0182 |  | hit | ML-KEM | — | yes | — |
| SL-0183 |  | hit | ML-KEM | — | yes | — |
| SL-0184 |  | hit | ML-KEM | — | yes | — |
| SL-0185 |  | hit | ECDH, ML-KEM, X448 | — | yes | — |
| SL-0186 |  | miss | — | — | — | — |
| SL-0187 |  | miss | — | — | — | — |
| SL-0188 | yes | ok | — | — | — | — |
| SL-0189 | yes | ok | — | — | — | — |
| SL-0190 | yes | ok | — | — | — | — |
| SL-0191 | yes | ok | — | — | — | — |
| SL-0192 | yes | ok | — | — | — | — |
| SL-0193 |  | hit | RSA | — | no | — |
| SL-0194 |  | hit | RSA | — | no | — |
| SL-0195 |  | hit | RSA | — | no | — |
| SL-0196 |  | hit | RSA | — | no | — |
| SL-0197 |  | hit | RSA | — | no | — |
| SL-0198 |  | hit | RSA | — | no | — |
| SL-0199 |  | hit | RSA | — | no | — |
| SL-0200 |  | hit | RSA | — | no | — |
| SL-0201 |  | hit | RSA | — | no | — |
| SL-0202 |  | hit | RSA | — | no | — |
| SL-0203 |  | hit | DH, DSA | — | yes | — |
| SL-0204 |  | hit | DH, DSA | — | yes | — |
| SL-0205 |  | hit | DH, DSA | — | yes | — |
| SL-0206 |  | hit | DH, RSA | — | yes | — |
| SL-0207 |  | hit | DH, RSA | — | yes | — |
| SL-0208 |  | hit | DH, RSA | — | yes | — |
| SL-0209 |  | hit | DH, DSA | — | yes | — |
| SL-0210 |  | hit | DH, DSA | — | yes | — |
| SL-0211 |  | hit | DH, DSA | — | yes | — |
| SL-0212 |  | hit | DH, RSA | — | yes | — |
| SL-0213 |  | hit | DH, RSA | — | yes | — |
| SL-0214 |  | hit | DH, RSA | — | yes | — |
| SL-0215 |  | miss | — | — | — | — |
| SL-0216 |  | miss | — | — | — | — |
| SL-0217 |  | miss | — | — | — | — |
| SL-0218 |  | miss | — | — | — | — |
| SL-0219 |  | miss | — | — | — | — |
| SL-0220 |  | hit | DH | — | yes | — |
| SL-0221 |  | hit | RSA | — | no | — |
| SL-0222 |  | hit | RSA | — | no | — |
| SL-0223 |  | hit | DH, DSA | — | yes | — |
| SL-0224 |  | hit | DH, RSA | — | yes | — |
| SL-0225 |  | hit | DH, DSA | — | yes | — |
| SL-0226 |  | hit | DH, RSA | — | yes | — |
| SL-0227 |  | miss | — | — | — | — |
| SL-0228 |  | hit | RSA | — | no | — |
| SL-0229 |  | hit | DH, DSA | — | yes | — |
| SL-0230 |  | hit | DH, RSA | — | yes | — |
| SL-0231 |  | hit | DH, DSA | — | yes | — |
| SL-0232 |  | hit | DH, RSA | — | yes | — |
| SL-0233 |  | miss | — | — | — | — |
| SL-0234 |  | hit | RSA | — | no | — |
| SL-0235 |  | hit | RSA | — | no | — |
| SL-0236 |  | hit | RSA | — | no | — |
| SL-0237 |  | hit | DH, DSA | — | yes | — |
| SL-0238 |  | hit | DH, RSA | — | yes | — |
| SL-0239 |  | hit | DH, DSA | — | yes | — |
| SL-0240 |  | hit | RSA | — | no | — |
| SL-0241 |  | hit | DH, DSA | — | yes | — |
| SL-0242 |  | hit | DH, RSA | — | yes | — |
| SL-0243 |  | hit | DH, DSA | — | yes | — |
| SL-0244 |  | hit | DH, RSA | — | yes | — |
| SL-0245 |  | miss | — | — | — | — |
| SL-0246 |  | hit | DH, RSA | — | yes | — |
| SL-0247 |  | hit | DH, DSA | — | yes | — |
| SL-0248 |  | hit | DH, RSA | — | yes | — |
| SL-0249 |  | hit | DH, DSA | — | yes | — |
| SL-0250 |  | hit | DH, RSA | — | yes | — |
| SL-0251 |  | miss | — | — | — | — |
| SL-0252 |  | miss | — | — | — | — |
| SL-0253 |  | hit | RSA | — | no | — |
| SL-0254 |  | hit | DH, DSA | — | yes | — |
| SL-0255 |  | hit | DH, RSA | — | yes | — |
| SL-0256 |  | hit | DH, DSA | — | yes | — |
| SL-0257 |  | hit | DH, RSA | — | yes | — |
| SL-0258 |  | miss | — | — | — | — |
| SL-0259 |  | hit | DH | — | yes | — |
| SL-0260 |  | hit | DH | — | yes | — |
| SL-0261 |  | hit | DH | — | yes | — |
| SL-0262 |  | hit | DH | — | yes | — |
| SL-0263 |  | hit | RSA | — | no | — |
| SL-0264 |  | hit | RSA | — | no | — |
| SL-0265 |  | hit | RSA | — | no | — |
| SL-0266 |  | hit | RSA | — | no | — |
| SL-0267 |  | hit | RSA | — | no | — |
| SL-0268 |  | hit | DH, DSA | — | yes | — |
| SL-0269 |  | hit | DH, RSA | — | yes | — |
| SL-0270 |  | hit | DH, DSA | — | yes | — |
| SL-0271 |  | hit | DH, RSA | — | yes | — |
| SL-0272 |  | miss | — | — | — | — |
| SL-0273 |  | hit | RSA | — | no | — |
| SL-0274 |  | hit | DH, RSA | — | yes | — |
| SL-0275 |  | hit | DH, RSA | — | yes | — |
| SL-0276 |  | hit | DH, RSA | — | yes | — |
| SL-0277 |  | hit | DH, RSA | — | yes | — |
| SL-0278 |  | hit | DH, DSA | — | yes | — |
| SL-0279 |  | hit | DH, DSA | — | yes | — |
| SL-0280 |  | hit | DH, DSA | — | yes | — |
| SL-0281 |  | hit | DH, DSA | — | yes | — |
| SL-0282 |  | miss | — | — | — | — |
| SL-0283 |  | miss | — | — | — | — |
| SL-0284 |  | hit | DH | — | yes | — |
| SL-0285 |  | hit | DH | — | yes | — |
| SL-0286 |  | hit | RSA | — | no | — |
| SL-0287 |  | hit | RSA | — | no | — |
| SL-0288 |  | hit | DH | — | yes | — |
| SL-0289 |  | hit | DH | — | yes | — |
| SL-0290 |  | hit | DH | — | yes | — |
| SL-0291 |  | hit | DH | — | yes | — |
| SL-0292 |  | hit | RSA | — | no | — |
| SL-0293 |  | hit | RSA | — | no | — |
| SL-0294 |  | hit | RSA | — | no | — |
| SL-0295 |  | hit | RSA | — | no | — |
| SL-0296 |  | hit | RSA | — | no | — |
| SL-0297 |  | hit | DH, DSA | — | yes | — |
| SL-0298 |  | hit | DH, RSA | — | yes | — |
| SL-0299 |  | hit | DH, DSA | — | yes | — |
| SL-0300 |  | hit | DH, RSA | — | yes | — |
| SL-0301 |  | miss | — | — | — | — |
| SL-0302 |  | hit | RSA | — | no | — |
| SL-0303 |  | hit | DH, DSA | — | yes | — |
| SL-0304 |  | hit | DH, RSA | — | yes | — |
| SL-0305 |  | hit | DH, DSA | — | yes | — |
| SL-0306 |  | hit | DH, RSA | — | yes | — |
| SL-0307 |  | miss | — | — | — | — |
| SL-0308 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0309 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0310 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0311 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0312 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0313 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0314 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0315 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0316 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0317 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0318 |  | hit | ECDH, RSA | — | yes | — |
| SL-0319 |  | hit | ECDH, RSA | — | yes | — |
| SL-0320 |  | hit | ECDH, RSA | — | yes | — |
| SL-0321 |  | hit | ECDH, RSA | — | yes | — |
| SL-0322 |  | hit | ECDH, RSA | — | yes | — |
| SL-0323 |  | hit | ECDH, RSA | — | yes | — |
| SL-0324 |  | hit | ECDH, RSA | — | yes | — |
| SL-0325 |  | hit | ECDH, RSA | — | yes | — |
| SL-0326 |  | hit | ECDH, RSA | — | yes | — |
| SL-0327 |  | hit | ECDH, RSA | — | yes | — |
| SL-0328 |  | miss | — | — | — | — |
| SL-0329 |  | miss | — | — | — | — |
| SL-0330 |  | miss | — | — | — | — |
| SL-0331 |  | miss | — | — | — | — |
| SL-0332 |  | miss | — | — | — | — |
| SL-0333 |  | hit | RSA | — | no | — |
| SL-0334 |  | hit | DSA | — | yes | — |
| SL-0335 |  | hit | RSA | — | no | — |
| SL-0336 |  | hit | DSA | — | yes | — |
| SL-0337 |  | hit | RSA | — | no | — |
| SL-0338 |  | hit | DSA | — | yes | — |
| SL-0339 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0340 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0341 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0342 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0343 |  | hit | ECDH, RSA | — | yes | — |
| SL-0344 |  | hit | ECDH, RSA | — | yes | — |
| SL-0345 |  | hit | ECDH, RSA | — | yes | — |
| SL-0346 |  | hit | ECDH, RSA | — | yes | — |
| SL-0347 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0348 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0349 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0350 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0351 |  | hit | ECDH, RSA | — | yes | — |
| SL-0352 |  | hit | ECDH, RSA | — | yes | — |
| SL-0353 |  | hit | ECDH, RSA | — | yes | — |
| SL-0354 |  | hit | ECDH, RSA | — | yes | — |
| SL-0355 |  | hit | ECDH | — | yes | — |
| SL-0356 |  | hit | ECDH | — | yes | — |
| SL-0357 |  | hit | ECDH | — | yes | — |
| SL-0358 |  | hit | ECDH | — | yes | — |
| SL-0359 |  | hit | ECDH | — | yes | — |
| SL-0360 |  | hit | ECDH | — | yes | — |
| SL-0361 |  | hit | ECDH | — | yes | — |
| SL-0362 |  | hit | ECDH | — | yes | — |
| SL-0363 |  | hit | ECDH | — | yes | — |
| SL-0364 |  | hit | RSA | — | no | — |
| SL-0365 |  | hit | RSA | — | no | — |
| SL-0366 |  | hit | DH, DSA | — | yes | — |
| SL-0367 |  | hit | DH, DSA | — | yes | — |
| SL-0368 |  | hit | DH, RSA | — | yes | — |
| SL-0369 |  | hit | DH, RSA | — | yes | — |
| SL-0370 |  | hit | DH, DSA | — | yes | — |
| SL-0371 |  | hit | DH, DSA | — | yes | — |
| SL-0372 |  | hit | DH, RSA | — | yes | — |
| SL-0373 |  | hit | DH, RSA | — | yes | — |
| SL-0374 |  | miss | — | — | — | — |
| SL-0375 |  | miss | — | — | — | — |
| SL-0376 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0377 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0378 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0379 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0380 |  | hit | ECDH, RSA | — | yes | — |
| SL-0381 |  | hit | ECDH, RSA | — | yes | — |
| SL-0382 |  | hit | ECDH, RSA | — | yes | — |
| SL-0383 |  | hit | ECDH, RSA | — | yes | — |
| SL-0384 |  | hit | RSA | — | no | — |
| SL-0385 |  | hit | RSA | — | no | — |
| SL-0386 |  | hit | DH, RSA | — | yes | — |
| SL-0387 |  | hit | DH, RSA | — | yes | — |
| SL-0388 |  | hit | DH, RSA | — | yes | — |
| SL-0389 |  | hit | DH, RSA | — | yes | — |
| SL-0390 |  | hit | DH, DSA | — | yes | — |
| SL-0391 |  | hit | DH, DSA | — | yes | — |
| SL-0392 |  | hit | DH, DSA | — | yes | — |
| SL-0393 |  | hit | DH, DSA | — | yes | — |
| SL-0394 |  | miss | — | — | — | — |
| SL-0395 |  | miss | — | — | — | — |
| SL-0396 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0397 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0398 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0399 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0400 |  | hit | ECDH, RSA | — | yes | — |
| SL-0401 |  | hit | ECDH, RSA | — | yes | — |
| SL-0402 |  | hit | ECDH, RSA | — | yes | — |
| SL-0403 |  | hit | ECDH, RSA | — | yes | — |
| SL-0404 |  | hit | DH | — | yes | — |
| SL-0405 |  | hit | DH | — | yes | — |
| SL-0406 |  | hit | RSA | — | no | — |
| SL-0407 |  | hit | RSA | — | no | — |
| SL-0408 |  | hit | DH | — | yes | — |
| SL-0409 |  | hit | DH | — | yes | — |
| SL-0410 |  | hit | RSA | — | no | — |
| SL-0411 |  | hit | RSA | — | no | — |
| SL-0412 |  | hit | ECDH | — | yes | — |
| SL-0413 |  | hit | ECDH | — | yes | — |
| SL-0414 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0415 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0416 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0417 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0418 |  | hit | ECDH, RSA | — | yes | — |
| SL-0419 |  | hit | ECDH, RSA | — | yes | — |
| SL-0420 |  | hit | ECDH, RSA | — | yes | — |
| SL-0421 |  | hit | ECDH, RSA | — | yes | — |
| SL-0422 |  | hit | RSA | — | no | — |
| SL-0423 |  | hit | RSA | — | no | — |
| SL-0424 |  | hit | DH, RSA | — | yes | — |
| SL-0425 |  | hit | DH, RSA | — | yes | — |
| SL-0426 |  | hit | DH, RSA | — | yes | — |
| SL-0427 |  | hit | DH, RSA | — | yes | — |
| SL-0428 |  | hit | DH, DSA | — | yes | — |
| SL-0429 |  | hit | DH, DSA | — | yes | — |
| SL-0430 |  | hit | DH, DSA | — | yes | — |
| SL-0431 |  | hit | DH, DSA | — | yes | — |
| SL-0432 |  | miss | — | — | — | — |
| SL-0433 |  | miss | — | — | — | — |
| SL-0434 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0435 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0436 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0437 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0438 |  | hit | ECDH, RSA | — | yes | — |
| SL-0439 |  | hit | ECDH, RSA | — | yes | — |
| SL-0440 |  | hit | ECDH, RSA | — | yes | — |
| SL-0441 |  | hit | ECDH, RSA | — | yes | — |
| SL-0442 |  | hit | DH | — | yes | — |
| SL-0443 |  | hit | DH | — | yes | — |
| SL-0444 |  | hit | RSA | — | no | — |
| SL-0445 |  | hit | RSA | — | no | — |
| SL-0446 |  | hit | DH | — | yes | — |
| SL-0447 |  | hit | DH | — | yes | — |
| SL-0448 |  | hit | RSA | — | no | — |
| SL-0449 |  | hit | RSA | — | no | — |
| SL-0450 |  | hit | ECDH | — | yes | — |
| SL-0451 |  | hit | ECDH | — | yes | — |
| SL-0452 |  | hit | RSA | — | no | — |
| SL-0453 |  | hit | RSA | — | no | — |
| SL-0454 |  | hit | DH, RSA | — | yes | — |
| SL-0455 |  | hit | DH, RSA | — | yes | — |
| SL-0456 |  | hit | RSA | — | no | — |
| SL-0457 |  | hit | RSA | — | no | — |
| SL-0458 |  | hit | DH, RSA | — | yes | — |
| SL-0459 |  | hit | DH, RSA | — | yes | — |
| SL-0460 |  | hit | DH | — | yes | — |
| SL-0461 |  | hit | DH | — | yes | — |
| SL-0462 |  | miss | — | — | — | — |
| SL-0463 |  | miss | — | — | — | — |
| SL-0464 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0465 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0466 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0467 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0468 |  | hit | ECDH, RSA | — | yes | — |
| SL-0469 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-0470 |  | hit | DH, RSA | — | yes | — |
| SL-0471 |  | hit | ECDH | — | yes | — |
| SL-0472 |  | hit | DH | — | yes | — |
| SL-0473 |  | hit | RSA | — | no | — |
| SL-0474 |  | hit | ECDH | — | yes | — |
| SL-0475 |  | hit | ECDH | — | yes | — |
| SL-0476 |  | hit | ECDH | — | yes | — |
| SL-0477 |  | hit | ECDH | — | yes | — |
| SL-0478 | yes | ok | — | — | — | — |
| SL-0479 | yes | ok | — | — | — | — |
| SL-0480 | yes | ok | — | — | — | — |
| SL-0481 | yes | ok | — | — | — | — |
| SL-0482 | yes | ok | — | — | — | — |
| SL-0483 | yes | ok | — | — | — | — |
| SL-0484 | yes | ok | — | — | — | — |
| SL-0485 | yes | ok | — | — | — | — |
| SL-0486 | yes | ok | — | — | — | — |
| SL-0487 | yes | ok | — | — | — | — |
| SL-0488 | yes | ok | — | — | — | — |
| SL-0489 | yes | ok | — | — | — | — |
| SL-0490 | yes | ok | — | — | — | — |
| SL-0491 | yes | ok | — | — | — | — |
| SL-0492 | yes | ok | — | — | — | — |
| SL-0493 | yes | ok | — | — | — | — |
| SL-0494 | yes | ok | — | — | — | — |
| SL-0495 | yes | ok | — | — | — | — |
| SL-0496 | yes | ok | — | — | — | — |
| SL-0497 | yes | ok | — | — | — | — |
| SL-0498 | yes | ok | — | — | — | — |
| SL-0499 | yes | ok | — | — | — | — |
| SL-0500 | yes | ok | — | — | — | — |
| SL-0501 | yes | ok | — | — | — | — |
| SL-0502 | yes | ok | — | — | — | — |
| SL-0503 | yes | ok | — | — | — | — |
| SL-0504 | yes | ok | — | — | — | — |
| SL-0505 | yes | ok | — | — | — | — |
| SL-0506 | yes | ok | — | — | — | — |
| SL-0507 |  | miss | — | — | — | — |
| SL-0508 |  | miss | — | — | — | — |
| SL-0509 |  | hit | DH | — | yes | — |
| SL-0510 |  | hit | DH | — | yes | — |
| SL-0511 |  | hit | DH | — | yes | — |
| SL-0512 |  | hit | DH | — | yes | — |
| SL-0513 |  | hit | DH | — | yes | — |
| SL-0514 |  | hit | DH | — | yes | — |
| SL-0515 |  | hit | DH | — | yes | — |
| SL-0516 |  | miss | — | — | — | — |
| SL-0517 |  | miss | — | — | — | — |
| SL-0518 |  | miss | — | — | — | — |
| SL-0519 |  | miss | — | — | — | — |
| SL-0520 |  | hit | ECDH | — | yes | no |
| SL-0521 |  | hit | ECDH | — | yes | no |
| SL-0522 |  | hit | ECDH | — | yes | no |
| SL-0523 |  | hit | ML-KEM | — | yes | — |
| SL-0524 |  | hit | ML-KEM | — | yes | — |
| SL-0525 |  | hit | ECDH, ML-KEM, X25519 | — | yes | — |
| SL-0526 |  | hit | ML-KEM | — | yes | — |
| SL-0527 |  | hit | ML-KEM | — | yes | — |
| SL-0528 |  | hit | ML-KEM | — | yes | — |
| SL-0529 | yes | ok | — | — | — | — |
| SL-0530 | yes | ok | — | — | — | — |
| SL-0531 | yes | ok | — | — | — | — |
| SL-0532 |  | hit | DSA | — | yes | — |
| SL-0533 |  | hit | RSA | — | no | — |
| SL-0534 |  | hit | RSA | — | no | — |
| SL-0535 |  | hit | RSA | — | no | — |
| SL-0536 |  | hit | RSA | — | no | — |
| SL-0537 |  | miss | — | — | — | — |
| SL-0538 |  | hit | RSA | — | no | — |
| SL-0539 |  | miss | — | — | — | — |
| SL-0540 |  | hit | ECDSA | — | yes | no |
| SL-0541 |  | hit | ECDSA | — | yes | no |
| SL-0542 |  | hit | ECDSA | — | yes | no |
| SL-0543 |  | hit | DSA | — | yes | — |
| SL-0544 |  | hit | RSA | — | no | — |
| SL-0545 |  | miss | — | — | — | — |
| SL-0546 |  | hit | ECDSA | — | yes | no |
| SL-0547 |  | hit | ECDSA | — | yes | no |
| SL-0548 |  | hit | ECDSA | — | yes | no |
| SL-0549 |  | hit | EdDSA | — | yes | — |
| SL-0550 |  | hit | EdDSA | — | yes | — |
| SL-0551 |  | hit | ML-DSA | — | yes | — |
| SL-0552 |  | hit | ML-DSA | — | yes | — |
| SL-0553 |  | hit | ML-DSA | — | yes | — |
| SL-0554 |  | hit | EdDSA, ML-DSA | — | yes | — |
| SL-0555 |  | hit | ML-DSA | — | yes | — |
| SL-0556 | yes | ok | — | — | — | — |
| SL-0557 | yes | ok | — | — | — | — |
| SL-0558 | yes | ok | — | — | — | — |
| SL-0559 |  | miss | — | — | — | — |
| SL-0560 |  | miss | — | — | — | — |
| SL-0561 |  | miss | — | — | — | — |
| SL-0562 |  | miss | — | — | — | — |
| SL-0563 |  | miss | — | — | — | — |
| SL-0564 |  | miss | — | — | — | — |
| SL-0565 |  | miss | — | — | — | — |
| SL-0566 |  | miss | — | — | — | — |
| SL-0567 |  | miss | — | — | — | — |
| SL-0568 |  | miss | — | — | — | — |
| SL-0569 |  | miss | — | — | — | — |
| SL-0570 |  | miss | — | — | — | — |
| SL-0571 |  | miss | — | — | — | — |
| SL-0572 |  | miss | — | — | — | — |
| SL-0573 |  | miss | — | — | — | — |
| SL-0574 |  | miss | — | — | — | — |
| SL-0575 |  | hit | EC, ECDH | — | yes | yes |
| SL-0576 |  | hit | EC, ECDH | — | yes | yes |
| SL-0577 |  | hit | EC, ECDH | — | yes | yes |
| SL-0578 |  | hit | EC, ECDH | — | yes | yes |
| SL-0579 |  | miss | — | — | — | — |
| SL-0580 |  | miss | — | — | — | — |
| SL-0581 |  | hit | ML-KEM | — | yes | — |
| SL-0582 |  | hit | ML-KEM | — | yes | — |
| SL-0583 |  | hit | ML-KEM | — | yes | — |
| SL-0584 | yes | ok | — | — | — | — |
| SL-0585 | yes | ok | — | — | — | — |
| SL-0586 | yes | ok | — | — | — | — |
| SL-0587 |  | hit | RSA | — | no | — |
| SL-0588 |  | miss | — | — | — | — |
| SL-0589 |  | hit | EC, ECDSA | — | yes | no |
| SL-0590 |  | hit | EC, ECDSA | — | yes | no |
| SL-0591 |  | hit | EC, ECDSA | — | yes | no |
| SL-0592 | yes | ok | — | — | — | — |
| SL-0593 |  | hit | RSA | — | no | — |
| SL-0594 |  | hit | RSA | — | no | — |
| SL-0595 |  | hit | RSA | — | no | — |
| SL-0596 |  | hit | ECDSA | — | yes | no |
| SL-0597 |  | hit | ECDSA | — | yes | no |
| SL-0598 |  | hit | RSA | — | no | — |
| SL-0599 |  | hit | RSA | — | no | — |
| SL-0600 |  | hit | RSA | — | no | — |
| SL-0601 |  | miss | — | — | — | — |
| SL-0602 |  | hit | RSA | — | no | — |
| SL-0603 |  | hit | RSA | — | no | — |
| SL-0604 |  | hit | ECDH | — | yes | — |
| SL-0605 |  | hit | ECDH | — | yes | — |
| SL-0606 |  | hit | ECDH | — | yes | — |
| SL-0607 |  | hit | ECDH | — | yes | — |
| SL-0608 |  | hit | EdDSA | — | yes | — |
| SL-0609 |  | miss | — | — | — | — |
| SL-0610 |  | hit | RSA | — | no | — |
| SL-0611 |  | hit | RSA | — | no | — |
| SL-0612 |  | hit | ECDSA | — | yes | no |
| SL-0613 |  | hit | ML-DSA | — | yes | — |
| SL-0614 |  | hit | ML-DSA | — | yes | — |
| SL-0615 |  | hit | ML-DSA | — | yes | — |
| SL-0616 |  | hit | EdDSA | — | yes | — |
| SL-0617 |  | hit | EdDSA | — | yes | — |
| SL-0618 |  | miss | — | — | — | — |
| SL-0619 |  | miss | — | — | — | — |
| SL-0620 |  | miss | — | — | — | — |
| SL-0621 |  | miss | — | — | — | — |
| SL-0622 |  | miss | — | — | — | — |
| SL-0623 |  | miss | — | — | — | — |
| SL-0624 |  | miss | — | — | — | — |
| SL-0625 |  | miss | — | — | — | — |
| SL-0626 |  | miss | — | — | — | — |
| SL-0627 |  | miss | — | — | — | — |
| SL-0628 |  | miss | — | — | — | — |
| SL-0629 |  | miss | — | — | — | — |
| SL-0630 |  | miss | — | — | — | — |
| SL-0631 |  | miss | — | — | — | — |
| SL-0632 | yes | ok | — | — | — | — |
| SL-0633 | yes | ok | — | — | — | — |
| SL-0634 | yes | ok | — | — | — | — |
| SL-0635 | yes | ok | — | — | — | — |
| SL-0636 |  | miss | — | — | — | — |
| SL-0637 |  | hit | RSA | — | — | — |
| SL-0638 | yes | ok | — | — | — | — |
| SL-0639 |  | hit | EC | — | — | yes |
| SL-0640 |  | hit | EC | — | — | yes |
| SL-0641 |  | hit | EC | — | — | yes |
| SL-0642 |  | hit | EdDSA | — | yes | — |
| SL-0643 |  | hit | EdDSA | — | yes | — |
| SL-0644 |  | hit | X25519 | — | yes | — |
| SL-0645 |  | hit | X448 | — | yes | — |
| SL-0646 |  | hit | EC | — | — | yes |
| SL-0647 | yes | ok | — | — | — | — |
| SL-0648 |  | miss | — | — | — | — |
| SL-0649 |  | miss | — | — | — | — |
| SL-0650 |  | miss | — | — | — | — |
| SL-0651 |  | miss | — | — | — | — |
| SL-0652 |  | miss | — | — | — | — |
| SL-0653 |  | hit | RSA | — | no | — |
| SL-0654 |  | hit | RSA | — | no | — |
| SL-0655 |  | hit | RSA | — | no | — |
| SL-0656 |  | hit | EdDSA | — | yes | — |
| SL-0657 |  | miss | — | — | — | — |
| SL-0658 |  | miss | — | — | — | — |
| SL-0659 |  | hit | ML-DSA | — | yes | — |
| SL-0660 |  | hit | ML-DSA | — | yes | — |
| SL-0661 |  | hit | ML-DSA | — | yes | — |
| SL-0662 |  | hit | ECDSA | — | yes | no |
| SL-0663 |  | miss | — | — | — | — |
| SL-0664 |  | hit | RSA | — | no | — |
| SL-0665 |  | hit | RSA | — | no | — |
| SL-0666 |  | hit | RSA | — | no | — |
| SL-0667 |  | hit | RSA | — | no | — |
| SL-0668 |  | hit | RSA | — | no | — |
| SL-0669 |  | hit | RSA | — | no | — |
| SL-0670 |  | hit | ECDSA | — | yes | — |
| SL-0671 |  | hit | ECDSA | — | yes | — |
| SL-0672 |  | hit | ECDH | — | yes | — |
| SL-0673 |  | hit | ECDH | — | yes | — |
| SL-0674 |  | hit | ECDH | — | yes | — |
| SL-0675 |  | hit | ECDH | — | yes | — |
| SL-0676 |  | hit | ECDH | — | yes | — |
| SL-0677 |  | hit | ECDH | — | yes | — |
| SL-0678 |  | hit | ECDH | — | yes | — |
| SL-0679 |  | hit | ECDH | — | yes | — |
| SL-0680 |  | hit | ECDH | — | yes | — |
| SL-0681 |  | hit | ECDH | — | yes | — |
| SL-0682 |  | hit | EdDSA | — | yes | — |
| SL-0683 |  | miss | — | — | — | — |
| SL-0684 |  | hit | EdDSA | — | yes | — |
| SL-0685 |  | hit | ECDSA | — | yes | — |
| SL-0686 | yes | ok | — | — | — | — |
| SL-0687 | yes | ok | — | — | — | — |
| SL-0688 | yes | ok | — | — | — | — |
| SL-0689 | yes | ok | — | — | — | — |
| SL-0690 |  | hit | EC | — | — | yes |
| SL-0691 |  | hit | EC | — | — | yes |
| SL-0692 |  | hit | EC | — | — | yes |
| SL-0693 |  | hit | X25519 | — | yes | — |
| SL-0694 |  | hit | X448 | — | yes | — |
| SL-0695 |  | hit | EdDSA | — | yes | — |
| SL-0696 |  | hit | EdDSA | — | yes | — |
| SL-0697 |  | hit | EC | — | — | yes |
| SL-0698 |  | hit | EC | — | — | yes |
| SL-0699 |  | hit | EC | — | — | yes |
| SL-0700 |  | hit | EC | — | — | yes |
| SL-0701 |  | hit | EC | — | — | yes |
| SL-0702 | yes | ok | — | — | — | — |
| SL-0703 | yes | ok | — | — | — | — |
| SL-0704 |  | miss | — | — | — | — |
| SL-0705 |  | hit | RSA | — | — | — |
| SL-0706 |  | miss | — | — | — | — |
| SL-0707 | yes | ok | — | — | — | — |
| SL-1000 |  | hit | DSA | — | yes | no |
| SL-1001 |  | miss | — | — | — | — |
| SL-1002 |  | miss | — | — | — | — |
| SL-1003 |  | miss | — | — | — | — |
| SL-1004 |  | hit | DSA | — | yes | — |
| SL-1005 |  | hit | DSA | — | yes | — |
| SL-1006 |  | hit | RSA | — | no | — |
| SL-1007 |  | miss | — | — | — | — |
| SL-1008 |  | miss | — | — | — | — |
| SL-1009 |  | miss | — | — | — | — |
| SL-1010 |  | hit | RSA | — | no | — |
| SL-1011 |  | miss | — | — | — | — |
| SL-1012 |  | miss | — | — | — | — |
| SL-1013 |  | miss | — | — | — | — |
| SL-1014 |  | miss | — | — | — | — |
| SL-1015 |  | miss | — | — | — | — |
| SL-1016 |  | miss | — | — | — | — |
| SL-1017 |  | miss | — | — | — | — |
| SL-1018 | yes | ok | — | — | — | — |
| SL-1019 | yes | ok | — | — | — | — |
| SL-1020 | yes | ok | — | — | — | — |
| SL-1021 | yes | ok | — | — | — | — |
| SL-1022 |  | hit | EC | — | — | yes |
| SL-1023 |  | hit | EC | — | — | yes |
| SL-1024 |  | hit | EC | — | — | yes |
| SL-1025 |  | hit | EC | — | — | yes |
| SL-1026 |  | hit | EC | — | — | yes |
| SL-1027 |  | hit | EC | — | — | yes |
| SL-1028 |  | hit | EC | — | — | yes |
| SL-1029 |  | hit | EC | — | — | yes |
| SL-1030 |  | hit | EC | — | — | yes |
| SL-1031 |  | hit | EC | — | — | yes |
| SL-1032 |  | miss | — | — | — | — |
| SL-1033 |  | miss | — | — | — | — |
| SL-1034 |  | hit | ECDSA | — | yes | — |
| SL-1035 |  | hit | EC | — | — | yes |
| SL-1036 |  | hit | EC | — | — | yes |
| SL-1037 |  | hit | EC | — | — | yes |
| SL-1038 |  | hit | X25519 | — | yes | — |
| SL-1039 |  | hit | X448 | — | yes | — |
| SL-1040 |  | miss | — | — | — | — |
| SL-1041 |  | miss | — | — | — | — |
| SL-1042 |  | miss | — | — | — | — |
| SL-1043 |  | miss | — | — | — | — |
| SL-1044 |  | hit | RSA | — | no | — |
| SL-1045 |  | hit | RSA | — | no | — |
| SL-1046 |  | miss | — | — | — | — |
| SL-1047 |  | miss | — | — | — | — |
| SL-1048 |  | miss | — | — | — | — |
| SL-1049 |  | miss | — | — | — | — |
| SL-1050 |  | miss | — | — | — | — |
| SL-1051 |  | miss | — | — | — | — |
| SL-1052 |  | miss | — | — | — | — |
| SL-1053 |  | hit | SLH-DSA | — | yes | — |
| SL-1054 |  | hit | SLH-DSA | — | yes | — |
| SL-1055 |  | miss | — | — | — | — |
| SL-1056 |  | miss | — | — | — | — |
| SL-1057 |  | hit | XMSS | — | yes | — |
| SL-1058 |  | miss | — | — | — | — |
| SL-1059 |  | hit | EC | — | — | yes |
| SL-1060 |  | miss | — | — | — | — |
| SL-1061 |  | miss | — | — | — | — |
| SL-1062 |  | miss | — | — | — | — |
| SL-1063 |  | miss | — | — | — | — |
| SL-1064 |  | miss | — | — | — | — |
| SL-1065 |  | hit | EC | — | — | yes |
| SL-1066 |  | hit | EC | — | — | yes |
| SL-1067 |  | hit | EC | — | — | yes |
| SL-1068 |  | hit | EC | — | — | yes |
| SL-1069 |  | hit | EC | — | — | yes |
| SL-1070 |  | hit | EC | — | — | yes |
| SL-1071 |  | hit | EC | — | — | yes |
| SL-1072 |  | hit | EC | — | — | yes |
| SL-1073 |  | hit | EC | — | — | yes |
| SL-1074 |  | hit | EC | — | — | yes |
| SL-1075 |  | hit | EC | — | — | yes |
| SL-1076 |  | hit | EC | — | — | yes |
| SL-1077 |  | hit | EC | — | — | yes |
| SL-1078 |  | hit | EC | — | — | yes |
| SL-1079 |  | hit | EC | — | — | yes |
| SL-1080 |  | miss | — | — | — | — |
| SL-1081 |  | miss | — | — | — | — |
| SL-1082 |  | miss | — | — | — | — |
| SL-1083 |  | miss | — | — | — | — |
| SL-1084 |  | miss | — | — | — | — |
| SL-1085 |  | hit | EC | — | — | yes |
| SL-1086 |  | hit | EC | — | — | yes |
| SL-1087 |  | hit | EC | — | — | yes |
| SL-1088 |  | hit | EC | — | — | yes |
| SL-1089 | yes | ok | — | — | — | — |
| SL-1090 | yes | ok | — | — | — | — |
| SL-1091 | yes | ok | — | — | — | — |
| SL-1092 | yes | ok | — | — | — | — |
| SL-1093 |  | miss | — | — | — | — |
| SL-1094 |  | miss | — | — | — | — |
| SL-1095 |  | miss | — | — | — | — |
| SL-1096 |  | miss | — | — | — | — |
| SL-1097 |  | miss | — | — | — | — |
| SL-1098 |  | miss | — | — | — | — |
| SL-1099 |  | miss | — | — | — | — |
| SL-1100 |  | hit | EC | — | — | yes |
| SL-1101 |  | miss | — | — | — | — |
| SL-1102 |  | miss | — | — | — | — |
| SL-1103 |  | miss | — | — | — | — |
| SL-1104 |  | miss | — | — | — | — |
| SL-1105 |  | hit | EC | — | — | yes |
| SL-1106 |  | hit | EC | — | — | yes |
| SL-1107 |  | hit | EdDSA | — | yes | — |
| SL-1108 |  | miss | — | — | — | — |
| SL-1109 |  | miss | — | — | — | — |
| SL-1110 |  | miss | — | — | — | — |
| SL-1111 |  | miss | — | — | — | — |
| SL-1112 |  | miss | — | — | — | — |
| SL-1113 | yes | ok | — | — | — | — |
| SL-1114 |  | hit | RSA | — | — | no |
| SL-1115 |  | hit | DSA | — | yes | no |
| SL-1116 |  | hit | ECDSA | — | yes | no |
| SL-1117 |  | hit | EC, ECDH | — | yes | yes |
| SL-1118 |  | hit | ML-KEM | — | yes | — |
| SL-1119 |  | hit | DSA, ML-DSA | — | yes | — |
| SL-1120 |  | hit | SLH-DSA | — | yes | — |
| SL-1121 |  | hit | RSA | — | — | no |
| SL-1122 |  | hit | DSA | — | yes | no |
| SL-1123 |  | miss | — | — | — | — |
| SL-1124 |  | hit | EdDSA | — | yes | — |
| SL-1125 |  | miss | — | — | — | — |
| SL-1126 |  | hit | EdDSA | — | yes | — |
| SL-1127 |  | miss | — | — | — | — |
| SL-1128 |  | hit | EC | — | — | yes |
| SL-1129 |  | hit | X25519 | — | yes | — |
| SL-1130 |  | hit | EdDSA | — | yes | — |
| SL-1131 |  | hit | ML-DSA | — | yes | — |
| SL-1132 |  | hit | ML-KEM | — | yes | — |
| SL-1133 |  | hit | DH | — | yes | — |
| SL-1134 |  | hit | EC | — | — | yes |
| SL-1135 |  | hit | RSA | — | — | no |
| SL-1136 |  | hit | EC | — | — | yes |
| SL-1137 |  | hit | EdDSA | — | yes | — |
| SL-1138 |  | hit | X448 | — | yes | — |
| SL-1139 |  | hit | DSA | — | yes | — |
| SL-1140 |  | hit | ML-KEM | — | yes | — |
| SL-1141 |  | hit | ML-DSA | — | yes | — |
| SL-1142 |  | hit | SLH-DSA | — | yes | — |
| SL-1143 |  | miss | — | — | — | — |
| SL-1144 |  | miss | — | — | — | — |
| SL-1145 |  | hit | RSA | — | — | no |
| SL-1146 |  | hit | EC | — | — | yes |
| SL-1147 |  | hit | EdDSA | — | yes | — |
| SL-1148 |  | hit | X448 | — | yes | — |
| SL-1149 |  | hit | DSA | — | yes | no |
| SL-1150 |  | miss | — | — | — | — |
| SL-1151 |  | hit | ML-KEM | — | yes | — |
| SL-1152 |  | hit | ML-DSA | — | yes | — |
| SL-1153 |  | hit | SLH-DSA | — | yes | — |
| SL-1154 |  | hit | EC, ECDH | — | yes | no |
| SL-1155 |  | hit | ML-KEM | — | yes | — |
| SL-1156 |  | hit | ECDH, X25519 | — | yes | — |
| SL-1157 |  | hit | EdDSA | — | yes | — |
| SL-1158 |  | miss | — | — | — | — |
| SL-1159 | yes | ok | — | — | — | — |
| SL-1160 | yes | ok | — | — | — | — |
| SL-1161 | yes | ok | — | — | — | — |
| SL-1162 | yes | ok | — | — | — | — |
| SL-1163 | yes | ok | — | — | — | — |
| SL-1164 |  | miss | — | — | — | — |
| SL-1165 |  | miss | — | — | — | — |
| SL-1166 |  | miss | — | — | — | — |
| SL-1167 |  | miss | — | — | — | — |
| SL-1168 |  | miss | — | — | — | — |
| SL-1169 |  | miss | — | — | — | — |
| SL-1170 |  | miss | — | — | — | — |
| SL-1171 |  | miss | — | — | — | — |
| SL-1172 |  | miss | — | — | — | — |
| SL-1173 |  | miss | — | — | — | — |
| SL-1174 |  | miss | — | — | — | — |
| SL-1175 |  | miss | — | — | — | — |
| SL-1176 |  | miss | — | — | — | — |
| SL-1177 |  | miss | — | — | — | — |
| SL-1178 |  | miss | — | — | — | — |
| SL-1179 |  | miss | — | — | — | — |
| SL-1180 |  | miss | — | — | — | — |
| SL-1181 |  | miss | — | — | — | — |
| SL-1182 |  | miss | — | — | — | — |
| SL-1183 |  | miss | — | — | — | — |
| SL-1184 |  | miss | — | — | — | — |
| SL-1185 |  | miss | — | — | — | — |
| SL-1186 |  | miss | — | — | — | — |
| SL-1187 |  | miss | — | — | — | — |
| SL-1188 |  | miss | — | — | — | — |
| SL-1189 | yes | ok | — | — | — | — |
| SL-1190 | yes | ok | — | — | — | — |
| SL-1191 | yes | ok | — | — | — | — |
| SL-1192 | yes | ok | — | — | — | — |
| SL-1194 |  | miss | — | — | — | — |
| SL-2000 |  | hit | ECDSA | — | yes | no |
| SL-2001 |  | hit | ECDSA | — | yes | no |
| SL-2002 |  | miss | — | — | — | — |
| SL-2003 |  | hit | EdDSA | — | yes | — |
| SL-2004 |  | hit | RSA | — | no | — |
| SL-2005 |  | hit | RSA | — | no | — |
| SL-2006 |  | hit | RSA | — | — | — |
| SL-2007 |  | hit | X25519 | — | yes | — |
| SL-2008 |  | miss | — | — | — | — |
| SL-2009 |  | miss | — | — | — | — |
| SL-2010 |  | hit | ML-KEM | — | yes | — |
| SL-2011 |  | hit | ML-KEM | — | yes | — |
| SL-2012 |  | hit | ML-KEM | — | yes | — |
| SL-2013 |  | hit | ECDH, X25519 | — | yes | — |
| SL-2014 |  | hit | EC, ECDH | — | yes | yes |
| SL-2015 |  | hit | ECDSA | — | yes | no |
| SL-2016 |  | hit | RSA | — | no | — |
| SL-2017 |  | hit | EdDSA | — | yes | — |
| SL-2018 |  | hit | ML-DSA | — | yes | — |
| SL-2019 |  | hit | DH | — | yes | yes |
| SL-2020 |  | hit | ML-KEM | — | yes | — |
| SL-2021 |  | hit | ML-KEM | — | yes | — |
| SL-2022 |  | hit | ML-KEM | — | yes | — |
| SL-2023 |  | miss | — | — | — | — |
| SL-2024 |  | miss | — | — | — | — |
| SL-2025 |  | hit | ECDSA | — | yes | no |
| SL-2026 |  | hit | ECDSA | — | yes | no |
| SL-2027 |  | hit | EdDSA | — | yes | — |
| SL-2028 |  | miss | — | — | — | — |
| SL-2029 |  | hit | X25519 | — | yes | — |
| SL-2030 |  | hit | RSA | — | no | no |
| SL-2031 |  | hit | RSA | — | no | — |
| SL-2032 |  | hit | RSA | — | — | no |
| SL-2033 |  | hit | RSA | — | no | — |
| SL-2034 |  | hit | RSA | — | no | — |
| SL-2035 |  | hit | RSA | — | no | — |
| SL-2036 |  | hit | RSA | — | no | — |
| SL-2037 |  | hit | ECDSA | — | yes | no |
| SL-2038 |  | hit | ECDSA | — | yes | no |
| SL-2039 |  | hit | ECDSA | — | yes | no |
| SL-2040 |  | hit | ECDH | — | yes | no |
| SL-2041 |  | miss | — | — | — | — |
| SL-2042 |  | hit | X25519 | — | yes | — |
| SL-2043 |  | hit | X25519 | — | yes | — |
| SL-2044 |  | hit | X25519 | — | yes | — |
| SL-2045 |  | hit | ML-KEM | — | yes | — |
| SL-2046 |  | hit | ML-DSA | — | yes | — |
| SL-2047 |  | hit | SLH-DSA | — | yes | — |
| SL-2048 |  | hit | DSA | — | yes | — |
| SL-2049 | yes | ok | — | — | — | — |
| SL-2050 | yes | ok | — | — | — | — |
| SL-2051 | yes | ok | — | — | — | — |
| SL-2052 | yes | ok | — | — | — | — |
| SL-2053 |  | hit | RSA | — | — | no |
| SL-2054 |  | hit | EC | — | — | yes |
| SL-2055 |  | hit | EC, ECDH | — | — | yes |
| SL-2056 |  | miss | — | — | — | — |
| SL-2057 |  | hit | EC | — | — | yes |
| SL-2058 |  | hit | DH | — | yes | yes |
| SL-2059 |  | miss | — | — | — | — |
| SL-2060 |  | hit | ML-KEM | — | yes | — |
| SL-2061 |  | hit | ML-KEM | — | yes | — |
| SL-2062 |  | hit | ECDH, X25519 | — | yes | — |
| SL-2063 |  | hit | EC, ECDSA | — | yes | no |
| SL-2064 |  | hit | RSA | — | no | — |
| SL-2065 |  | miss | — | — | — | — |
| SL-2066 |  | hit | X25519 | — | yes | — |
| SL-2067 |  | miss | — | — | — | — |
| SL-2068 |  | miss | — | — | — | — |
| SL-2069 |  | miss | — | — | — | — |
| SL-2070 |  | miss | — | — | — | — |
| SL-2071 |  | hit | EC, ECDH | — | — | yes |
| SL-2072 |  | hit | RSA | — | — | — |
| SL-2073 |  | hit | DSA | — | yes | — |
| SL-2074 |  | miss | — | — | — | — |
| SL-2075 |  | hit | DSA | — | yes | no |
| SL-2076 |  | hit | EC | — | — | yes |
| SL-2077 |  | hit | EC | — | — | yes |
| SL-2078 |  | hit | X448 | — | yes | — |
| SL-2079 |  | miss | — | — | — | — |
| SL-2080 | yes | ok | — | — | — | — |
| SL-2081 | yes | ok | — | — | — | — |
| SL-2082 |  | hit | X25519 | — | yes | — |
| SL-2083 |  | miss | — | — | — | — |
| SL-2084 |  | hit | ML-KEM | — | yes | — |
| SL-2085 |  | hit | ML-KEM | — | yes | — |
| SL-2086 |  | hit | ML-DSA | — | yes | — |
| SL-2087 |  | hit | SLH-DSA | — | yes | — |
| SL-2088 |  | miss | — | — | — | — |
| SL-2089 |  | hit | ECDH, ML-KEM, X25519 | — | yes | — |
| SL-2090 |  | hit | ML-KEM | — | yes | — |
| SL-2091 | yes | ok | — | — | — | — |
| SL-2092 |  | miss | — | — | — | — |
| SL-2093 |  | miss | — | — | — | — |
| SL-2094 |  | hit | ECDSA | — | yes | — |
| SL-2095 |  | hit | RSA | — | — | no |
| SL-2096 |  | hit | EC | — | — | yes |
| SL-2097 |  | hit | EC, ECDSA | — | yes | no |
| SL-2098 |  | miss | — | — | — | — |
| SL-2099 |  | miss | — | — | — | — |
| SL-2100 |  | hit | EC, ECDH | — | yes | no |
| SL-2101 |  | miss | — | — | — | — |
| SL-2102 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-2103 |  | miss | — | — | — | — |
| SL-2104 |  | hit | ECDSA | — | yes | — |
| SL-2105 |  | hit | EC | — | — | yes |
| SL-2106 |  | hit | ECDSA | — | yes | — |
| SL-2107 |  | hit | RSA | — | no | — |
| SL-2108 |  | hit | RSA | — | no | — |
| SL-2109 |  | miss | — | — | — | — |
| SL-2110 |  | miss | — | — | — | — |
| SL-2111 |  | hit | EdDSA | — | yes | — |
| SL-2112 |  | miss | — | — | — | — |
| SL-2113 |  | miss | — | — | — | — |
| SL-2114 | yes | ok | — | — | — | — |
| SL-2115 | yes | ok | — | — | — | — |
| SL-2116 | yes | ok | — | — | — | — |
| SL-2117 |  | miss | — | — | — | — |
| SL-2118 |  | hit | EC | — | — | yes |
| SL-2119 |  | miss | — | — | — | — |
| SL-2120 |  | miss | — | — | — | — |
| SL-2121 |  | miss | — | — | — | — |
| SL-2122 |  | miss | — | — | — | — |
| SL-2123 |  | miss | — | — | — | — |
| SL-2124 |  | miss | — | — | — | — |
| SL-2125 |  | hit | SLH-DSA | — | yes | — |
| SL-2126 |  | miss | — | — | — | — |
| SL-2127 |  | hit | XMSS | — | yes | — |
| SL-2128 |  | miss | — | — | — | — |
| SL-2129 |  | hit | ML-KEM | — | yes | — |
| SL-2130 |  | miss | — | — | — | — |
| SL-2131 |  | miss | — | — | — | — |
| SL-2132 |  | hit | ECDH, X25519 | — | yes | — |
| SL-2133 | yes | ok | — | — | — | — |
| SL-2134 | yes | ok | — | — | — | — |
| SL-2135 |  | hit | EdDSA | — | yes | — |
| SL-2136 |  | hit | EdDSA | — | yes | — |
| SL-2137 |  | hit | EdDSA | — | yes | — |
| SL-2138 |  | miss | — | — | — | — |
| SL-2139 |  | miss | — | — | — | — |
| SL-2140 |  | miss | — | — | — | — |
| SL-2141 |  | miss | — | — | — | — |
| SL-2142 |  | miss | — | — | — | — |
| SL-2143 |  | miss | — | — | — | — |
| SL-2144 |  | miss | — | — | — | — |
| SL-2145 | yes | ok | — | — | — | — |
| SL-2146 |  | miss | — | — | — | — |
| SL-2147 |  | miss | — | — | — | — |
| SL-2148 |  | hit | ML-KEM | — | yes | — |
| SL-2149 |  | miss | — | — | — | — |
| SL-2150 |  | hit | SLH-DSA | — | yes | — |
| SL-2151 |  | hit | LMS | — | yes | — |
| SL-2152 |  | hit | XMSS | — | yes | — |
| SL-2153 | yes | ok | — | — | — | — |
| SL-2154 |  | miss | — | — | — | — |
| SL-2155 |  | miss | — | — | — | — |
| SL-2156 |  | hit | X25519 | — | yes | — |
| SL-2157 |  | hit | X448 | — | yes | — |
| SL-2158 |  | hit | ML-KEM | — | yes | — |
| SL-2159 |  | miss | — | — | — | — |
| SL-2160 |  | miss | — | — | — | — |
| SL-2161 |  | hit | EC, ECDH | — | — | yes |
| SL-2162 |  | hit | ECDSA | — | yes | — |
| SL-2163 |  | miss | — | — | — | — |
| SL-2164 |  | hit | EC, ECDSA | — | yes | no |
| SL-2165 |  | hit | ML-KEM | — | yes | — |
| SL-2166 |  | miss | — | — | — | — |
| SL-2167 |  | hit | RSA | — | — | no |
| SL-2168 | yes | ok | — | — | — | — |
| SL-2169 |  | hit | RSA | — | — | — |
| SL-2170 |  | miss | — | — | — | — |
| SL-2171 |  | hit | RSA | — | no | — |
| SL-2172 |  | hit | RSA | — | no | — |
| SL-2173 |  | hit | ECDSA | — | yes | — |
| SL-2174 |  | hit | EC, ECDH | — | yes | no |
| SL-2175 |  | hit | EdDSA | — | yes | — |
| SL-2176 |  | hit | ECDH, X25519 | — | yes | — |
| SL-2177 |  | hit | DSA | — | yes | — |
| SL-2178 |  | miss | — | — | — | — |
| SL-2179 |  | hit | EC, ECDH | — | — | yes |
| SL-2180 | yes | ok | — | — | — | — |
| SL-2181 | yes | ok | — | — | — | — |
| SL-2500 |  | miss | — | — | — | — |
| SL-2501 |  | miss | — | — | — | — |
| SL-2502 |  | miss | — | — | — | — |
| SL-2503 |  | hit | EC | — | — | yes |
| SL-2504 |  | hit | X25519 | — | yes | — |
| SL-2505 |  | miss | — | — | — | — |
| SL-2506 |  | hit | X448 | — | yes | — |
| SL-2507 |  | miss | — | — | — | — |
| SL-2508 |  | hit | EC | — | — | yes |
| SL-2509 |  | miss | — | — | — | — |
| SL-2510 |  | miss | — | — | — | — |
| SL-2511 |  | miss | — | — | — | — |
| SL-2512 |  | miss | — | — | — | — |
| SL-2513 |  | miss | — | — | — | — |
| SL-2514 |  | miss | — | — | — | — |
| SL-2515 |  | hit | RSA | — | — | no |
| SL-2516 |  | hit | EdDSA | — | yes | — |
| SL-2517 |  | hit | EC | — | — | yes |
| SL-2518 |  | miss | — | — | — | — |
| SL-2519 |  | miss | — | — | — | — |
| SL-2520 |  | hit | DSA | — | yes | no |
| SL-2521 |  | hit | DH | — | yes | yes |
| SL-2522 | yes | ok | — | — | — | — |
| SL-2523 | yes | ok | — | — | — | — |
| SL-2524 | yes | ok | — | — | — | — |
| SL-2525 |  | hit | RSA | — | — | no |
| SL-2526 |  | hit | RSA | — | — | no |
| SL-2527 |  | hit | EC | — | — | yes |
| SL-2528 |  | hit | EC | — | — | yes |
| SL-2529 |  | hit | EdDSA | — | yes | — |
| SL-2530 |  | hit | X25519 | — | yes | — |
| SL-2531 |  | hit | EdDSA | — | yes | — |
| SL-2532 |  | hit | X448 | — | yes | — |
| SL-2533 |  | hit | ML-DSA | — | yes | — |
| SL-2534 |  | miss | — | — | — | — |
| SL-2535 |  | hit | DSA | — | yes | no |
| SL-2536 |  | hit | DSA | — | yes | no |
| SL-2537 |  | hit | EC, ECDH | — | yes | yes |
| SL-2538 |  | hit | ECDH, X25519 | — | yes | — |
| SL-2539 |  | hit | ECDSA | — | yes | — |
| SL-2540 |  | miss | — | — | — | — |
| SL-2541 |  | miss | — | — | — | — |
| SL-2542 | yes | ok | — | — | — | — |
| SL-2543 | yes | ok | — | — | — | — |
| SL-2544 | yes | ok | — | — | — | — |
| SL-2545 |  | miss | — | — | — | — |
| SL-2546 |  | miss | — | — | — | — |
| SL-2547 |  | miss | — | — | — | — |
| SL-2548 |  | miss | — | — | — | — |
| SL-2549 |  | miss | — | — | — | — |
| SL-2550 |  | hit | EC, ECDSA | — | yes | no |
| SL-2551 |  | hit | EC, ECDH | — | yes | yes |
| SL-2552 |  | hit | RSA | — | no | — |
| SL-2553 |  | hit | RSA | — | no | — |
| SL-2554 |  | hit | ECDH | — | yes | — |
| SL-2555 |  | miss | — | — | — | — |
| SL-2556 |  | hit | RSA | — | no | — |
| SL-2557 |  | hit | ML-DSA | — | yes | — |
| SL-2558 | yes | ok | — | — | — | — |
| SL-2559 | yes | ok | — | — | — | — |
| SL-2560 |  | miss | — | — | — | — |
| SL-2561 |  | miss | — | — | — | — |
| SL-2562 |  | miss | — | — | — | — |
| SL-2563 |  | miss | — | — | — | — |
| SL-2564 |  | miss | — | — | — | — |
| SL-2565 |  | miss | — | — | — | — |
| SL-2566 |  | miss | — | — | — | — |
| SL-2567 |  | miss | — | — | — | — |
| SL-2568 |  | hit | ML-KEM | — | yes | — |
| SL-2569 |  | hit | ML-KEM | — | yes | — |
| SL-2570 |  | hit | ML-DSA | — | yes | — |
| SL-2571 |  | hit | ML-DSA | — | yes | — |
| SL-2572 |  | miss | — | — | — | — |
| SL-2573 |  | miss | — | — | — | — |
| SL-2574 |  | hit | ML-KEM, X25519 | — | yes | — |
| SL-2575 |  | miss | — | — | — | — |
| SL-2576 |  | miss | — | — | — | — |
| SL-2577 |  | miss | — | — | — | — |
| SL-2578 |  | hit | ECDSA | — | yes | — |
| SL-2579 |  | miss | — | — | — | — |
| SL-2580 |  | miss | — | — | — | — |
| SL-2581 | yes | ok | — | — | — | — |
| SL-2582 | yes | ok | — | — | — | — |
| SL-2583 |  | hit | RSA | — | no | no |
| SL-2584 |  | hit | RSA | — | no | no |
| SL-2585 |  | hit | RSA | — | no | no |
| SL-2586 |  | hit | EC, ECDSA | — | yes | no |
| SL-2587 |  | hit | EC, ECDH | — | yes | no |
| SL-2588 |  | hit | EC, ECDSA | — | yes | no |
| SL-2589 |  | hit | EdDSA | — | yes | — |
| SL-2590 |  | hit | X25519 | — | yes | — |
| SL-2591 |  | hit | EdDSA | — | yes | — |
| SL-2592 |  | hit | X448 | — | yes | — |
| SL-2593 |  | hit | ML-KEM | — | yes | — |
| SL-2594 |  | hit | ML-DSA | — | yes | — |
| SL-2595 |  | hit | SLH-DSA | — | yes | — |
| SL-2596 |  | hit | ECDSA | — | yes | — |
| SL-2597 |  | hit | X25519 | — | yes | — |
| SL-2598 | yes | ok | — | — | — | — |
| SL-2599 | yes | ok | — | — | — | — |
| SL-2600 | yes | ok | — | — | — | — |
| SL-2601 |  | hit | EC, ECDH | — | yes | yes |
| SL-2602 |  | hit | EC, ECDH | — | yes | yes |
| SL-2603 |  | miss | — | — | — | — |
| SL-2604 |  | hit | ECDH, RSA | — | yes | — |
| SL-2605 |  | hit | ECDH, ECDSA | — | yes | — |
| SL-2606 |  | hit | DH, RSA | — | yes | — |
| SL-2607 |  | hit | ECDH | — | yes | — |
| SL-2608 | yes | ok | — | — | — | — |
| SL-2609 | yes | ok | — | — | — | — |
| SL-3000 |  | miss | — | — | — | — |
| SL-3001 |  | miss | — | — | — | — |
| SL-3002 |  | miss | — | — | — | — |
| SL-3003 |  | miss | — | — | — | — |
| SL-3004 |  | miss | — | — | — | — |
| SL-3005 |  | miss | — | — | — | — |
| SL-3006 |  | miss | — | — | — | — |
| SL-3007 |  | miss | — | — | — | — |
| SL-3008 |  | hit | ML-DSA | — | yes | — |
| SL-3009 |  | hit | ML-DSA | — | yes | — |
| SL-3010 |  | hit | ML-DSA | — | yes | — |
| SL-3011 |  | hit | ML-KEM | — | yes | — |
| SL-3012 |  | hit | ML-KEM | — | yes | — |
| SL-3013 |  | hit | ML-KEM | — | yes | — |
| SL-3014 |  | miss | — | — | — | — |
| SL-3015 | yes | ok | — | — | — | — |
| SL-3016 | yes | ok | — | — | — | — |
| SL-3017 |  | miss | — | — | — | — |
| SL-3018 |  | miss | — | — | — | — |
| SL-3019 |  | miss | — | — | — | — |
| SL-3020 |  | miss | — | — | — | — |
| SL-3021 |  | miss | — | — | — | — |
| SL-3022 |  | hit | ML-DSA | — | yes | — |
| SL-3023 |  | hit | ML-KEM | — | yes | — |
| SL-3024 | yes | ok | — | — | — | — |
| SL-3025 |  | miss | — | — | — | — |
| SL-3026 |  | miss | — | — | — | — |
| SL-3027 |  | miss | — | — | — | — |
| SL-3028 |  | miss | — | — | — | — |
| SL-3029 |  | hit | ML-DSA | — | yes | — |
| SL-3030 |  | hit | ML-KEM | — | yes | — |
| SL-3031 |  | hit | RSA | — | no | — |
| SL-3032 |  | hit | RSA | — | no | — |
| SL-3033 |  | hit | RSA | — | no | — |
| SL-3034 |  | hit | RSA | — | no | — |
| SL-3035 |  | hit | RSA | — | no | — |
| SL-3036 |  | hit | RSA | — | no | — |
| SL-3037 |  | hit | ECDSA | — | yes | — |
| SL-3038 |  | hit | ECDSA | — | yes | — |
| SL-3039 |  | hit | ECDSA | — | yes | — |
| SL-3040 |  | miss | — | — | — | — |
| SL-3041 |  | miss | — | — | — | — |
| SL-3042 |  | miss | — | — | — | — |
| SL-3043 |  | hit | ECDH | — | yes | — |
| SL-3044 | yes | ok | — | — | — | — |
| SL-3045 | yes | ok | — | — | — | — |
| SL-3046 | yes | ok | — | — | — | — |
| SL-3047 | yes | ok | — | — | — | — |
| SL-3048 |  | miss | — | — | — | — |
| SL-3049 |  | miss | — | — | — | — |
| SL-3050 |  | miss | — | — | — | — |
| SL-3051 |  | miss | — | — | — | — |
| SL-3052 |  | miss | — | — | — | — |
| SL-3053 |  | miss | — | — | — | — |
| SL-3054 |  | miss | — | — | — | — |
| SL-3055 |  | miss | — | — | — | — |
| SL-3056 |  | miss | — | — | — | — |
| SL-3057 |  | miss | — | — | — | — |
| SL-3058 |  | miss | — | — | — | — |
| SL-3059 | yes | ok | — | — | — | — |
| SL-3060 | yes | ok | — | — | — | — |
| SL-3061 |  | miss | — | — | — | — |
| SL-3062 |  | hit | EC, ECDSA | — | yes | no |
| SL-3063 |  | hit | EC, ECDSA | — | yes | no |
| SL-3064 |  | miss | — | — | — | — |
| SL-3065 |  | hit | EC, ECDSA | — | yes | no |
| SL-3066 |  | hit | EC, ECDSA | — | yes | no |
| SL-3067 |  | miss | — | — | — | — |
| SL-3068 |  | miss | — | — | — | — |
| SL-3069 |  | miss | — | — | — | — |
| SL-3070 |  | miss | — | — | — | — |
| SL-3071 |  | miss | — | — | — | — |
| SL-3072 |  | miss | — | — | — | — |
| SL-3073 |  | miss | — | — | — | — |
| SL-3074 |  | miss | — | — | — | — |
| SL-3075 |  | miss | — | — | — | — |
| SL-3076 |  | miss | — | — | — | — |
| SL-3077 |  | miss | — | — | — | — |
| SL-3078 |  | miss | — | — | — | — |
| SL-3079 |  | miss | — | — | — | — |
| SL-3080 |  | miss | — | — | — | — |
| SL-3081 |  | miss | — | — | — | — |
| SL-3082 |  | miss | — | — | — | — |
| SL-3083 |  | miss | — | — | — | — |
| SL-3084 |  | miss | — | — | — | — |
| SL-3085 |  | miss | — | — | — | — |
| SL-3086 |  | miss | — | — | — | — |
| SL-3087 |  | miss | — | — | — | — |
| SL-3088 |  | miss | — | — | — | — |
| SL-3089 |  | miss | — | — | — | — |
| SL-3090 |  | miss | — | — | — | — |
| SL-3091 |  | miss | — | — | — | — |
| SL-3092 |  | miss | — | — | — | — |
| SL-3093 |  | miss | — | — | — | — |
| SL-3094 |  | miss | — | — | — | — |
| SL-3095 |  | miss | — | — | — | — |
| SL-3096 |  | miss | — | — | — | — |
| SL-3097 |  | miss | — | — | — | — |
| SL-3098 |  | miss | — | — | — | — |
| SL-3099 |  | miss | — | — | — | — |
| SL-3100 |  | miss | — | — | — | — |
| SL-3101 |  | miss | — | — | — | — |
| SL-3102 |  | miss | — | — | — | — |
| SL-3103 |  | miss | — | — | — | — |
| SL-3104 |  | miss | — | — | — | — |
| SL-3105 |  | miss | — | — | — | — |
| SL-3106 |  | miss | — | — | — | — |
| SL-3107 |  | miss | — | — | — | — |
| SL-3108 |  | miss | — | — | — | — |
| SL-3109 |  | miss | — | — | — | — |
| SL-3110 |  | miss | — | — | — | — |
| SL-3111 |  | miss | — | — | — | — |
| SL-3112 |  | miss | — | — | — | — |
| SL-3113 |  | miss | — | — | — | — |
| SL-3114 |  | miss | — | — | — | — |
| SL-3115 |  | miss | — | — | — | — |
| SL-3116 |  | miss | — | — | — | — |
| SL-3117 |  | miss | — | — | — | — |
| SL-3118 | yes | ok | — | — | — | — |
| SL-3119 | yes | ok | — | — | — | — |
| SL-3120 |  | hit | RSA | — | no | no |
| SL-3121 |  | hit | RSA | — | no | no |
| SL-3122 |  | hit | RSA | — | no | no |
| SL-3123 |  | miss | — | — | — | — |
| SL-3124 |  | hit | EC, ECDSA | — | yes | no |
| SL-3125 |  | hit | EdDSA | — | yes | — |
| SL-3126 |  | hit | ML-DSA | — | yes | — |
| SL-3127 |  | hit | SLH-DSA | — | yes | — |
| SL-3128 |  | hit | ML-KEM | — | yes | — |
| SL-3129 |  | miss | — | — | — | — |
| SL-3130 |  | hit | ECDH | — | yes | no |
| SL-3131 | yes | ok | — | — | — | — |
| SL-3132 |  | miss | — | — | — | — |
| SL-3133 |  | miss | — | — | — | — |
| SL-3134 |  | hit | RSA | — | — | no |
| SL-3135 |  | hit | RSA | — | — | no |
| SL-3136 |  | hit | EC | — | — | yes |
| SL-3137 |  | hit | EC | — | — | yes |
| SL-3138 |  | hit | EC | — | — | yes |
| SL-3139 |  | miss | — | — | — | — |
| SL-3140 |  | hit | RSA | — | no | — |
| SL-3141 |  | hit | RSA | — | no | — |
| SL-3142 |  | hit | RSA | — | no | — |
| SL-3143 |  | hit | RSA | — | no | — |
| SL-3144 |  | hit | RSA | — | no | — |
| SL-3145 |  | hit | RSA | — | no | — |
| SL-3146 |  | hit | ECDSA | — | yes | no |
| SL-3147 |  | hit | ECDSA | — | yes | no |
| SL-3148 |  | hit | ECDSA | — | yes | no |
| SL-3149 |  | hit | ECDSA | — | yes | no |
| SL-3150 |  | hit | RSA | — | — | no |
| SL-3151 |  | hit | RSA | — | — | no |
| SL-3152 |  | hit | EC | — | — | yes |
| SL-3153 |  | hit | EC | — | — | yes |
| SL-3154 |  | hit | EC | — | — | yes |
| SL-3155 |  | miss | — | — | — | — |
| SL-3156 | yes | ok | — | — | — | — |
| SL-3157 |  | miss | — | — | — | — |
| SL-3158 |  | miss | — | — | — | — |
| SL-3159 |  | miss | — | — | — | — |
| SL-3160 |  | miss | — | — | — | — |
| SL-3161 |  | miss | — | — | — | — |
| SL-3162 |  | miss | — | — | — | — |
| SL-3163 |  | miss | — | — | — | — |
| SL-3164 |  | miss | — | — | — | — |
| SL-3165 | yes | ok | — | — | — | — |
| SL-3166 |  | miss | — | — | — | — |
| SL-3167 |  | miss | — | — | — | — |
| SL-3168 |  | miss | — | — | — | — |
| SL-3169 |  | miss | — | — | — | — |
| SL-3170 |  | miss | — | — | — | — |
| SL-3171 |  | miss | — | — | — | — |
| SL-3172 |  | miss | — | — | — | — |
| SL-3173 |  | miss | — | — | — | — |
| SL-3174 |  | miss | — | — | — | — |
| SL-3175 | yes | ok | — | — | — | — |
| SL-3176 |  | hit | EdDSA | — | yes | — |
| SL-3177 |  | hit | ECDSA | — | yes | no |
| SL-3178 |  | hit | ECDSA | — | yes | no |
| SL-3179 |  | hit | ECDSA | — | yes | no |
| SL-3180 |  | hit | RSA | — | — | no |
| SL-3181 |  | hit | RSA | — | — | no |
| SL-3182 |  | hit | RSA | — | — | no |
| SL-3183 |  | hit | ML-DSA | — | yes | — |
| SL-3184 |  | hit | ML-DSA | — | yes | — |
| SL-3185 |  | hit | SLH-DSA | — | yes | — |
| SL-3186 |  | hit | SLH-DSA | — | yes | — |
| SL-3187 |  | hit | ECDSA, ML-DSA | — | yes | — |
| SL-3188 |  | hit | ECDSA | — | yes | no |
| SL-3189 |  | hit | RSA | — | — | no |
| SL-3190 |  | hit | RSA | — | — | no |
| SL-3191 |  | miss | — | — | — | — |
| SL-3192 |  | miss | — | — | — | — |
| SL-3193 |  | miss | — | — | — | — |
| SL-3194 |  | hit | EdDSA | — | yes | — |
| SL-3195 |  | hit | ML-DSA | — | yes | — |
| SL-3196 |  | miss | — | — | — | — |
| SL-3197 |  | hit | ML-DSA | — | yes | — |
| SL-3198 |  | hit | RSA | — | no | no |
| SL-3199 |  | hit | ECDSA | — | yes | no |
| SL-3200 |  | hit | ECDSA | — | yes | no |
| SL-3201 |  | hit | ECDSA | — | yes | no |
| SL-3202 |  | hit | EdDSA | — | yes | — |
| SL-3203 |  | miss | — | — | — | — |
| SL-3204 | yes | ok | — | — | — | — |
| SL-3205 |  | hit | RSA | — | — | no |
| SL-3206 |  | hit | ECDSA | — | yes | no |
| SL-3207 |  | hit | EdDSA | — | yes | — |
| SL-3208 |  | miss | — | — | — | — |
| SL-3209 |  | miss | — | — | — | — |
| SL-3210 |  | miss | — | — | — | — |
| SL-3211 |  | miss | — | — | — | — |
| SL-3212 |  | miss | — | — | — | — |
| SL-3213 |  | miss | — | — | — | — |
| SL-3214 |  | miss | — | — | — | — |
| SL-3215 |  | hit | ECDSA | — | yes | — |
| SL-3216 |  | hit | ECDSA | — | yes | — |
| SL-3217 |  | hit | ECDSA | — | yes | — |
| SL-3218 |  | miss | — | — | — | — |
| SL-3219 | yes | ok | — | — | — | — |
| SL-3220 | yes | ok | — | — | — | — |
| SL-3221 | yes | ok | — | — | — | — |
| SL-3222 | yes | ok | — | — | — | — |
| SL-3223 | yes | ok | — | — | — | — |
| SL-3224 | yes | ok | — | — | — | — |
| SL-3500 |  | miss | — | — | — | — |
| SL-3501 |  | miss | — | — | — | — |
| SL-3502 |  | miss | — | — | — | — |
| SL-3503 |  | hit | ECDSA | — | yes | — |
| SL-3504 |  | miss | — | — | — | — |
| SL-3505 |  | miss | — | — | — | — |
| SL-3506 |  | miss | — | — | — | — |
| SL-3507 |  | miss | — | — | — | — |
| SL-3508 |  | miss | — | — | — | — |
| SL-3509 |  | miss | — | — | — | — |
| SL-3510 |  | miss | — | — | — | — |
| SL-3511 |  | miss | — | — | — | — |
| SL-3512 |  | hit | SLH-DSA | — | yes | — |
| SL-3513 |  | miss | — | — | — | — |
| SL-3514 |  | miss | — | — | — | — |
| SL-3515 |  | miss | — | — | — | — |
| SL-3516 |  | miss | — | — | — | — |
| SL-3517 |  | miss | — | — | — | — |
| SL-3518 |  | miss | — | — | — | — |
| SL-3519 |  | miss | — | — | — | — |
| SL-3520 |  | miss | — | — | — | — |
| SL-3521 |  | miss | — | — | — | — |
| SL-3522 |  | miss | — | — | — | — |
| SL-3523 |  | miss | — | — | — | — |
| SL-3524 |  | miss | — | — | — | — |
| SL-3525 |  | miss | — | — | — | — |
| SL-3526 |  | hit | ECDSA | — | yes | — |
| SL-3527 |  | hit | ECDSA | — | yes | — |
| SL-3528 |  | hit | ECDSA | — | yes | — |
| SL-3529 |  | miss | — | — | — | — |
| SL-3530 |  | miss | — | — | — | — |
| SL-3531 |  | miss | — | — | — | — |
| SL-3532 |  | hit | EdDSA | — | yes | — |
| SL-3533 |  | miss | — | — | — | — |
| SL-3534 |  | miss | — | — | — | — |
| SL-3535 |  | hit | XMSS | — | yes | — |
| SL-3536 |  | miss | — | — | — | — |
| SL-3537 |  | miss | — | — | — | — |
| SL-3538 |  | miss | — | — | — | — |
| SL-3539 |  | miss | — | — | — | — |
| SL-3540 |  | miss | — | — | — | — |
| SL-3541 |  | miss | — | — | — | — |
| SL-3542 |  | hit | SLH-DSA | — | yes | — |
| SL-3543 |  | hit | SLH-DSA | — | yes | — |
| SL-3544 |  | miss | — | — | — | — |
| SL-3545 |  | miss | — | — | — | — |
| SL-3546 |  | miss | — | — | — | — |
| SL-3547 |  | miss | — | — | — | — |
| SL-3548 |  | miss | — | — | — | — |
| SL-3549 |  | miss | — | — | — | — |
| SL-3550 |  | hit | SLH-DSA | — | yes | — |
| SL-3551 |  | hit | SLH-DSA | — | yes | — |
| SL-3552 |  | miss | — | — | — | — |
| SL-3553 | yes | ok | — | — | — | — |
| SL-3554 | yes | ok | — | — | — | — |
| SL-3555 | yes | ok | — | — | — | — |
| SL-3556 | yes | ok | — | — | — | — |
| SL-3557 |  | hit | RSA | — | — | no |
| SL-3558 |  | hit | EC | — | — | yes |
| SL-3559 |  | hit | RSA | — | no | — |
| SL-3560 | yes | ok | — | — | — | — |
| SL-3561 | yes | ok | — | — | — | — |
| SL-3562 |  | hit | RSA | — | — | — |
| SL-3563 |  | hit | RSA | — | — | no |
| SL-3564 |  | miss | — | — | — | — |
| SL-3565 |  | hit | EC, ECDH | — | — | yes |
| SL-3566 |  | hit | DSA | — | yes | — |
| SL-3567 |  | hit | RSA | — | no | — |
| SL-3568 |  | hit | EdDSA | — | yes | — |
| SL-3569 |  | hit | EdDSA | — | yes | — |
| SL-3570 |  | hit | EdDSA | — | yes | — |
| SL-3571 |  | hit | ECDH, X25519 | — | yes | — |
| SL-3572 |  | hit | X25519 | — | yes | — |
| SL-3573 |  | hit | X448 | — | yes | — |
| SL-3574 |  | miss | — | — | — | — |
| SL-3575 |  | hit | ML-KEM | — | yes | — |
| SL-3576 |  | hit | ML-KEM | — | yes | — |
| SL-3577 |  | hit | ML-DSA | — | yes | — |
| SL-3578 |  | hit | ML-DSA | — | yes | — |
| SL-3579 | yes | ok | — | — | — | — |
| SL-3580 | yes | ok | — | — | — | — |
| SL-3581 |  | hit | EC, ECDH | — | yes | yes |
| SL-3582 |  | hit | ECDH, X25519 | — | yes | — |
| SL-3583 |  | hit | ECDH, X448 | — | yes | — |
| SL-3584 |  | hit | DH | — | yes | yes |
| SL-3585 | yes | ok | — | — | — | — |
| SL-3586 | yes | ok | — | — | — | — |
| SL-3587 | yes | ok | — | — | — | — |
| SL-3588 | yes | ok | — | — | — | — |
| SL-3589 |  | hit | EdDSA | — | yes | — |
| SL-3590 |  | hit | ECDSA | — | yes | no |
| SL-3591 |  | hit | ECDSA | — | yes | no |
| SL-3592 |  | hit | RSA | — | no | no |
| SL-3593 |  | hit | ECDSA | — | yes | no |
| SL-3594 |  | hit | EdDSA | — | yes | — |
| SL-3595 | yes | ok | — | — | — | — |
| SL-3596 |  | miss | — | — | — | — |
| SL-3597 |  | miss | — | — | — | — |
| SL-3598 |  | miss | — | — | — | — |
| SL-3599 |  | miss | — | — | — | — |
| SL-3600 |  | miss | — | — | — | — |
| SL-3601 |  | miss | — | — | — | — |
| SL-3602 |  | miss | — | — | — | — |
| SL-3603 |  | miss | — | — | — | — |
| SL-3604 |  | miss | — | — | — | — |
| SL-3605 | yes | ok | — | — | — | — |
| SL-3606 |  | hit | RSA | — | — | — |
| SL-3607 |  | hit | EC | — | — | yes |
| SL-3608 |  | hit | EC | — | — | yes |
| SL-3609 |  | hit | EdDSA | — | yes | — |
| SL-3610 |  | hit | EdDSA | — | yes | — |
| SL-3611 |  | hit | X25519 | — | yes | — |
| SL-3612 |  | hit | X448 | — | yes | — |
| SL-3613 |  | hit | ML-DSA | — | yes | — |
| SL-3614 |  | hit | ML-DSA | — | yes | — |
| SL-3615 |  | hit | ML-DSA | — | yes | — |
| SL-3616 |  | miss | — | — | — | — |
| SL-3617 |  | miss | — | — | — | — |
| SL-3618 |  | miss | — | — | — | — |
| SL-3619 |  | miss | — | — | — | — |
| SL-3620 |  | miss | — | — | — | — |
| SL-3621 |  | miss | — | — | — | — |
| SL-3622 |  | miss | — | — | — | — |
| SL-3623 |  | miss | — | — | — | — |
| SL-3624 | yes | ok | — | — | — | — |
| SL-3625 |  | miss | — | — | — | — |
| SL-3626 |  | miss | — | — | — | — |
| SL-3627 | yes | ok | — | — | — | — |
| SL-3628 |  | miss | — | — | — | — |
| SL-3629 |  | miss | — | — | — | — |
| SL-3630 |  | miss | — | — | — | — |
| SL-3631 |  | miss | — | — | — | — |
| SL-3632 |  | miss | — | — | — | — |
| SL-3633 |  | miss | — | — | — | — |
| SL-3634 |  | miss | — | — | — | — |
| SL-3635 |  | miss | — | — | — | — |
| SL-3636 | yes | ok | — | — | — | — |
| SL-3637 |  | miss | — | — | — | — |
| SL-3638 |  | miss | — | — | — | — |
| SL-3639 |  | miss | — | — | — | — |
| SL-3640 |  | miss | — | — | — | — |
| SL-3641 |  | miss | — | — | — | — |
| SL-3642 |  | miss | — | — | — | — |
| SL-3643 |  | miss | — | — | — | — |
| SL-3644 |  | miss | — | — | — | — |
| SL-3645 |  | miss | — | — | — | — |
| SL-3646 |  | miss | — | — | — | — |
| SL-3647 | yes | ok | — | — | — | — |
| SL-4000 |  | hit | MD5 | — | yes | — |
| SL-4001 |  | hit | SHA-1 | — | yes | — |
| SL-4002 |  | hit | MD5 | — | yes | — |
| SL-4003 |  | hit | SHA-1 | — | yes | — |
| SL-4004 |  | miss | — | — | — | — |
| SL-4005 |  | hit | MD5 | — | yes | — |
| SL-4006 |  | hit | SHA-1 | — | yes | — |
| SL-4007 |  | hit | SHA-1 | — | yes | — |
| SL-4008 |  | hit | MD5 | — | yes | — |
| SL-4009 |  | miss | — | — | — | — |
| SL-4010 |  | miss | — | — | — | — |
| SL-4011 |  | miss | — | — | — | — |
| SL-4012 |  | miss | — | — | — | — |
| SL-4013 |  | hit | MD5 | — | yes | — |
| SL-4014 |  | hit | SHA-1 | — | yes | — |
| SL-4015 |  | miss | — | — | — | — |
| SL-4016 |  | hit | 3DES | — | yes | — |
| SL-4017 |  | miss | — | — | — | — |
| SL-4018 |  | miss | — | — | — | — |
| SL-4019 |  | miss | — | — | — | — |
| SL-4020 |  | hit | MD5 | — | yes | — |
| SL-4021 |  | hit | SHA-1 | — | yes | — |
| SL-4022 |  | miss | — | — | — | — |
| SL-4023 |  | hit | SHA-1 | — | yes | — |
| SL-4024 |  | miss | — | — | — | — |
| SL-4025 |  | miss | — | — | — | — |
| SL-4026 |  | miss | — | — | — | — |
| SL-4027 |  | miss | — | — | — | — |
| SL-4028 |  | miss | — | — | — | — |
| SL-4029 |  | miss | — | — | — | — |
| SL-4030 |  | miss | — | — | — | — |
| SL-4031 |  | miss | — | — | — | — |
| SL-4032 |  | miss | — | — | — | — |
| SL-4033 |  | miss | — | — | — | — |
| SL-4034 |  | miss | — | — | — | — |
| SL-4035 |  | miss | — | — | — | — |
| SL-4036 |  | miss | — | — | — | — |
| SL-4037 |  | miss | — | — | — | — |
| SL-4038 |  | miss | — | — | — | — |
| SL-4039 |  | miss | — | — | — | — |
| SL-4040 |  | miss | — | — | — | — |
| SL-4041 |  | hit | MD5 | — | yes | — |
| SL-4042 |  | hit | SHA-1 | — | yes | — |
| SL-4043 |  | miss | — | — | — | — |
| SL-4044 |  | miss | — | — | — | — |
| SL-4045 |  | hit | MD5 | — | yes | — |
| SL-4046 |  | hit | MD5 | — | yes | — |
| SL-4047 |  | hit | SHA-1 | — | yes | — |
| SL-4048 |  | hit | SHA-1 | — | yes | — |
| SL-4049 |  | miss | — | — | — | — |
| SL-4050 |  | miss | — | — | — | — |
| SL-4051 |  | miss | — | — | — | — |
| SL-4052 |  | hit | MD5 | — | yes | — |
| SL-4053 |  | hit | SHA-1 | — | yes | — |
| SL-4054 |  | miss | — | — | — | — |
| SL-4055 |  | miss | — | — | — | — |
| SL-4056 |  | miss | — | — | — | — |
| SL-4057 |  | hit | MD5 | — | yes | — |
| SL-4058 |  | hit | SHA-1 | — | yes | — |
| SL-4059 |  | miss | — | — | — | — |
| SL-4060 |  | miss | — | — | — | — |
| SL-4061 |  | miss | — | — | — | — |
| SL-4062 |  | miss | — | — | — | — |
| SL-4063 |  | miss | — | — | — | — |
| SL-4064 |  | miss | — | — | — | — |
| SL-4065 |  | hit | SHA-1 | — | yes | — |
| SL-4066 |  | hit | MD5 | — | yes | — |
| SL-4067 |  | hit | MD5 | — | yes | — |
| SL-4068 |  | hit | SHA-1 | — | yes | — |
| SL-4069 |  | miss | — | — | — | — |
| SL-4070 |  | hit | SHA-1 | — | yes | — |
| SL-4071 |  | hit | MD5 | — | yes | — |
| SL-4072 |  | hit | 3DES | — | yes | — |
| SL-4073 |  | hit | DES | — | yes | — |
| SL-4074 |  | miss | — | — | — | — |
| SL-4075 |  | miss | — | — | — | — |
| SL-4076 |  | hit | 3DES | — | yes | — |
| SL-4077 |  | hit | SHA-1 | — | yes | — |
| SL-4078 |  | miss | — | — | — | — |
| SL-4079 |  | miss | — | — | — | — |
| SL-4080 |  | miss | — | — | — | — |
| SL-4081 |  | miss | — | — | — | — |
| SL-4082 |  | miss | — | — | — | — |
| SL-4083 |  | miss | — | — | — | — |
| SL-4084 |  | miss | — | — | — | — |
| SL-4085 |  | miss | — | — | — | — |
| SL-4086 |  | miss | — | — | — | — |
| SL-4087 |  | hit | MD5 | — | yes | — |
| SL-4088 |  | hit | SHA-1 | — | yes | — |
| SL-4089 |  | hit | 3DES | — | yes | — |
| SL-4090 |  | miss | — | — | — | — |
| SL-4091 |  | hit | MD5 | — | yes | — |
| SL-4092 |  | miss | — | — | — | — |
| SL-4093 |  | miss | — | — | — | — |
| SL-4094 |  | hit | SHA-1 | — | yes | — |
| SL-4095 |  | hit | MD5 | — | yes | — |
| SL-4096 |  | hit | SHA-1 | — | yes | — |
| SL-4097 |  | miss | — | — | — | — |
| SL-4098 |  | miss | — | — | — | — |
| SL-4099 |  | hit | MD5 | — | yes | — |
| SL-4100 |  | hit | SHA-1 | — | yes | — |
| SL-4101 |  | miss | — | — | — | — |
| SL-4102 |  | hit | 3DES | — | yes | — |
| SL-4103 |  | hit | DES | — | yes | — |
| SL-4104 |  | miss | — | — | — | — |
| SL-4105 |  | hit | MD5 | — | yes | — |
| SL-4106 |  | hit | SHA-1 | — | yes | — |
| SL-4107 |  | hit | SHA-1 | — | yes | — |
| SL-4108 |  | hit | MD5 | — | yes | — |
| SL-4109 |  | hit | 3DES | — | yes | — |
| SL-4110 |  | miss | — | — | — | — |
| SL-4111 |  | hit | MD5 | — | yes | — |
| SL-4112 |  | hit | SHA-1 | — | yes | — |
| SL-4113 |  | miss | — | — | — | — |
| SL-4114 |  | miss | — | — | — | — |
| SL-4115 |  | miss | — | — | — | — |
| SL-4116 |  | miss | — | — | — | — |
| SL-4117 |  | miss | — | — | — | — |
| SL-4118 |  | miss | — | — | — | — |
| SL-4119 |  | hit | MD5 | — | yes | — |
| SL-4120 |  | hit | MD5 | — | yes | — |
| SL-4121 |  | hit | SHA-1 | — | yes | — |
| SL-4122 |  | hit | SHA-1 | — | yes | — |
| SL-4123 | yes | ok | — | — | — | — |
| SL-4124 | yes | ok | — | — | — | — |
| SL-4125 | yes | ok | — | — | — | — |
| SL-4126 | yes | ok | — | — | — | — |
| SL-4127 | yes | ok | — | — | — | — |
| SL-4128 | yes | ok | — | — | — | — |
| SL-4129 | yes | ok | — | — | — | — |
| SL-4130 | yes | ok | — | — | — | — |
| SL-4131 | yes | ok | — | — | — | — |
| SL-4132 | yes | ok | — | — | — | — |
| SL-4133 | yes | ok | — | — | — | — |
| SL-4134 | yes | ok | — | — | — | — |
| SL-4135 | yes | ok | — | — | — | — |
| SL-4136 | yes | ok | — | — | — | — |
| SL-4500 |  | hit | MD5, RSA | — | no | — |
| SL-4501 |  | hit | MD5, RC4, RSA | — | yes | — |
| SL-4502 |  | hit | MD5, RC4, RSA | — | yes | — |
| SL-4503 |  | hit | RC4, RSA, SHA-1 | — | yes | — |
| SL-4504 |  | hit | MD5, RC2, RSA | — | yes | — |
| SL-4505 |  | hit | DES, RSA, SHA-1 | — | yes | — |
| SL-4506 |  | hit | DES, RSA, SHA-1 | — | yes | — |
| SL-4507 |  | hit | 3DES, RSA, SHA-1 | — | yes | — |
| SL-4508 |  | hit | DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4509 |  | hit | DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4510 |  | hit | 3DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4511 |  | hit | DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4512 |  | hit | DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4513 |  | hit | 3DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4514 |  | hit | DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4515 |  | hit | DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4516 |  | hit | 3DES, DH, DSA, SHA-1 | — | yes | — |
| SL-4517 |  | hit | DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4518 |  | hit | DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4519 |  | hit | 3DES, DH, RSA, SHA-1 | — | yes | — |
| SL-4520 |  | miss | — | — | — | — |
| SL-4521 |  | miss | — | — | — | — |
| SL-4522 |  | miss | — | — | — | — |
| SL-4523 |  | miss | — | — | — | — |
| SL-4524 |  | miss | — | — | — | — |
| SL-4525 |  | hit | DES, SHA-1 | — | yes | — |
| SL-4526 |  | hit | 3DES, SHA-1 | — | yes | — |
| SL-4527 |  | hit | RC4, SHA-1 | — | yes | — |
| SL-4528 |  | hit | DES, MD5 | — | yes | — |
| SL-4529 |  | hit | 3DES, MD5 | — | yes | — |
| SL-4530 |  | hit | MD5, RC4 | — | yes | — |
| SL-4531 |  | hit | MD5 | — | no | — |
| SL-4532 |  | hit | DES, SHA-1 | — | yes | — |
| SL-4533 |  | hit | RC2, SHA-1 | — | yes | — |
| SL-4534 |  | hit | RC4, SHA-1 | — | yes | — |
| SL-4535 |  | hit | DES, MD5 | — | yes | — |
| SL-4536 |  | hit | MD5, RC2 | — | yes | — |
| SL-4537 |  | hit | MD5, RC4 | — | yes | — |
| SL-4538 |  | hit | RC4, SHA-1 | — | yes | — |
| SL-4539 |  | hit | 3DES, SHA-1 | — | yes | — |
| SL-4540 |  | hit | DH, RC4, SHA-1 | — | yes | — |
| SL-4541 |  | hit | 3DES, DH, SHA-1 | — | yes | — |
| SL-4542 |  | hit | RC4, RSA, SHA-1 | — | yes | — |
| SL-4543 |  | hit | 3DES, RSA, SHA-1 | — | yes | — |
| SL-4544 |  | hit | ECDH, ECDSA, RC4, SHA-1 | — | yes | — |
| SL-4545 |  | hit | 3DES, ECDH, ECDSA, SHA-1 | — | yes | — |
| SL-4546 |  | hit | ECDH, ECDSA, RC4, SHA-1 | — | yes | — |
| SL-4547 |  | hit | 3DES, ECDH, ECDSA, SHA-1 | — | yes | — |
| SL-4548 |  | hit | ECDH, RC4, RSA, SHA-1 | — | yes | — |
| SL-4549 |  | hit | 3DES, ECDH, RSA, SHA-1 | — | yes | — |
| SL-4550 |  | hit | ECDH, RC4, RSA, SHA-1 | — | yes | — |
| SL-4551 |  | hit | 3DES, ECDH, RSA, SHA-1 | — | yes | — |
| SL-4552 |  | miss | — | — | — | — |
| SL-4553 |  | miss | — | — | — | — |
| SL-4554 |  | hit | 3DES, SHA-1 | — | yes | — |
| SL-4555 |  | hit | 3DES, RSA, SHA-1 | — | yes | — |
| SL-4556 |  | hit | 3DES, DSA, SHA-1 | — | yes | — |
| SL-4557 |  | hit | ECDH, RC4, SHA-1 | — | yes | — |
| SL-4558 |  | hit | 3DES, ECDH, SHA-1 | — | yes | — |
| SL-4559 |  | wrong_family | RSA | — | — | — |
| SL-4560 |  | wrong_family | ECDSA | — | — | — |
| SL-4561 | yes | ok | — | — | — | — |
| SL-4562 |  | miss | — | — | — | — |
| SL-4563 |  | miss | — | — | — | — |
| SL-4564 |  | miss | — | — | — | — |
| SL-4565 |  | miss | — | — | — | — |
| SL-4566 |  | miss | — | — | — | — |
| SL-4567 |  | miss | — | — | — | — |
| SL-4568 |  | miss | — | — | — | — |
| SL-4569 |  | miss | — | — | — | — |
| SL-4570 |  | miss | — | — | — | — |
| SL-4571 |  | miss | — | — | — | — |
| SL-4572 |  | miss | — | — | — | — |
| SL-4573 |  | miss | — | — | — | — |
| SL-4574 |  | miss | — | — | — | — |
| SL-4575 |  | miss | — | — | — | — |
| SL-4576 |  | miss | — | — | — | — |
| SL-4577 | yes | ok | — | — | — | — |
| SL-4578 | yes | ok | — | — | — | — |
| SL-4579 | yes | ok | — | — | — | — |
| SL-4580 | yes | ok | — | — | — | — |
| SL-4581 |  | miss | — | — | — | — |
| SL-4582 |  | miss | — | — | — | — |
| SL-4583 |  | miss | — | — | — | — |
| SL-4584 |  | miss | — | — | — | — |
| SL-4585 |  | miss | — | — | — | — |
| SL-4586 |  | miss | — | — | — | — |
| SL-4587 |  | miss | — | — | — | — |
| SL-4588 |  | miss | — | — | — | — |
| SL-4589 |  | miss | — | — | — | — |
| SL-4590 |  | miss | — | — | — | — |
| SL-4591 |  | miss | — | — | — | — |
| SL-4592 |  | miss | — | — | — | — |
| SL-4593 | yes | ok | — | — | — | — |
| SL-4594 | yes | ok | — | — | — | — |
| SL-4595 | yes | ok | — | — | — | — |
| SL-4596 | yes | ok | — | — | — | — |
| SL-4597 |  | hit | 3DES | — | yes | — |
| SL-4598 |  | hit | 3DES | — | yes | — |
| SL-4599 |  | miss | — | — | — | — |
| SL-4600 |  | miss | — | — | — | — |
| SL-4601 |  | miss | — | — | — | — |
| SL-4602 |  | hit | MD5 | — | no | — |
| SL-4603 |  | hit | MD5 | — | no | — |
| SL-4604 |  | hit | SHA-1 | — | no | — |
| SL-4605 |  | hit | SHA-1 | — | no | — |
| SL-4606 |  | hit | DH, SHA-1 | — | yes | — |
| SL-4607 |  | hit | DH, SHA-1 | — | yes | — |
| SL-4608 |  | hit | SHA-1 | — | yes | — |
| SL-4609 |  | hit | RSA | — | — | no |
| SL-4610 |  | hit | DSA | — | yes | no |
| SL-4611 |  | miss | — | — | — | — |
| SL-4612 |  | miss | — | — | — | — |
| SL-4613 |  | hit | RSA | — | — | no |
| SL-4614 |  | hit | RSA | — | — | no |
| SL-4615 |  | miss | — | — | — | — |
| SL-4616 |  | miss | — | — | — | — |
| SL-4617 |  | hit | EC | — | — | yes |
| SL-4618 |  | hit | EC | — | — | yes |
| SL-4619 |  | hit | EC | — | — | yes |
| SL-4620 |  | hit | EC | — | — | yes |
| SL-4621 | yes | ok | — | — | — | — |
| SL-4622 |  | miss | — | — | — | — |
| SL-4623 |  | miss | — | — | — | — |
| SL-4624 |  | miss | — | — | — | — |
| SL-4625 |  | miss | — | — | — | — |
| SL-4626 |  | miss | — | — | — | — |
| SL-4627 | yes | ok | — | — | — | — |
| SL-4628 |  | hit | RSA | — | — | no |
| SL-4629 |  | hit | DSA | — | yes | no |
| SL-4630 |  | hit | RSA | — | — | no |
| SL-4631 |  | hit | DSA | — | yes | no |
| SL-4632 |  | miss | — | — | — | — |
| SL-4633 | yes | ok | — | — | — | — |
| SL-4634 | yes | ok | — | — | — | — |
| SL-4635 | yes | ok | — | — | — | — |
| SL-4636 | yes | ok | — | — | — | — |
| SL-4637 | yes | ok | — | — | — | — |
| SL-4638 |  | hit | RSA | — | — | no |
| SL-4639 |  | hit | RSA | — | — | no |
| SL-4640 |  | hit | DSA | — | yes | no |
| SL-4641 |  | miss | — | — | — | — |
| SL-4642 |  | hit | EC | — | — | yes |
| SL-4643 |  | hit | RSA | — | — | no |
| SL-4644 |  | hit | DSA | — | yes | no |
| SL-4645 |  | hit | RSA | — | — | no |
| SL-4646 |  | hit | EC, ECDH, ECDSA | — | yes | no |
| SL-4647 |  | hit | EC, ECDH, ECDSA | — | yes | no |
| SL-4648 |  | hit | EC, ECDH, ECDSA | — | yes | no |
| SL-4649 |  | hit | RSA | — | — | no |
| SL-4650 |  | miss | — | — | — | — |
| SL-4651 |  | miss | — | — | — | — |
| SL-4652 |  | miss | — | — | — | — |
| SL-4653 |  | miss | — | — | — | — |
| SL-4654 |  | miss | — | — | — | — |
| SL-4655 |  | miss | — | — | — | — |
| SL-4656 |  | miss | — | — | — | — |
| SL-4657 |  | miss | — | — | — | — |
| SL-4658 |  | miss | — | — | — | — |
| SL-4659 |  | miss | — | — | — | — |
| SL-4660 | yes | ok | — | — | — | — |
| SL-4661 |  | miss | — | — | — | — |
| SL-4662 |  | miss | — | — | — | — |
| SL-4663 |  | miss | — | — | — | — |
| SL-4664 |  | miss | — | — | — | — |
| SL-4665 |  | miss | — | — | — | — |
| SL-4666 |  | miss | — | — | — | — |
| SL-4667 |  | miss | — | — | — | — |
| SL-4668 |  | miss | — | — | — | — |
| SL-4669 |  | miss | — | — | — | — |
| SL-5000 |  | miss; fixed file: ok | — | — | — | — |
| SL-5001 |  | miss; fixed file: ok | — | — | — | — |
| SL-5002 |  | miss; fixed file: ok | — | — | — | — |
| SL-5003 |  | miss; fixed file: ok | — | — | — | — |
| SL-5004 |  | miss; fixed file: ok | — | — | — | — |
| SL-5005 |  | miss; fixed file: ok | — | — | — | — |
| SL-5006 |  | miss; fixed file: ok | — | — | — | — |
| SL-5007 |  | miss; fixed file: ok | — | — | — | — |
| SL-5008 |  | miss; fixed file: ok | — | — | — | — |
| SL-5009 |  | miss; fixed file: ok | — | — | — | — |
| SL-5010 |  | miss; fixed file: ok | — | — | — | — |
| SL-5011 |  | miss; fixed file: ok | — | — | — | — |
| SL-5012 |  | miss; fixed file: ok | — | — | — | — |
| SL-5013 |  | miss; fixed file: ok | — | — | — | — |
| SL-5014 |  | miss; fixed file: ok | — | — | — | — |
| SL-5015 |  | miss; fixed file: ok | — | — | — | — |
| SL-5016 |  | miss; fixed file: ok | — | — | — | — |
| SL-5017 |  | miss; fixed file: ok | — | — | — | — |
| SL-5018 |  | miss; fixed file: ok | — | — | — | — |
| SL-5019 |  | miss; fixed file: ok | — | — | — | — |
| SL-5020 |  | miss; fixed file: ok | — | — | — | — |
| SL-5021 |  | miss; fixed file: ok | — | — | — | — |
| SL-5022 |  | miss; fixed file: ok | — | — | — | — |
| SL-5023 |  | miss; fixed file: ok | — | — | — | — |
| SL-5024 |  | miss; fixed file: ok | — | — | — | — |
| SL-5025 |  | miss; fixed file: ok | — | — | — | — |
| SL-5026 |  | miss; fixed file: ok | — | — | — | — |
| SL-5027 |  | miss; fixed file: ok | — | — | — | — |
| SL-5028 |  | miss; fixed file: ok | — | — | — | — |
| SL-5029 |  | miss; fixed file: ok | — | — | — | — |
| SL-5030 |  | miss; fixed file: ok | — | — | — | — |
| SL-5031 |  | miss; fixed file: ok | — | — | — | — |
| SL-5032 |  | miss; fixed file: ok | — | — | — | — |
| SL-5033 |  | miss; fixed file: ok | — | — | — | — |
| SL-5034 |  | miss; fixed file: ok | — | — | — | — |
| SL-5035 |  | miss; fixed file: ok | — | — | — | — |
| SL-5036 |  | miss; fixed file: ok | — | — | — | — |
| SL-5037 |  | miss; fixed file: ok | — | — | — | — |
| SL-5038 |  | miss; fixed file: ok | — | — | — | — |
| SL-5039 |  | miss; fixed file: ok | — | — | — | — |
| SL-5040 |  | miss; fixed file: ok | — | — | — | — |
| SL-5041 |  | miss; fixed file: ok | — | — | — | — |
| SL-5042 |  | miss; fixed file: ok | — | — | — | — |
| SL-5043 |  | miss; fixed file: ok | — | — | — | — |
| SL-5044 |  | miss; fixed file: ok | — | — | — | — |
| SL-5045 |  | miss; fixed file: ok | — | — | — | — |
| SL-5046 |  | miss; fixed file: ok | — | — | — | — |
| SL-5047 |  | miss; fixed file: ok | — | — | — | — |
| SL-5048 |  | miss; fixed file: ok | — | — | — | — |
| SL-5049 |  | miss; fixed file: ok | — | — | — | — |
| SL-5050 |  | miss; fixed file: ok | — | — | — | — |
| SL-5051 |  | miss; fixed file: ok | — | — | — | — |
| SL-5052 |  | miss; fixed file: ok | — | — | — | — |
| SL-5053 |  | miss; fixed file: ok | — | — | — | — |
| SL-5054 |  | miss; fixed file: ok | — | — | — | — |
| SL-5055 |  | miss; fixed file: ok | — | — | — | — |
| SL-5056 |  | miss; fixed file: ok | — | — | — | — |
| SL-5057 |  | miss; fixed file: ok | — | — | — | — |
| SL-5058 |  | miss; fixed file: ok | — | — | — | — |
| SL-5059 |  | miss; fixed file: ok | — | — | — | — |
| SL-5060 |  | miss; fixed file: ok | — | — | — | — |
| SL-5061 |  | miss; fixed file: ok | — | — | — | — |
| SL-5062 |  | miss; fixed file: ok | — | — | — | — |
| SL-5063 |  | miss; fixed file: ok | — | — | — | — |
| SL-5064 |  | miss; fixed file: ok | — | — | — | — |
| SL-5065 |  | miss; fixed file: ok | — | — | — | — |
| SL-5066 |  | miss; fixed file: ok | — | — | — | — |
| SL-5067 |  | miss; fixed file: ok | — | — | — | — |
| SL-5068 |  | miss; fixed file: ok | — | — | — | — |
| SL-5069 |  | miss; fixed file: ok | — | — | — | — |
| SL-5070 |  | miss; fixed file: ok | — | — | — | — |
| SL-5071 |  | miss; fixed file: ok | — | — | — | — |
| SL-5072 |  | miss; fixed file: ok | — | — | — | — |
| SL-5073 |  | miss; fixed file: ok | — | — | — | — |
| SL-5074 |  | miss; fixed file: ok | — | — | — | — |
| SL-5075 |  | miss; fixed file: ok | — | — | — | — |
| SL-5076 |  | miss; fixed file: ok | — | — | — | — |
| SL-5077 |  | miss; fixed file: ok | — | — | — | — |
| SL-5078 |  | miss; fixed file: ok | — | — | — | — |
| SL-5079 |  | miss; fixed file: ok | — | — | — | — |
| SL-5080 |  | miss; fixed file: ok | — | — | — | — |
| SL-5081 |  | miss; fixed file: ok | — | — | — | — |
| SL-5082 |  | miss; fixed file: ok | — | — | — | — |
| SL-5083 |  | miss; fixed file: ok | — | — | — | — |
| SL-5084 | yes | ok | — | — | — | — |
| SL-5085 | yes | ok | — | — | — | — |
| SL-5086 | yes | ok | — | — | — | — |
| SL-5087 | yes | ok | — | — | — | — |
| SL-5088 | yes | ok | — | — | — | — |
| SL-5089 | yes | ok | — | — | — | — |
| SL-5090 | yes | ok | — | — | — | — |
| SL-5091 | yes | ok | — | — | — | — |
| SL-5092 | yes | ok | — | — | — | — |
| SL-5093 | yes | ok | — | — | — | — |
| SL-5094 | yes | ok | — | — | — | — |
| SL-5500 |  | miss; fixed file: ok | — | — | — | — |
| SL-5501 |  | miss; fixed file: ok | — | — | — | — |
| SL-5502 |  | miss; fixed file: ok | — | — | — | — |
| SL-5503 |  | miss; fixed file: ok | — | — | — | — |
| SL-5504 |  | miss; fixed file: ok | — | — | — | — |
| SL-5505 |  | miss; fixed file: ok | — | — | — | — |
| SL-5506 |  | miss; fixed file: ok | — | — | — | — |
| SL-5507 |  | miss; fixed file: ok | — | — | — | — |
| SL-5508 |  | miss; fixed file: ok | — | — | — | — |
| SL-5509 |  | miss; fixed file: ok | — | — | — | — |
| SL-5510 |  | miss; fixed file: ok | — | — | — | — |
| SL-5511 |  | miss; fixed file: ok | — | — | — | — |
| SL-5512 |  | miss; fixed file: ok | — | — | — | — |
| SL-5513 |  | miss; fixed file: ok | — | — | — | — |
| SL-5514 |  | miss; fixed file: ok | — | — | — | — |
| SL-5515 |  | miss; fixed file: ok | — | — | — | — |
| SL-5516 |  | miss; fixed file: ok | — | — | — | — |
| SL-5517 |  | miss; fixed file: ok | — | — | — | — |
| SL-5518 |  | miss; fixed file: ok | — | — | — | — |
| SL-5519 |  | miss; fixed file: ok | — | — | — | — |
| SL-5520 |  | miss; fixed file: ok | — | — | — | — |
| SL-5521 |  | miss; fixed file: ok | — | — | — | — |
| SL-5522 |  | miss; fixed file: ok | — | — | — | — |
| SL-5523 |  | miss; fixed file: ok | — | — | — | — |
| SL-5524 |  | miss; fixed file: ok | — | — | — | — |
| SL-5525 |  | miss; fixed file: ok | — | — | — | — |
| SL-5526 |  | miss; fixed file: ok | — | — | — | — |
| SL-5527 | yes | ok | — | — | — | — |
| SL-5528 | yes | ok | — | — | — | — |
| SL-5529 | yes | ok | — | — | — | — |
| SL-5530 | yes | ok | — | — | — | — |
| SL-5531 | yes | ok | — | — | — | — |
| SL-5532 | yes | ok | — | — | — | — |
| SL-5533 | yes | ok | — | — | — | — |
| SL-5534 |  | miss; fixed file: ok | — | — | — | — |
| SL-5535 |  | miss; fixed file: ok | — | — | — | — |
| SL-5536 |  | miss; fixed file: ok | — | — | — | — |
| SL-5537 |  | miss; fixed file: ok | — | — | — | — |
| SL-5538 |  | miss; fixed file: ok | — | — | — | — |
| SL-5539 |  | miss; fixed file: ok | — | — | — | — |
| SL-5540 |  | miss; fixed file: ok | — | — | — | — |
| SL-5541 |  | miss; fixed file: ok | — | — | — | — |
| SL-5542 |  | miss; fixed file: ok | — | — | — | — |
| SL-5543 |  | miss; fixed file: ok | — | — | — | — |
| SL-5544 |  | miss; fixed file: ok | — | — | — | — |
| SL-5545 |  | miss; fixed file: ok | — | — | — | — |
| SL-5546 |  | miss; fixed file: ok | — | — | — | — |
| SL-5547 |  | miss; fixed file: ok | — | — | — | — |
| SL-5548 |  | miss; fixed file: ok | — | — | — | — |
| SL-5549 |  | miss; fixed file: ok | — | — | — | — |
| SL-5550 |  | miss; fixed file: ok | — | — | — | — |
| SL-5551 |  | miss; fixed file: ok | — | — | — | — |
| SL-5552 |  | miss; fixed file: ok | — | — | — | — |
| SL-5553 |  | miss; fixed file: ok | — | — | — | — |
| SL-5554 |  | miss; fixed file: ok | — | — | — | — |
| SL-5555 |  | miss; fixed file: ok | — | — | — | — |
| SL-5556 |  | miss; fixed file: ok | — | — | — | — |
| SL-5557 |  | miss; fixed file: ok | — | — | — | — |
| SL-5558 | yes | ok | — | — | — | — |
| SL-5559 | yes | ok | — | — | — | — |
| SL-5560 | yes | ok | — | — | — | — |
| SL-6000 |  | miss; fixed file: ok | — | — | — | — |
| SL-6001 |  | miss; fixed file: ok | — | — | — | — |
| SL-6002 |  | miss; fixed file: ok | — | — | — | — |
| SL-6003 |  | miss; fixed file: ok | — | — | — | — |
| SL-6004 |  | miss; fixed file: ok | — | — | — | — |
| SL-6005 |  | miss; fixed file: ok | — | — | — | — |
| SL-6006 |  | miss; fixed file: ok | — | — | — | — |
| SL-6007 |  | miss; fixed file: ok | — | — | — | — |
| SL-6008 |  | miss; fixed file: ok | — | — | — | — |
| SL-6009 |  | miss; fixed file: ok | — | — | — | — |
| SL-6010 |  | miss; fixed file: ok | — | — | — | — |
| SL-6011 |  | miss; fixed file: ok | — | — | — | — |
| SL-6012 |  | miss; fixed file: ok | — | — | — | — |
| SL-6013 |  | miss; fixed file: ok | — | — | — | — |
| SL-6014 |  | miss; fixed file: ok | — | — | — | — |
| SL-6015 |  | miss; fixed file: ok | — | — | — | — |
| SL-6016 |  | miss; fixed file: ok | — | — | — | — |
| SL-6017 |  | miss; fixed file: ok | — | — | — | — |
| SL-6018 |  | miss; fixed file: ok | — | — | — | — |
| SL-6019 |  | miss; fixed file: ok | — | — | — | — |
| SL-6020 |  | miss; fixed file: ok | — | — | — | — |
| SL-6021 |  | miss; fixed file: ok | — | — | — | — |
| SL-6022 |  | miss; fixed file: ok | — | — | — | — |
| SL-6023 |  | miss; fixed file: ok | — | — | — | — |
| SL-6024 |  | miss; fixed file: ok | — | — | — | — |
| SL-6025 |  | miss; fixed file: ok | — | — | — | — |
| SL-6026 |  | miss; fixed file: ok | — | — | — | — |
| SL-6027 | yes | ok | — | — | — | — |
| SL-6028 | yes | ok | — | — | — | — |
| SL-6029 | yes | ok | — | — | — | — |
| SL-6030 | yes | ok | — | — | — | — |
| SL-6500 |  | miss | — | — | — | — |
| SL-6501 |  | miss | — | — | — | — |
| SL-6502 |  | miss | — | — | — | — |
| SL-6503 |  | miss | — | — | — | — |
| SL-6504 | yes | ok | — | — | — | — |
| SL-6505 |  | hit | ML-KEM | — | yes | — |
| SL-6506 | yes | ok | — | — | — | — |
| SL-6507 |  | hit | ML-KEM | — | yes | — |
| SL-6508 | yes | ok | — | — | — | — |
| SL-6509 |  | hit | ML-KEM | — | yes | — |
| SL-6510 |  | hit | ML-KEM | — | yes | — |
| SL-6511 |  | hit | ML-KEM | — | yes | — |
| SL-6512 |  | miss | — | — | — | — |
| SL-6513 |  | hit | ML-KEM | — | yes | — |
| SL-6514 |  | hit | ML-KEM | — | yes | — |
| SL-6515 |  | hit | ML-DSA | — | yes | — |
| SL-6516 |  | hit | ML-DSA | — | yes | — |
| SL-6517 |  | hit | ML-KEM | — | yes | — |
| SL-6518 | yes | ok | — | — | — | — |
| SL-6519 |  | hit | ML-KEM | — | yes | — |
| SL-6520 |  | hit | ML-DSA | — | yes | — |
| SL-6521 |  | hit | ML-KEM | — | yes | — |
| SL-6522 |  | hit | ML-KEM | — | yes | — |
| SL-6523 |  | miss | — | — | — | — |
| SL-6524 |  | miss | — | — | — | — |
| SL-6525 |  | miss | — | — | — | — |
| SL-6526 |  | miss | — | — | — | — |
| SL-6527 | yes | ok | — | — | — | — |
| SL-7000 |  | miss | — | — | — | — |
| SL-7001 |  | miss | — | — | — | — |
| SL-7002 |  | miss | — | — | — | — |
| SL-7003 |  | miss | — | — | — | — |
| SL-7004 |  | miss | — | — | — | — |
| SL-7005 |  | miss | — | — | — | — |
| SL-7006 |  | miss | — | — | — | — |
| SL-7007 |  | miss | — | — | — | — |
| SL-7008 |  | miss | — | — | — | — |
| SL-7009 |  | miss | — | — | — | — |
| SL-7010 |  | miss | — | — | — | — |
| SL-7011 |  | miss | — | — | — | — |
| SL-7012 |  | hit | ECDSA | — | yes | no |
| SL-7013 |  | hit | ECDSA | — | yes | no |
| SL-7014 |  | hit | ECDSA | — | yes | no |
| SL-7015 |  | hit | ECDSA | — | yes | no |
| SL-7016 |  | hit | ECDSA | — | yes | no |
| SL-7017 |  | hit | ECDSA | — | yes | no |
| SL-7018 |  | miss | — | — | — | — |
| SL-7019 |  | miss | — | — | — | — |
| SL-7020 |  | hit | RSA | — | no | no |
| SL-7021 |  | hit | RSA | — | no | — |
| SL-7022 |  | hit | ML-DSA | — | yes | — |
| SL-7023 |  | miss | — | — | — | — |
| SL-7024 |  | miss | — | — | — | — |
| SL-7025 |  | miss | — | — | — | — |
| SL-7026 |  | miss | — | — | — | — |
| SL-7027 | yes | ok | — | — | — | — |
| SL-7028 | yes | ok | — | — | — | — |
| SL-7029 | yes | ok | — | — | — | — |
| SL-7030 | yes | ok | — | — | — | — |
| SL-7201 |  | miss | — | — | — | — |
| SL-7202 |  | miss | — | — | — | — |
| SL-7203 |  | miss | — | — | — | — |
| SL-7204 |  | miss | — | — | — | — |
| SL-7205 | yes | ok | — | — | — | — |
| SL-7206 |  | miss | — | — | — | — |
| SL-7207 |  | miss | — | — | — | — |
| SL-7208 |  | miss | — | — | — | — |
| SL-7209 |  | miss | — | — | — | — |
| SL-7210 |  | miss | — | — | — | — |
| SL-7211 |  | miss | — | — | — | — |
| SL-7212 |  | miss | — | — | — | — |
| SL-7213 |  | miss | — | — | — | — |
| SL-7214 |  | miss | — | — | — | — |
| SL-7215 |  | hit | RSA | — | no | — |
| SL-7216 |  | hit | EdDSA | — | yes | — |
| SL-7217 |  | hit | ECDSA | — | yes | no |
| SL-7218 |  | hit | RSA | — | no | no |
| SL-7219 |  | hit | EC, ECDH | — | yes | yes |
| SL-7220 |  | hit | ECDH, X25519 | — | yes | — |
| SL-7221 |  | hit | EC, ECDSA | — | yes | no |
| SL-7222 |  | hit | RSA | — | no | — |
| SL-7223 |  | hit | EC, ECDH | — | yes | yes |
| SL-7224 |  | hit | ECDSA | — | yes | — |
| SL-7225 |  | miss | — | — | — | — |
| SL-7226 |  | parent_only | EC | — | — | — |
| SL-7227 |  | hit | ML-DSA | — | yes | — |
| SL-7228 |  | miss | — | — | — | — |
| SL-7229 |  | miss | — | — | — | — |
| SL-7230 |  | miss | — | — | — | — |
| SL-7231 |  | miss | — | — | — | — |
| SL-7232 |  | hit | ECDSA | — | yes | no |
| SL-7233 |  | hit | RSA | — | no | — |
| SL-7234 |  | miss | — | — | — | — |
| SL-7235 |  | miss | — | — | — | — |
| SL-7236 |  | miss | — | — | — | — |
| SL-7237 |  | miss | — | — | — | — |
| SL-7238 |  | miss | — | — | — | — |
| SL-7239 |  | miss | — | — | — | — |
| SL-7240 | yes | ok | — | — | — | — |
| SL-7241 |  | miss | — | — | — | — |
| SL-7242 |  | miss | — | — | — | — |
| SL-7243 |  | miss | — | — | — | — |
| SL-7244 |  | miss | — | — | — | — |
| SL-7245 |  | miss | — | — | — | — |
| SL-7246 |  | miss | — | — | — | — |
| SL-7247 |  | hit | ECDH, X25519 | — | yes | — |
| SL-7248 |  | hit | ECDSA | — | yes | — |
| SL-7249 |  | hit | RSA | — | no | — |
| SL-7250 | yes | false_alarm | ML-KEM | — | — | — |
| SL-7251 | yes | ok | — | — | — | — |
| SL-7252 | yes | ok | — | — | — | — |
| SL-7253 | yes | false_alarm | ML-KEM | — | — | — |
| SL-7254 | yes | false_alarm | ML-DSA | — | — | — |
| SL-7255 | yes | ok | — | — | — | — |
| SL-7256 | yes | ok | — | — | — | — |
| SL-7257 | yes | false_alarm | ML-DSA | — | — | — |
| SL-7258 |  | miss | — | — | — | — |
| SL-7259 |  | miss | — | — | — | — |
| SL-7260 |  | miss | — | — | — | — |
| SL-7261 |  | miss | — | — | — | — |
| SL-7262 |  | miss | — | — | — | — |
| SL-7263 |  | miss | — | — | — | — |
| SL-7264 |  | miss | — | — | — | — |
| SL-7265 |  | miss | — | — | — | — |
| SL-7266 |  | miss | — | — | — | — |
| SL-7267 |  | miss | — | — | — | — |
| SL-7268 |  | miss | — | — | — | — |
| SL-7269 |  | miss | — | — | — | — |
| SL-7270 |  | miss | — | — | — | — |
| SL-7271 |  | miss | — | — | — | — |
