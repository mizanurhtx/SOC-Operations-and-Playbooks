# Security Policy

## Reporting a Vulnerability

If you find a security issue in this repository — for example, an accidentally
committed secret, an unsafe code example, or a misleading security claim —
please report it by opening a GitHub issue with the label `security`, or by
contacting the repository owner through GitHub. Do not publish exploit details
publicly before the issue has been addressed.

## Scope and Guarantees

- This portfolio is educational and demonstrative. It is **not** production
  security software and its procedures are **not** a guarantee of protection
  against any threat.
- All data in this portfolio is synthetic. No real credentials, tokens, tenant
  IDs, subscription IDs, personal data, or employer information are included.
- Example code is defensive in purpose. Nothing here is malware, an exploit,
  or a persistence mechanism, and nothing is intended for unauthorised use
  against any system.
- Playbooks and lab scenarios describe procedures to be adapted to the reader's
  own environment, tooling, and authorisation model before use.

## Repository Hygiene

- No secrets are committed. This repository has no configuration files that
  take secrets; the only code is the two Python checkers in `tools/`, which
  read Markdown files and take no credentials.
- Dependencies are pinned or constrained and reviewed with Dependabot where
  applicable.
- GitHub secret scanning and push protection are enabled on the published
  repository (verified 2026-12-01).
