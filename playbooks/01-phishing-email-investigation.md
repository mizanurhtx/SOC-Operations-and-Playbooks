# Phishing Email Investigation

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Phishing Email Investigation

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Provide a repeatable procedure to triage, investigate, and contain a reported phishing email, determine whether any user interacted with it, and prevent further exposure.

## 5. Scope

In scope: inbound email reported by users or flagged by the email security gateway, including credential-harvesting, malicious-attachment, and QR-code phishing. Out of scope: business email compromise of an already-compromised mailbox (see Playbook 02) and outbound spam abuse.

## 6. Incident Description

A user reports, or the email gateway flags, a message that impersonates a trusted sender or brand and attempts to trick the recipient into clicking a link, opening an attachment, scanning a QR code, or entering credentials.

## 7. Severity Classification

| SEV-1 (Critical) | Credential-harvesting page for a corporate service; or attachment executed by multiple users; or executive targeted. |
| SEV-2 (High) | Single user clicked / submitted credentials; or campaign delivered to many users. |
| SEV-3 (Medium) | Reported phish, no clicks, contained to the gateway or a small group. |
| SEV-4 (Low) | Generic spam-like phish with no interaction and no delivery to inboxes. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1566.001 | Phishing: Spearphishing Attachment |
| T1566.002 | Phishing: Spearphishing Link |
| T1204.002 | User Execution: Malicious File |
| T1189 | Drive-by Compromise |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- User report via the phishing-report button / SOC inbox
- Email security gateway (e.g. Proofpoint) verdicts and URL-rewrite click data
- EDR alert for a file or process launched from an email attachment
- Identity provider sign-in logs showing logins shortly after a link click
- Threat-intelligence feed match on sender domain, URL, or attachment hash

## 10. Initial Alert Triage

1. Confirm the message exists: locate it in the mail gateway / mailbox by message ID, sender, and subject.
2. Check delivery scope: how many recipients, who opened / clicked, who submitted credentials (gateway click-tracking and IdP logs).
3. Extract the URL and attachment hash; check them against threat intelligence and the gateway verdict.
4. Classify severity using the matrix above and open or update the incident ticket.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Retrieve full headers (Return-Path, SPF/DKIM/DMARC results, Received chain) and the message body.
2. Detonate the URL and attachment in an isolated sandbox or via the gateway's detonation report — never on a production host.
3. Identify the impersonated brand/sender and the lure (invoice, password expiry, HR, delivery).
4. Correlate clicks and credential submissions with IdP sign-in logs and EDR telemetry for affected hosts.
5. Search the mail environment for other copies of the same campaign (same sender domain, subject pattern, attachment hash).

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- Full message headers and body (exported .eml / .msg)
- Gateway verdict, delivery and click records
- Attachment file and SHA-256 hash
- URL and final redirect chain
- IdP sign-in logs for affected users
- EDR process / network telemetry for affected hosts

## 13. Indicators of Compromise

- Sender address and domain
- Reply-To address if different from the sender
- Embedded URLs and final landing domains
- Attachment name and SHA-256
- IP addresses resolved by the phishing domain

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Legitimate bulk mail or marketing mail flagged by a strict gateway rule
- A genuine password-reset or service notification that resembles a phish lure
- Internal phishing-simulation mail — confirm with the awareness programme owner before escalating

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Phish reported / flagged] --> B{Delivered to inboxes?}
    B -->|No| C[Confirm gateway block, close as SEV-4]
    B -->|Yes| D{Any clicks / submissions?}
    D -->|No| E[Remove message, warn recipients, SEV-3]
    D -->|Yes| F[Reset credentials, revoke sessions]
    F --> G[EDR triage of affected hosts]
    G --> H{Malware / persistence found?}
    H -->|Yes| I[Escalate to Playbook 03, SEV-1/2]
    H -->|No| J[Monitor 72h, close with lessons learned]
```

## 16. Containment Procedure

- Purge the message from every mailbox it reached, including shared mailboxes and archives — confirm the purge count matches the delivery count from triage.
- Block the sender domain, the landing URLs, and the attachment hash at the email gateway.
- For anyone who clicked or submitted credentials: reset the password and revoke all active sessions, then open Playbook 07 for the account.
- Isolate any host where an attachment was opened, via EDR, until the host is checked (Playbook 03 if malware is found).

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Confirm the campaign is fully purged from all mailboxes, including shared mailboxes and archives.
- Remove any rules the attacker created in affected mailboxes (inbox rules forwarding mail externally).
- Remove any malicious files and persistence found on affected hosts.

## 18. Recovery Procedure

- Restore normal mail flow and confirm the gateway block rules do not block legitimate mail.
- Confirm affected users can sign in with new credentials and MFA.
- Monitor affected accounts and hosts for 72 hours for follow-on activity.

## 19. Escalation Requirements

Escalate to the SOC lead / incident commander when: credentials for a privileged account were submitted; more than 10 users clicked; or malware executed. Notify the CISO for SEV-1. Engage legal / HR only if employee data was exposed.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Notify affected users with a short, factual message (what happened, what to do, who to contact). Notify the SOC lead and, for SEV-1/2, the CISO. Do not name suspected internal failings in wide distribution. Keep all updates in the incident ticket.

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

- Block newly-registered domains impersonating internal services at the gateway by default, not only on reputation.
- Review how fast users report: track report-button usage and time-to-report, and follow up where reporting is slow.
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
