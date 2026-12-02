# Business Email Compromise (BEC)

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Business Email Compromise (BEC)

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Detect, investigate, and contain unauthorised access to a corporate mailbox used to impersonate the account owner, typically for invoice fraud, gift-card scams, or data theft.

## 5. Scope

In scope: compromised corporate mailboxes, attacker-created inbox rules, mailbox forwarding, and fraudulent payment requests sent from a legitimate mailbox. Out of scope: external spoofing with no mailbox access (see Playbook 01).

## 6. Incident Description

An attacker gains access to a legitimate mailbox (usually via phished credentials) and uses it to send fraudulent payment or data requests, or to silently forward mail and harvest information, often with inbox rules that hide their activity.

## 7. Severity Classification

| SEV-1 (Critical) | Funds transferred, or payment instructions changed, or executive mailbox compromised. |
| SEV-2 (High) | Attacker active in mailbox; fraudulent mail sent but no funds moved. |
| SEV-3 (Medium) | Suspicious mailbox rules / logins with no fraudulent mail sent. |
| SEV-4 (Low) | Anomalous login only, no mailbox access confirmed. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1078 | Valid Accounts |
| T1110.003 | Brute Force: Password Spraying |
| T1136 | Create Account |
| T1555 | Credentials from Password Stores |
| T1020 | Automated Exfiltration |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- Impossible-travel or unusual-location sign-in alerts from the identity provider
- New inbox rules forwarding mail to an external address or moving mail to Deleted Items / RSS Feeds
- User reports of sent mail they did not send, or missing expected mail
- Finance reports of changed payment instructions or urgent payment requests
- EDR / IdP alert for credential theft or token theft on the user's host

## 10. Initial Alert Triage

1. Confirm the mailbox is compromised: review sign-in logs, session IPs, and inbox-rule changes with timestamps.
2. Determine whether fraudulent mail was sent and to whom; capture the sent-items list.
3. Contact Finance immediately if any payment instruction or invoice is involved — time is critical.
4. Classify severity and open a SEV-1/2 incident; involve the SOC lead at once.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Build a full timeline: first anomalous sign-in, rule creation, mail reads, mail sent, mail deleted.
2. Identify the access method (phished credentials, token theft, password spray) from sign-in logs and MFA events.
3. List every inbox rule created or modified, and every external recipient of forwarded mail.
4. Identify all internal and external recipients of fraudulent mail and any replies.
5. Check whether the attacker accessed other systems with the same credentials (VPN, cloud apps, file shares).

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- IdP sign-in and audit logs for the account
- Mailbox audit log (rule creation, message reads, sends, deletes)
- Full list of inbox rules before and after the incident
- Copies of fraudulent messages sent
- Finance records of any payment instructions or transfers

## 13. Indicators of Compromise

- Attacker source IPs and ASNs from sign-in logs
- External forwarding addresses used in inbox rules
- Fraudulent payment account details (bank account, wire instructions)
- Domains in fraudulent messages

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- A user legitimately creating a forwarding rule to a personal mailbox (check with the user first)
- Travel or VPN use producing an unusual-location sign-in
- A delegate or assistant legitimately sending mail on the user's behalf

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[BEC suspected] --> B{Funds moved or payment
instructions changed?}
    B -->|Yes| C[SEV-1: notify Finance + CISO immediately]
    B -->|No| D{Fraudulent mail sent?}
    D -->|Yes| E[SEV-2: contain mailbox, warn recipients]
    D -->|No| F[SEV-3: revoke sessions, reset password]
    C --> G[Disable account, revoke tokens]
    E --> G
    F --> G
    G --> H[Audit rules, sent items, other systems]
    H --> I[Finance / legal review, lessons learned]
```

## 16. Containment Procedure

- Disable the compromised mailbox and revoke all its sessions and tokens so the attacker loses access immediately.
- Remove anything the attacker set up in the mailbox: inbox rules, delegate access, and OAuth app consents granted during the compromise.
- If money moved or was requested: tell Finance at once and ask the bank to recall or hold the payment — this is time-critical.
- Block the sender domains and any lookalike domains used in the fraud at the email gateway.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove any persistence: malicious inbox rules, delegate access granted by the attacker, OAuth app consents granted during the compromise.
- Confirm no other accounts were compromised with the same credentials or from the same source IPs.
- Reset credentials for any service the attacker accessed.

## 18. Recovery Procedure

- Restore the mailbox to its pre-incident rule set and confirm with the user.
- Re-enable the account only after password reset, MFA verification, and SOC sign-off.
- Notify recipients of fraudulent mail and, where funds moved, work with Finance and the bank on recall.

## 19. Escalation Requirements

SEV-1: notify the CISO, Finance leadership, and legal counsel immediately. Any suspected funds transfer is a SEV-1 regardless of amount. Law-enforcement referral (e.g. FBI IC3 in the US) is a management / legal decision, not an analyst decision.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Finance is the first call when money is involved. Keep the account owner informed but do not speculate on how the compromise happened until the investigation confirms it. All external communication goes through legal / communications.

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

- Add an alert for external mailbox forwarding rules and new delegate access — both are classic BEC persistence.
- Make Finance payment changes require a callback to a known number; email-only payment instructions should not be actionable.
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
