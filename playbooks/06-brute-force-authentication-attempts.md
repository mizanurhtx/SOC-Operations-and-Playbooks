# Brute-Force Authentication Attempts

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Brute-Force Authentication Attempts

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Respond to sustained failed-login activity against a service or account: distinguish attack from misconfiguration, block the source, and protect the targeted accounts.

## 5. Scope

In scope: brute-force and password-spraying attempts against VPN, RDP, webmail / Entra ID, and other internet-facing authentication. Out of scope: a single user mistyping a password, and credential-stuffing with known-valid credentials (treat as account compromise, Playbook 07).

## 6. Incident Description

Logs show many failed logins in a short period against one account (brute force) or a few common passwords against many accounts (password spraying), from one or a small set of source IPs.

## 7. Severity Classification

| SEV-1 (Critical) | Successful login follows the attempts on a privileged account, or on any account with access to sensitive data. |
| SEV-2 (High) | High-volume attack against an internet-facing service with account lockouts. |
| SEV-3 (Medium) | Moderate-volume attempts, no successes, no lockouts of critical accounts. |
| SEV-4 (Low) | Low-volume attempts consistent with a misconfigured client or scanner. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1110.001 | Brute Force: Password Guessing |
| T1110.003 | Brute Force: Password Spraying |
| T1110 | Brute Force |
| T1078 | Valid Accounts |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- SIEM rule: failed-login threshold exceeded (e.g. >10 failures / 5 min per account, or >20 failures from one IP)
- IdP / VPN / firewall logs showing repeated 4625 (Windows) or equivalent failed-auth events
- Account-lockout alerts
- Threat-intelligence match on the source IP

## 10. Initial Alert Triage

1. Identify the target service, targeted accounts, source IPs, and time window.
2. Check whether any attempt succeeded — a success after failures is an account compromise (Playbook 07), not just brute force.
3. Distinguish attack from a misconfigured service account or a user with a stale saved password.
4. Classify severity.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Quantify: failures per account, per source IP, per hour; password patterns if visible.
2. Determine whether it is brute force (one account, many passwords) or spraying (many accounts, few passwords).
3. Check the source IPs against threat intelligence and for prior activity.
4. Review the targeted accounts' privilege and data access.
5. Check for successful logins from the same IPs, including from other services.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- Authentication logs for the full attack window (plus 24h before/after)
- List of targeted accounts and lockout records
- Source IPs, user-agents, and ASN data
- Any successful-login records correlated to the attack

## 13. Indicators of Compromise

- Source IPs and ranges
- User-agents used in the attack
- Targeted account list
- Password patterns where observable

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- A service account with an expired or changed password retrying automatically
- A user with a saved stale password on multiple devices
- A vulnerability scanner performing credential checks with authorisation
- A single user mistyping repeatedly after a password change

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Failed-login spike] --> B{Any successful login
from attacker IP?}
    B -->|Yes| C[SEV-1: Playbook 07 account compromise]
    B -->|No| D{Brute force or spraying?}
    D --> E[Block source IP, check lockouts]
    E --> F{Targeted accounts
privileged / critical?}
    F -->|Yes| G[SEV-2: force resets, review MFA]
    F -->|No| H[SEV-3: monitor, tune threshold]
```

## 16. Containment Procedure

- Block the attacking source IPs at the firewall and, where the IdP supports it, in sign-in policy.
- Lock any account the attacker got into and force a password reset; a successful login after brute forcing is an account compromise (Playbook 07).
- If the attack is against an internet-facing service, rate-limit or temporarily geo-block the endpoint.
- Confirm legitimate users can still sign in before closing containment — a block that locks out the business is a second incident.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove any attacker persistence if a login succeeded (see Playbook 07).
- Fix the root cause if a misconfigured client caused the noise, so the signal stays clean.

## 18. Recovery Procedure

- Confirm legitimate users can sign in and locked accounts are restored.
- Monitor the service for repeat attacks from new source IPs for 7 days.

## 19. Escalation Requirements

Escalate to the SOC lead when a privileged account is targeted, when lockouts affect business operations, or when any login succeeds. SEV-1 requires the incident commander.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Notify the owners of targeted accounts if resets are forced. Notify service owners if lockouts affect availability. Keep the ticket updated with counts and blocked IPs.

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

- Review the account lockout policy: too loose and spraying works, too tight and the attacker locks out your users for you.
- Enforce MFA on every internet-facing logon, and consider geo-blocking for admin accounts.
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
