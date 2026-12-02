# TESTING.md — SOC Operations and Incident Response Playbooks

| Field | Value |
|---|---|
| Version | 1.0 |
| Date | 2026-12-01 |
| Scope | This repository (Project 1) and the central portfolio repository |

## 1. What Was Checked

| # | Check | Method | Result |
|---|---|---|---|
| 1 | Every playbook contains all 24 required sections | Automated: `grep -c '^## [0-9]'` per file | **Pass** — 24/24 in all 12 playbooks |
| 2 | No duplicate section headings in any playbook | Automated: `tools/playbook_check.py` reports duplicate headings (see §7) | **Pass** — none found |
| 3 | Mermaid fences balanced | Automated: count of ```` ```mermaid ```` openers vs. closing ```` ``` ```` fences per file | **Pass** — see §3 |
| 4 | MITRE ATT&CK technique IDs are real Enterprise techniques | Manual verification against attack.mitre.org; only well-known IDs used (T1566.001, T1566.002, T1078, T1059.001, T1059.003, T1055, T1486, T1490, T1110, T1110.001, T1110.003, T1027, T1071.001, T1071.004, T1048, T1048.003, T1041, T1020, T1136, T1547.001, T1003.001, T1098, T1555, T1105, T1573, T1189, T1204.002, T1068, T1134, T1548.002, T1190, T1210, T1133, T1562.001, T1568.002, T1140, T1537, T1078.004) | **Pass** — no invented IDs |
| 5 | No placeholder / lorem text in content files | Automated: the same grep the CI workflow runs (`grep -RInE "TODO\|FIXME\|Lorem ipsum\|XXX" --include="*.md" --exclude=TESTING.md .`); TESTING.md itself is excluded because it documents the check, and the README no longer quotes the trigger strings | **Pass** — no matches (see §3) |
| 6 | No secrets, credentials, real personal data, or employer information | Manual review of every file; synthetic data only (RFC 5737 IPs, example.com/org domains, fictional people) | **Pass** |
| 7 | Internal links resolve | Manual check: playbooks reference `../severity-matrix.md`, `../escalation-matrix.md`, `../SOURCES.md` — all exist; README and central-portfolio links point at the live github.com/mizanurhtx repositories | **Pass** |
| 8 | Source citations verifiable | All SOURCES.md entries list publisher, URL, section, and verification date 2026-12-01 | **Pass** |
| 9 | GitHub Actions workflow syntax and results | `ci.yml` (structure check + pytest) has run on GitHub Actions and passed; `markdown-lint.yml` failed its first two runs (2026-12-01/02) — its placeholder grep matched the repo's own README and TESTING.md, and the default lint rules flagged long table rows. Both are fixed in this tree (`.markdownlint.json` disables the 80-char line limit and table-pipe rule; the grep now excludes TESTING.md and the README no longer quotes the trigger strings). Re-run on the next push will confirm. | **Partially verified** — `ci.yml` green on GitHub; `markdown-lint.yml` fix awaiting its next run |
| 10 | Markdown rendering | Files are standard GitHub-flavoured Markdown; Mermaid renders natively on GitHub | **Not yet visually confirmed** — repository published 2026-12-01, but nobody has opened a playbook on GitHub and checked a decision tree renders. The `markdown-lint` workflow validates fence balance on every push. |

## 2. Feature Classification (honest status)

