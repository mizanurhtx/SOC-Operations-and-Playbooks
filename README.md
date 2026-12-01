# SOC Operations and Incident Response Playbooks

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

No software is required to use the playbooks. They are Markdown procedures designed
to sit alongside whatever SIEM, EDR, email gateway, and identity provider the SOC
actually runs. Tool names in the playbooks (for example Proofpoint, CrowdStrike
Falcon, Cisco Umbrella) are examples of the *class* of tool, not a requirement.

## 6. Technology Stack

| Area | Technology |
|---|---|
| Documentation | Markdown, Mermaid |
| Frameworks | NIST CSF 2.0, NIST SP 800-61 Rev. 3, MITRE ATT&CK Enterprise, CIS Controls v8.1 |
| Validation | Markdown lint (GitHub Actions), manual review |
| Version control | Git / GitHub |

## 7. Repository Structure

```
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
└── .github/workflows/markdown-lint.yml
```

## 8. Installation Instructions

There is nothing to install. Clone the repository and open the Markdown files in
any Markdown reader or editor:

```powershell
git clone https://github.com/mizanurhtx/SOC-Operations-and-Playbooks.git
```

(Replace `mizanurhtx` with the real GitHub username once published. Until then,
the files are available locally in this workspace.)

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
`diagrams/incident-response-workflow.md`. They render on GitHub. There are no
screenshots: screenshots of a SOC console would show either a real environment
(which must not be published) or a fabricated one (which must not be presented
as real). The synthetic cases are text timelines, not screenshots.

## 12. Testing Instructions

See [TESTING.md](TESTING.md). In short: playbooks are **documentation only**.
What was checked is structural validation (all 24 sections present in all 12
playbooks, Mermaid fences balanced, MITRE IDs verified against ATT&CK, no
placeholder text) plus a content review against the cited sources. They have
**not** been exercised in a live incident or a production SOC.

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
- [ ] Playbook 14: cloud-specific incident response (ties to Project 5).
- [ ] Cross-references from each playbook to the matching Sigma detection in
      Project 2 (SIEM Detection Engineering) once that project is built.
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
