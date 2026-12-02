# Ransomware Incident Response

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Ransomware Incident Response

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Respond to a suspected or confirmed ransomware event: stop encryption, preserve evidence, assess impact, and restore operations from clean backups without paying a ransom by default.

## 5. Scope

In scope: ransomware or wiper-like mass-encryption events on endpoints or servers, including pre-ransomware activity (credential theft, disabling of defences, backup deletion). Out of scope: single-host malware with no encryption (see Playbook 03).

## 6. Incident Description

Hosts show mass file encryption, ransom notes, renamed file extensions, disabled endpoint protection, or deleted backups — or EDR reports ransomware-like behaviour (rapid mass file modification).

## 7. Severity Classification

| SEV-1 (Critical) | Any confirmed ransomware encryption on any production host, or ransomware on a server / shared drive. |
| SEV-2 (High) | Pre-ransomware activity confirmed (defence disabling, backup deletion, staging) with no encryption yet. |
| SEV-3 (Medium) | Ransomware blocked by EDR before encryption. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1486 | Data Encrypted for Impact |
| T1490 | Inhibit System Recovery |
| T1562.001 | Impair Defenses: Disable or Modify Tools |
| T1078 | Valid Accounts |
| T1027 | Obfuscated Files or Information |
| T1048 | Exfiltration Over Alternative Protocol |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- EDR ransomware / mass-encryption behaviour alert
- User or service-desk report of inaccessible files or a ransom note
- Backup job failures or backup deletion alerts
- SIEM alert for mass file renames, shadow-copy deletion (vssadmin), or defence tampering
- Threat-intelligence report naming the organisation or its sector

## 10. Initial Alert Triage

1. Confirm encryption: check for ransom notes, renamed extensions, and inaccessible files on the reported host(s).
2. Identify how many hosts / shares are affected and whether the event is still spreading.
3. Declare SEV-1 and invoke the incident commander immediately — do not wait for full scoping.
4. Preserve evidence before wiping any host.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Identify patient zero and the initial-access vector (phishing, exposed service, valid account).
2. Reconstruct the intrusion timeline: access, privilege escalation, lateral movement, defence disabling, backup targeting, encryption.
3. Determine the ransomware family from the note, extensions, and known IOCs (do not run the sample).
4. Determine whether data was exfiltrated before encryption (double extortion) from network and DLP logs.
5. Assess backup integrity: which backups are intact, offline, or immutable.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- Ransom note(s) — text copy, not the original file on a live host
- EDR timeline and process tree for affected hosts
- Memory and disk images of patient zero and a representative encrypted host
- Backup system logs showing deletion or tampering attempts
- Network logs for exfiltration assessment
- Chain-of-custody log for all evidence

## 13. Indicators of Compromise

- Ransomware file extensions and note filenames
- Ransomware binary hashes
- C2 / leak-site domains and IPs
- Attacker email / chat addresses in the ransom note
- Tools used (e.g. PsExec, Cobalt Strike beacons — confirm from telemetry, do not assume)

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- A legitimate bulk-encryption or backup job encrypting many files at once
- A user encrypting their own files with a personal encryption tool
- An EDR test / simulation running with authorisation

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Ransomware suspected] --> B[Declare SEV-1, call incident commander]
    B --> C[Isolate affected hosts + segment network]
    C --> D{Encryption still spreading?}
    D -->|Yes| E[Isolate wider: disable affected accounts, block C2]
    D -->|No| F[Preserve evidence, scope impact]
    F --> G{Data exfiltrated?}
    G -->|Yes| H[Legal + breach assessment]
    G -->|No| I[Assess clean backups]
    I --> J[Rebuild hosts from known-good media]
    J --> K[Restore, verify, monitor, lessons learned]
```

## 16. Containment Procedure

- Isolate every affected host via EDR and, with incident-commander approval, segment the network around them — do this before scoping is finished.
- Disable exposed remote-access paths the ransomware may have used (VPN, RDP) until the entry point is known.
- Preserve the ransom note and one encrypted sample for evidence; do not delete them during cleanup.
- Do not pay a ransom and do not contact the attacker without executive leadership and legal counsel approval.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove attacker persistence and any remaining ransomware binaries from affected hosts.
- Remove attacker-created accounts and reset all credentials that may have been exposed, including service accounts.
- Confirm the initial-access vector is closed (patch, disable exposed service, reset phished credentials).

## 18. Recovery Procedure

- Rebuild affected hosts from known-good images; do not decrypt in place.
- Restore data only from backups verified clean and not accessible to the attacker during the incident.
- Verify restored systems with EDR scans and integrity checks before returning to production.
- Monitor for re-infection for at least 14 days.

## 19. Escalation Requirements

SEV-1 by definition. Incident commander, CISO, executive leadership, legal counsel, and (where required) regulators and law enforcement are notified per the incident-response plan. Any ransom-payment discussion is an executive/legal decision only.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Internal updates go through the incident commander on a fixed cadence. External statements go through legal / communications only. Never confirm or deny a ransom payment publicly. Notify affected customers / regulators only on legal advice.

## 21. Evidence Preservation

- Preserve evidence before containment actions that destroy it where practical (capture memory / disk image / logs first when safe to do so).
- Record file hashes (SHA-256) of all evidence collected and store them in the incident ticket.
- Store evidence in the designated, access-controlled evidence store; restrict access to the incident-response team.
- Maintain a chain-of-custody log: who collected what, when, from where, and where it is stored.
- Do not alter original evidence. Work from copies.
- Retain evidence per the organisation's retention policy and any legal-hold instruction.
- If law enforcement or legal counsel is involved, follow their instructions before any deletion.

## 22. Lessons Learned

Hold a lessons-learned review within 5 business days of closure. Record:

- What was detected, how quickly, and what was missed.
- Which controls worked and which failed or were absent.
- What slowed the investigation (access, tooling, data gaps).
- What to change: detection, process, training, or configuration.
- Owner and due date for every action item.

## 23. Post-Incident Recommendations

- Test a backup restore for the affected service, end to end, and record how long it actually takes.
- Review network segmentation: the ransomware should not have been able to reach the file server from a workstation.
- Update the relevant detection rule or alert threshold based on findings.
- Close identified control gaps and verify the fix.
- Add confirmed IOCs to blocklists / watchlists where appropriate.
- Brief affected teams; run targeted user awareness where user action was a factor.
- Update this playbook if any step proved wrong, missing, or unclear.

## 24. References

- NIST SP 800-61 Rev. 3, *Incident Handling Guide* — NIST CSRC. <https://csrc.nist.gov/pubs/sp/800/61/r3/final>
- NIST Cybersecurity Framework (CSF) 2.0 — NIST. <https://www.nist.gov/cyberframework>
- MITRE ATT&CK Enterprise — <https://attack.mitre.org/>
- CIS Critical Security Controls v8.1 — Center for Internet Security. <https://www.cisecurity.org/controls>
- CISA — Incident Response guidance. <https://www.cisa.gov/topics/cybersecurity-best-practices>