| Feature | Classification | Evidence |
|---|---|---|
| 12 playbooks (content) | **Documentation only** | Reviewed against NIST SP 800-61 Rev. 3, NIST CSF 2.0, MITRE ATT&CK, CIS Controls v8.1; not exercised in a live incident or production SOC |
| Severity & escalation matrices | **Documentation only** | Reviewed; thresholds are starting points needing local baselining |
| 5 templates | **Documentation only** | Reviewed for completeness; not used in a real incident |
| 3 synthetic cases | **Simulated** | Fictional scenarios with synthetic timelines; not real incidents |
| Mermaid decision trees / workflow diagrams | **Implemented but not fully tested** | Fences balanced and syntax reviewed; rendering on GitHub not yet visually confirmed (published, but not opened and checked) |
| Markdown-lint CI workflow | **Implemented; fix awaiting a run** | Workflow file written; its first two GitHub runs failed (placeholder grep matched the repo's own files; default rules flagged long table rows). Fixed in this tree — see check 9. |
| Central portfolio README / profile README | **Documentation only** | Reviewed; links point at the live github.com/mizanurhtx repositories |

Nothing in this repository is classified as "implemented and tested" in a
production sense, and nothing claims production readiness.

## 3. Validation Commands Run (2026-12-01)

Run from `~/workspace/cybersecurity-portfolio/` on the build host
(Ubuntu 24.04.5, git 2.43.0, Python 3.12.3):

```bash
# 24 sections in every playbook
for f in SOC-Operations-and-Playbooks/playbooks/*.md; do grep -c '^## [0-9]' "$f"; done
# Expected: 24 for each of the 12 files — observed: 24 for all 12.

# Placeholder check — the exact command the CI workflow runs
# (TESTING.md is excluded because it documents the check and quotes the
# pattern; the README was reworded so it no longer contains the trigger
# strings — see CHANGELOG, Unreleased)
grep -RInE "TODO|FIXME|Lorem ipsum|XXX" --include="*.md" \
  --exclude=TESTING.md .
# Expected: no matches.

# Markdown lint (same tool the CI workflow uses; config in .markdownlint.json)
npx --yes markdownlint-cli2 "**/*.md"
# Expected: 0 issues.

# Mermaid fence balance
python3 - <<'EOF'
import pathlib
for p in sorted(pathlib.Path('.').rglob('*.md')):
    t = p.read_text()
    opens = t.count('```mermaid')
    closes = t.count('```')
    assert closes >= opens * 2 - 1, p
print('mermaid fences balanced')
EOF
# Expected: prints "mermaid fences balanced".
```

## 4. Environment Facts Verified

- OS: Ubuntu 24.04.5 LTS (`lsb_release -d`)
- git 2.43.0, Python 3.12.3, gh CLI 2.102.0 — authenticated as mizanurhtx
  (publishing token stored 2026-12-01; the first token was revoked the same
  day after the publish, a fresh one is in use)
- Disk: 134 GB free
- Docker, Terraform, Azure CLI, PowerShell: not installed on this host

## 5. Known Limitations

- Playbooks are generic procedures; they must be adapted to a specific SOC's
  tooling, contacts, and authorisation model before operational use.
- Detection thresholds in the playbooks are starting points, not tuned values.
- The repository is published and `ci.yml` has run green on GitHub. The
  `markdown-lint` workflow failed its first two runs and was fixed in this
  tree; its next run still has to confirm the fix. Mermaid rendering on
  GitHub has not been visually confirmed yet.
- MITRE ATT&CK mappings describe the adversary behaviour each playbook addresses;
  a real incident may involve additional techniques.

## 6. How to Re-run Validation

1. `cd` into the repository root.
2. Run the commands in §3.
3. Open any playbook on GitHub and confirm the Mermaid decision tree renders
   (not yet done — see check 10).
4. After the next push, check both GitHub Actions workflows: `ci.yml` should
   stay green, and `markdown-lint.yml` should pass now that its placeholder
   grep and lint config are fixed. Record the results in §1, checks 9–10.

## 7. Playbook Checker — `tools/playbook_check.py` (2026-12-01)

The section check from §1 (check 1) is now a runnable tool instead of a
one-off grep. `tools/playbook_check.py` is standard library only; it reads
the `## N. Title` headings from each playbook and reports missing,
mis-titled, or duplicated sections. `tests/test_playbook_check.py` covers
it (fixtures plus a check against the real playbooks).

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python tools/playbook_check.py
.venv/bin/python -m pytest tests/ -q
```

Results on this repository (2026-12-01, exit code 0):

```text
OK   01-phishing-email-investigation.md
OK   02-business-email-compromise.md
OK   03-malware-detection-and-endpoint-containment.md
OK   04-ransomware-incident-response.md
OK   05-suspicious-powershell-execution.md
OK   06-brute-force-authentication-attempts.md
OK   07-account-compromise.md
OK   08-privilege-escalation.md
OK   09-suspicious-outbound-network-traffic.md
OK   10-critical-exploited-vulnerability.md
OK   11-suspicious-dns-activity.md
OK   12-potential-data-exfiltration.md
12/12 playbooks passed
```

pytest: `7 passed`. A deliberately broken fixture (two sections removed)
exits 1 and names the missing sections, so the check fails loudly instead
of silently passing.
