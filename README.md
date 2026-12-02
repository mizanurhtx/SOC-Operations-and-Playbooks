# SOC Operations and Incident Response Playbooks

[![CI](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/actions/workflows/ci.yml/badge.svg)](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/actions/workflows/ci.yml)

A professional collection of practical SOC operational procedures and incident
response playbooks — built to be used, not just read.

**Owner:** Mizanur Rahman · **Version:** 1.0 · **Last reviewed:** 2026-12-01
**Status:** Documentation only — reviewed, not tested in a production incident.

## 1. Project Overview

This repository contains twelve detailed incident response playbooks covering the
incident classes a Tier 1–3 SOC analyst most commonly faces, plus the templates,
matrices, and synthetic cases needed to run them. Every playbook follows the same
24-section structure, maps to MITRE ATT&CK Enterprise, and aligns to
NIST SP 800-61 Rev. 3 and the NIST Cybersecurity Framework 2.0.

## 2. Problem Statement

SOC teams fail incidents in predictable ways: alerts are triaged inconsistently,
analysts do not know what they may do without approval, evidence is destroyed by
well-meaning containment, and lessons are never recorded. This repository addresses
that by giving analysts a single, consistent procedure per incident class — with
the authorisation boundary written into every playbook.

## 3. Objectives

- Give a Tier 1 analyst a complete triage-to-closure procedure for 12 incident classes.
- Distinguish actions an analyst may take independently from actions requiring approval.
- Make severity, escalation, and communication decisions explicit and repeatable.
- Preserve evidence and chain of custody from the first step, not as an afterthought.
- Provide realistic synthetic cases so the playbooks can be exercised in training.

## 4. Key Features

- **12 playbooks**, each with all 24 required sections (objective, scope, MITRE
  mapping, triage, investigation, evidence, IOCs, false positives, decision tree,
  containment, eradication, recovery, escalation, communications, preservation,
  lessons learned, recommendations, references).
- **Decision trees** in Mermaid for every playbook.
- **Severity matrix** (`severity-matrix.md`) and **escalation matrix** (`escalation-matrix.md`).
- **5 templates:** incident ticket, investigation checklist, evidence collection,
  incident timeline, executive incident report.
- **3 synthetic sample cases** with full timelines (`cases/`).
- **Incident response workflow diagram** (`diagrams/incident-response-workflow.md`).

## 5. Technical Architecture

```mermaid
flowchart TD
    A[Alert: SIEM / EDR / gateway / IdP / user report] --> B[Triage: playbook section 10]
    B --> C{Severity?}
    C -->|SEV-4/3| D[Analyst investigates]
    C -->|SEV-2| E[SOC lead notified]
    C -->|SEV-1| F[Incident commander + CISO]
    D --> G[Investigate: sections 11-14]
    E --> G
    F --> G
    G --> H[Contain: section 16]
    H --> I[Eradicate: section 17]
    I --> J[Recover: section 18]
    J --> K[Lessons learned: sections 22-23]
    K --> L[Update detection / playbook]
```

![Alert-to-closure workflow](docs/images/workflow.png)

*The same diagram rendered as an image, for readers whose viewer does not
render Mermaid. The Mermaid source above is the source of truth.*

No software is required to use the playbooks. They are Markdown procedures designed
to sit alongside whatever SIEM, EDR, email gateway, and identity provider the SOC
actually runs. Tool names in the playbooks (for example Proofpoint, CrowdStrike
Falcon, Cisco Umbrella) are examples of the *class* of tool, not a requirement.

## 6. Technology Stack

| Area | Technology |
|---|---|
| Documentation | Markdown, Mermaid |
| Frameworks | NIST CSF 2.0, NIST SP 800-61 Rev. 3, MITRE ATT&CK Enterprise, CIS Controls v8.1 |
| Validation | Markdown lint + playbook structure check (GitHub Actions), local checker (`tools/playbook_check.py`) + pytest, manual review |
| Version control | Git / GitHub |

## 7. Repository Structure

