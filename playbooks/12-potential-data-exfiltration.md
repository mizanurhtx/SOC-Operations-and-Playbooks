# Potential Data Exfiltration

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Potential Data Exfiltration

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Investigate suspected unauthorised removal of data from the organisation: confirm what left, how, and how much — and stop it while preserving evidence for legal and regulatory review.

## 5. Scope

In scope: suspected exfiltration via network transfer, cloud upload, email, removable media, or DNS; involving corporate, customer, or regulated data. Out of scope: approved data transfers and backups (verify with the data owner first).

## 6. Incident Description

Alerts or reports suggest data is leaving the organisation without authorisation — a large upload to an unknown destination, sensitive files accessed and transferred, DLP policy hits, or unusual cloud-storage activity.

## 7. Severity Classification

| SEV-1 (Critical) | Regulated / customer / sensitive data confirmed exfiltrated, or large-volume transfer to an unknown destination. |
| SEV-2 (High) | Sensitive data accessed and staged for transfer, or transfer in progress. |
| SEV-3 (Medium) | Suspicious transfer with no confirmation that sensitive data was involved. |
| SEV-4 (Low) | Transfer explained as legitimate business use. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1048 | Exfiltration Over Alternative Protocol |
| T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol |
| T1041 | Exfiltration Over C2 Channel |
| T1020 | Automated Exfiltration |
| T1537 | Transfer Data to Cloud Account |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- DLP alert for sensitive data in an outbound transfer
- SIEM rule: large upload to a rare / personal cloud destination, or off-hours bulk file access
- Cloud audit log: bulk download or sharing of sensitive files
- EDR alert for staging (many files copied to a single folder / archive) followed by upload
- User / data-owner report of suspicious access or sharing

## 10. Initial Alert Triage

1. Identify the actor (account / host), the destination, the data involved, and the volume and timing.
2. Determine whether the transfer is still in progress — if yes, containment is urgent.
3. Classify the data: public, internal, confidential, regulated (PII / health / payment).
4. Classify severity; SEV-1/2 goes to the SOC lead and legal immediately.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Build the timeline: file access, staging (copy / archive), transfer, and any deletion.
2. Identify exactly which files were accessed / transferred — file names, paths, classifications, owners.
3. Determine the method: web upload, cloud sync, email, USB, DNS, or C2 channel.
4. Determine intent where evidence supports it: accidental, policy violation, or malicious (do not assume intent from the transfer alone).
5. Identify all affected data owners and the number of records involved.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- DLP and proxy / firewall logs for the transfer
- File-access audit logs
- Cloud audit logs (downloads, shares, uploads)
- EDR file and network telemetry, including staging activity
- Email / USB device logs where relevant
- Data-classification records for the files involved

## 13. Indicators of Compromise

- Destination domains, IPs, and cloud accounts
- Staging folder paths and archive file hashes
- Accounts and hosts involved
- File names / patterns of exfiltrated data (store carefully — do not copy sensitive data into the ticket)

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Approved data migration, backup, or vendor transfer
- A user syncing work files to an approved corporate cloud account
- A bulk download for a legitimate business report
- Automated system backups to an approved destination

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Exfiltration suspected] --> B{Transfer in progress?}
    B -->|Yes| C[Contain now: isolate / block dest]
    B -->|No| D[Scope: what, how much, to where]
    D --> E{Regulated / customer /
sensitive data?}
    E -->|Yes| F[SEV-1: legal + privacy now]
    E -->|No| G{Malicious intent
evidenced?}
    G -->|Yes| H[SEV-2: contain, investigate]
    G -->|No| I[Policy / HR route, monitor]
```

## 16. Containment Procedure

- Block the destination at the firewall and proxy, and revoke any sharing links or external access granted to the data.
- Disable the account if it was compromised, and isolate the host it ran from.
- Preserve the transfer logs (proxy, firewall, cloud audit) before they roll over — they are the evidence for what left.
- Tell legal counsel and the privacy officer at once if regulated or customer data is involved; do not notify affected people until legal advises.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove the exfiltration mechanism (malware, unauthorised sync tool, malicious script).
- Revoke sharing links and external access granted to the data.
- Reset credentials if the account was compromised.

## 18. Recovery Procedure

- Confirm no further transfers occur from the account or host.
- Work with data owners to assess harm and, on legal advice, notify affected individuals / regulators.
- Restore the account only after SOC and HR / legal sign-off where applicable.

## 19. Escalation Requirements

Any confirmed exfiltration of regulated or customer data is SEV-1: SOC lead, incident commander, CISO, legal counsel, and privacy officer immediately. Breach-notification decisions are legal decisions, not analyst decisions.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Do not discuss suspected exfiltration in open channels. Updates go to the incident commander and legal. Do not notify affected individuals until legal advises. Keep sensitive file names and record counts in the restricted ticket, not in chat.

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

- Review DLP policy for the data type involved — the transfer in this incident should have been blocked or alerted, not discovered afterwards.
- Check cloud sharing defaults: links should expire and require sign-in unless there is a reason otherwise.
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
