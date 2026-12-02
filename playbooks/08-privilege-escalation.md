# Privilege Escalation

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Privilege Escalation

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Investigate suspected privilege escalation on an endpoint or in a cloud environment: determine how a lower-privileged context gained higher privilege and remove the path.

## 5. Scope

In scope: local privilege escalation on Windows endpoints, abuse of service accounts, and cloud role / permission escalation. Out of scope: initial account compromise without escalation (see Playbook 07).

## 6. Incident Description

Telemetry shows a standard user or process gaining administrative or SYSTEM-level rights, a user added to a privileged group, or a cloud identity assuming a higher-privilege role without an approved change.

## 7. Severity Classification

| SEV-1 (Critical) | Escalation to domain admin / cloud admin, or on a domain controller. |
| SEV-2 (High) | Local admin escalation on a workstation with follow-on activity. |
| SEV-3 (Medium) | Escalation attempt blocked, or suspicious group change with no use. |
| SEV-4 (Low) | Approved admin action mis-flagged by a detection. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1068 | Exploitation for Privilege Escalation |
| T1134 | Access Token Manipulation |
| T1055 | Process Injection |
| T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control |
| T1078 | Valid Accounts |
| T1098 | Account Manipulation |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- EDR alert for UAC bypass, token manipulation, or suspicious child of a privileged process
- Windows Event ID 4672 (special privileges assigned) or 4728/4732 (member added to privileged group)
- SIEM rule: new admin group membership outside change control
- Cloud audit log: role assignment or policy change outside an approved change
- Sysmon Event ID 1 with an integrity level jump

## 10. Initial Alert Triage

1. Identify the account, host, privilege gained, and the exact event that granted it.
2. Check whether the change matches an approved change record — if yes, confirm with the change owner.
3. Check for follow-on activity: credential access, lateral movement, persistence.
4. Classify severity.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Reconstruct the escalation path: vulnerability exploited, misconfiguration abused, token stolen, or group abused.
2. Review process, registry, service, and scheduled-task telemetry around the event.
3. Identify every action taken with the elevated privilege (accounts created, policies changed, data accessed).
4. Determine the entry point that gave the attacker the initial foothold.
5. Search the fleet / tenant for the same technique.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- EDR / Sysmon process and integrity-level records
- Windows Security event log (4672, 4728, 4732, 4697)
- Cloud audit logs for role / policy changes
- Change-control records for the relevant window
- Vulnerability scan results for the host if exploitation is suspected

## 13. Indicators of Compromise

- Accounts added to privileged groups and by whom
- Processes and binaries involved in the escalation
- Scheduled tasks / services created with elevated rights
- Cloud role assignments created outside change control

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Approved admin work or a change ticket that matches the event
- Software installers and updaters that legitimately request elevation
- IT automation / configuration-management tools running as SYSTEM

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Escalation suspected] --> B{Matches approved change?}
    B -->|Yes| C[Confirm with owner, SEV-4, close]
    B -->|No| D{Domain / cloud admin
or DC involved?}
    D -->|Yes| E[SEV-1: isolate, revoke, IC]
    D -->|No| F[SEV-2: contain host/account]
    F --> G[Trace escalation path]
    E --> G
    G --> H[Remove privilege + persistence]
    H --> I[Patch / fix misconfig, monitor]
```

## 16. Containment Procedure

- Isolate the affected host via EDR and kill the process that performed the injection or escalation.
- Remove the account from privileged groups and disable it if the compromise is confirmed.
- Revoke the account's sessions so any token minted with elevated rights stops working.
- Do not restore the account's privileges until the exploited vulnerability or misconfiguration is fixed.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove persistence created with the elevated privilege.
- Patch the exploited vulnerability or fix the misconfiguration that enabled escalation.
- Reset credentials that may have been exposed with elevated access.

## 18. Recovery Procedure

- Restore the account to its correct privilege level and verify with the owner.
- Re-run the relevant detection to confirm it no longer fires on legitimate activity.
- Monitor the account and host for 14 days.

## 19. Escalation Requirements

Domain-admin or cloud-admin escalation is SEV-1: incident commander and CISO. Any escalation on a domain controller is SEV-1 regardless of outcome.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Notify the identity / infrastructure owner before removing a privilege that might be a legitimate admin action. Keep the ticket factual; do not accuse a user of wrongdoing before the facts are established.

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

- Patch the exploited vulnerability and re-scan to confirm it is closed — an unpatched privilege-escalation path will be used again.
- Review who holds local admin and privileged-group membership; remove what is not needed.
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