```text
SOC-Operations-and-Playbooks/
├── README.md
├── LICENSE
├── SECURITY.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SOURCES.md
├── TESTING.md
├── severity-matrix.md
├── escalation-matrix.md
├── playbooks/
│   ├── 01-phishing-email-investigation.md
│   ├── 02-business-email-compromise.md
│   ├── 03-malware-detection-and-endpoint-containment.md
│   ├── 04-ransomware-incident-response.md
│   ├── 05-suspicious-powershell-execution.md
│   ├── 06-brute-force-authentication-attempts.md
│   ├── 07-account-compromise.md
│   ├── 08-privilege-escalation.md
│   ├── 09-suspicious-outbound-network-traffic.md
│   ├── 10-critical-exploited-vulnerability.md
│   ├── 11-suspicious-dns-activity.md
│   └── 12-potential-data-exfiltration.md
├── templates/
│   ├── incident-ticket.md
│   ├── investigation-checklist.md
│   ├── evidence-collection.md
│   ├── incident-timeline.md
│   └── executive-incident-report.md
├── cases/
│   ├── case-01-phishing-credential-harvest.md
│   ├── case-02-ransomware-simulation.md
│   └── case-03-business-email-compromise.md
├── diagrams/
│   └── incident-response-workflow.md
├── docs/
│   └── images/
│       ├── workflow.png       # §5 workflow diagram, rendered from Mermaid
│       ├── decision-tree.png  # Playbook 01 decision tree, rendered from Mermaid
│       └── tests.png          # playbook_check.py + pytest output (real run)
├── tools/
│   ├── playbook_check.py
│   └── check_structure.py
├── tests/
│   └── test_playbook_check.py
├── requirements-dev.txt
└── .github/workflows/
    ├── ci.yml
    └── markdown-lint.yml
```

## 8. Installation Instructions

There is nothing to install. Clone the repository and open the Markdown files in
any Markdown reader or editor:

```powershell
git clone https://github.com/mizanurhtx/SOC-Operations-and-Playbooks.git
```

On Windows, VS Code with a Mermaid preview extension renders the decision-tree
diagrams; on the GitHub web UI, Mermaid renders natively.

## 9. Configuration Instructions

Adapt before operational use:

1. Replace the generic escalation contacts in `escalation-matrix.md` with real
   names, roles, and contact methods.
2. Adjust the severity thresholds (e.g. failed-login counts) to your SIEM's alert
   volumes.
3. Map the detection sources in each playbook's section 9 to your actual tools
   (SIEM, EDR, email gateway, IdP).
4. Confirm the authorisation rules in each playbook's section 16 with your SOC
   lead — they are the most important thing to get right.

## 10. Usage Examples

**A user reports a phishing email.** Open `playbooks/01-phishing-email-investigation.md`,
work through triage (section 10): confirm delivery scope, check clicks, classify
severity. If credentials were submitted, follow the containment steps and open
`playbooks/07-account-compromise.md` in parallel.

**A ransomware alert fires.** Open `playbooks/04-ransomware-incident-response.md`,
declare SEV-1 immediately, and follow the decision tree — do not wait for full
scoping before isolating hosts and calling the incident commander.

**Training.** Run one of the cases in `cases/` as a tabletop exercise: give the
team the initial alert and timeline, and have them work the matching playbook.

## 11. Screenshots or Diagrams

Diagrams are Mermaid flowcharts embedded in the playbooks and in
`diagrams/incident-response-workflow.md`. They render on GitHub, and the two
below are also saved as images in `docs/images/` for viewers that do not
render Mermaid. There are no screenshots of a SOC console: a screenshot
would show either a real environment (which must not be published) or a
fabricated one (which must not be presented as real). The synthetic cases
are text timelines, not screenshots. The test output below is a real run,
captured 2026-12-01.

### Alert-to-closure workflow (§5)

![Alert-to-closure workflow](docs/images/workflow.png)

### Playbook 01 decision tree — phishing email investigation

![Phishing investigation decision tree](docs/images/decision-tree.png)

*Rendered verbatim from the Mermaid decision tree in
`playbooks/01-phishing-email-investigation.md` §15. Every playbook has the
same style of decision tree; this one is shown as the example.*

### Validation output (real run)

![playbook_check.py 12/12 and pytest 7 passed](docs/images/tests.png)

*`python tools/playbook_check.py` (12/12 playbooks passed) and
`python -m pytest tests/ -q` (7 passed), run 2026-12-01.*

### Incident lifecycle (NIST SP 800-61 Rev. 3)

