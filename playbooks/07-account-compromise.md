# Account Compromise

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Account Compromise

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Respond to a confirmed or suspected compromised user account: stop the attacker using it, assess what they accessed, and restore the account safely.

## 5. Scope

In scope: compromised corporate user, privileged, and service accounts across Entra ID / Active Directory, VPN, email, and cloud apps. Out of scope: mailbox-only fraud with no broader access (see Playbook 02, which should be run in parallel if mail fraud is present).

## 6. Incident Description

Evidence shows an unauthorised party is using, or has used, a legitimate account — impossible travel, anomalous sign-in, attacker session, or the user reports activity they did not perform.

## 7. Severity Classification

| SEV-1 (Critical) | Privileged / admin account compromised, or access to sensitive data confirmed. |
| SEV-2 (High) | Standard user account with confirmed attacker activity and data access. |
| SEV-3 (Medium) | Suspicious sign-in with no confirmed attacker activity. |
| SEV-4 (Low) | Anomalous sign-in explained by travel / VPN. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1078 | Valid Accounts |
| T1078.004 | Valid Accounts: Cloud Accounts |
| T1555 | Credentials from Password Stores |
| T1003.001 | OS Credential Dumping: LSASS Memory |
| T1098 | Account Manipulation |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- IdP risky-sign-in / impossible-travel alert
- Sign-in from a new country, device, or ASN shortly after a phishing report
- MFA fatigue alerts (many push prompts) followed by a success
- EDR alert for credential dumping on the user's host
- User report: password changed, MFA changed, or unfamiliar sessions

## 10. Initial Alert Triage

1. Confirm the compromise: sign-in logs, session IPs, MFA events, and any user confirmation.
2. Identify the account's privilege and data access — admin accounts are SEV-1 immediately.
3. Check for concurrent compromise of other accounts from the same source.
4. Classify severity and open the incident.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Build the timeline: first anomalous sign-in, MFA events, resources accessed, changes made.
2. Determine the access method (phished password, token theft, MFA fatigue, password spray).
3. List everything accessed: mail, files, cloud apps, VPN, admin portals.
4. Check for persistence: new MFA methods, app passwords, OAuth consents, mailbox rules, new accounts.
5. Check the user's endpoint for credential theft (EDR).

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- IdP sign-in, audit, and MFA logs
- Session and token records
- Mailbox / file / app access logs for the account
- EDR telemetry for the user's host
- List of changes made by the account during the compromise window

## 13. Indicators of Compromise

- Attacker source IPs, ASNs, and user-agents
- Attacker-registered MFA methods or phone numbers
- OAuth applications consented during the window
- New accounts or group memberships created

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Legitimate travel or a new VPN exit location
- A user signing in from a new personal device
- A shared / service account used by multiple people (confirm ownership and restrict sharing)

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Account compromise suspected] --> B{Privileged account
or sensitive data accessed?}
    B -->|Yes| C[SEV-1: disable + revoke immediately]
    B -->|No| D[SEV-2: disable + revoke]
    C --> E[Timeline: access method + scope]
    D --> E
    E --> F{Attacker persistence
found?}
    F -->|Yes| G[Remove rules, consents, MFA methods]
    F -->|No| H[Reset password, re-register MFA]
    G --> H
    H --> I[Monitor 14 days, lessons learned]
```

## 16. Containment Procedure

- Disable the account and revoke all sessions, refresh tokens, and app passwords.
- Strip anything the attacker added: rogue MFA methods, OAuth consents, mailbox rules, and delegate access.
- Reset the password and require fresh MFA registration before the account is re-enabled.
- Check every service the attacker touched from this account and reset credentials for those too.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove attacker persistence: rogue MFA methods, app passwords, OAuth consents, mailbox rules, delegate access.
- Reset the password and require fresh MFA registration.
- Reset credentials for any other account or service the attacker touched.

## 18. Recovery Procedure

- Re-enable the account only after reset, MFA re-registration, and SOC sign-off.
- Confirm the user can access mail, VPN, and apps; verify no attacker sessions remain.
- Monitor the account for 14 days.

## 19. Escalation Requirements

Privileged-account compromise is SEV-1: notify the SOC lead, incident commander, and CISO. Any confirmed access to sensitive or regulated data requires legal / privacy notification assessment.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Contact the account owner directly and privately — do not discuss the compromise in a shared channel. Keep management updates factual and in the ticket.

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

- Review Conditional Access and sign-in risk policies for the affected account type.
- Shorten session lifetimes for privileged accounts and require re-authentication for sensitive actions.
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