```mermaid
flowchart TD
    A[Preparation<br/>Playbooks, contacts, baselines] --> B[Detection & Analysis<br/>Triage §10, severity §7]
    B --> C{Confirmed incident?}
    C -->|No| D[False positive: record evidence §14, close, tune detection]
    C -->|Yes| E[Containment §16<br/>Within authorisation — see escalation-matrix.md]
    E --> F[Eradication §17<br/>Remove cause and persistence]
    F --> G[Recovery §18<br/>Restore from clean sources, verify]
    G --> H[Post-incident §22-23<br/>Lessons learned, playbook & detection updates]
    H --> A
```

The full workflow, the analyst's alert-to-closure view, and the human
approval points are in `diagrams/incident-response-workflow.md`.

## 12. Testing Instructions

See [TESTING.md](TESTING.md). In short: playbooks are **documentation only**.
What was checked is structural validation (all 24 sections present in all 12
playbooks, Mermaid fences balanced, MITRE IDs verified against ATT&CK, no
placeholder text) plus a content review against the cited sources. They have
**not** been exercised in a live incident or a production SOC.

The section check is now automated — `tools/playbook_check.py` (standard
library only) verifies every playbook has all 24 required sections, and
`tests/test_playbook_check.py` covers it with pytest:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python tools/playbook_check.py
.venv/bin/python -m pytest tests/ -q
```

Last run (2026-12-01): `12/12 playbooks passed`, pytest `7 passed`.

**Continuous Integration.** Every push and pull request runs
`.github/workflows/ci.yml`: `tools/check_structure.py` verifies all 12
playbooks still have the 24 required sections, in order. A separate
`markdown-lint.yml` workflow lints the Markdown and fails on placeholder
text (to-do markers, filler text). Run the structure check locally with:

```bash
python tools/check_structure.py
```

## 13. Security Considerations

- All case data, accounts, hosts, IPs, domains, and indicators are synthetic
  (example.com / example.org, RFC 5737 documentation IPs, fictional people).
- No real credentials, tenant IDs, or employer information appear anywhere.
- Evidence-preservation guidance in every playbook assumes a designated,
  access-controlled evidence store; it does not create one.
- Playbooks never instruct an analyst to run a suspicious file, visit a
  malicious URL on a production host, or pay a ransom.

## 14. Known Limitations

- Playbooks are generic: they reference tool *classes* (SIEM, EDR, email gateway)
  and must be adapted to a specific SOC's tooling and authorisation model.
- Detection thresholds (e.g. failed-login counts) are starting points, not tuned
  values — they need baselining against real alert volumes.
- The playbooks assume an organisation with a SOC lead, an incident commander
  role, and an identity administrator. A one-person team should merge those roles
  explicitly rather than assume them.
- No playbook has been validated in a live incident (see TESTING.md).

## 15. Future Development Roadmap

- [ ] Tabletop-exercise facilitator guides for each of the 3 synthetic cases.
- [ ] Playbook 13: insider-threat investigation.
- [ ] Playbook 14: cloud-specific incident response (ties to the Azure Cloud Security Lab repo).
- [ ] Cross-references from each playbook to the matching Sigma detection in
      the SIEM Detection Engineering repo (published 2026-12-01).
- [ ] Annual review cycle: re-verify MITRE mappings and source links.

## 16. References

- NIST SP 800-61 Rev. 3, *Incident Handling Guide*
- NIST Cybersecurity Framework (CSF) 2.0
- MITRE ATT&CK Enterprise
- CIS Critical Security Controls v8.1
- CISA incident response guidance and KEV catalog

Full citations with URLs, sections, and verification dates: [SOURCES.md](SOURCES.md).

## 17. License Information

MIT — see [LICENSE](LICENSE).

## 18. Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions must cite an authoritative
source for any technical claim and must not introduce real data or invented results.

## Run it — playbook checker

`tools/playbook_check.py` checks every playbook in `playbooks/` for the 24
required sections (the exact heading list is in the script, derived from the
playbooks themselves). It needs nothing but Python 3.8+.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python tools/playbook_check.py
```

Real output from this repository (2026-12-01):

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

Exit code 0 when all pass, 1 when any file is missing, mis-titled, or
duplicates a section — for example, checking a single broken file:

```bash
.venv/bin/python tools/playbook_check.py playbooks/04-ransomware-incident-response.md
```

To run the checker's own tests:

```bash
.venv/bin/python -m pytest tests/ -q
# 7 passed
```
