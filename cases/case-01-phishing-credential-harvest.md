# Case 01 — Phishing Credential Harvest (Synthetic)

> **All data in this case is synthetic and fictional.** People, accounts, hosts,
> IP addresses (RFC 5737 documentation range 203.0.113.0/24), and domains
> (example.com / example.org) are invented for training. No real incident is described.

## Background

Fictional company: Example Corp (250 staff). A credential-harvesting phishing
campaign impersonating the company's IT helpdesk was delivered to 14 mailboxes
on a Monday morning.

## Initial Alert

- **09:12 UTC** — User A. Patel reports a "password expiry" email to the SOC inbox.
- **09:20 UTC** — Email gateway shows the same message delivered to 14 recipients;
  the link was rewritten and tracked.

## Timeline (UTC)

| Time | Event | Source |
|---|---|---|
| 08:47 | Phishing email delivered to 14 mailboxes | Email gateway |
| 08:52 | First click recorded (user J. Chen) | Gateway click tracking |
| 08:54 | Credential submitted on harvesting page `login-helpdesk-example.org` from 203.0.113.45 | IdP sign-in log (anomalous location) |
| 09:12 | User report received | SOC inbox |
| 09:20 | SOC triage: 14 delivered, 3 clicks, 1 credential submission | Gateway + IdP |
| 09:25 | Severity set to SEV-2; SOC lead notified | Ticket INC-2026-0041 |
| 09:31 | Message purged from all 14 mailboxes; sender domain blocked | Gateway |
| 09:35 | J. Chen password reset; all sessions revoked | IdP |
| 09:40 | J. Chen host isolated via EDR (precautionary) | EDR |
| 10:15 | EDR review: no malware, no persistence on the host | EDR |
| 10:30 | Host returned to service; account monitoring set for 72 hours | Ticket |
| 11:00 | All-staff warning issued (what the email looked like, what to do) | Comms |

## Investigation Findings

- **Playbook used:** 01 (Phishing Email Investigation), with 07 (Account Compromise)
  run in parallel for the affected account.
- **MITRE ATT&CK:** T1566.002 (Phishing: Spearphishing Link), T1078 (Valid Accounts).
- **Attacker infrastructure:** sender `it-support@example-mail.org`, harvesting page
  `login-helpdesk-example.org`, source IP 203.0.113.45.
- **Scope:** 14 recipients, 3 clicks, 1 credential submission. No other accounts
  showed anomalous sign-ins. No malware executed.
- **False-positive check:** the message was not an internal simulation — confirmed
  with the awareness programme owner.

## Root Cause

A user clicked a credential-harvesting link in a convincing helpdesk-impersonation
email and submitted corporate credentials. The gateway's URL-rewrite did not block
the newly-registered harvesting domain at delivery time.

## Containment / Recovery

Message purged, domain blocked, credentials reset, sessions revoked, host checked
and returned to service. Monitoring for 72 hours showed no follow-on activity.

## Lessons Learned

- Newly-registered domains impersonating internal services should be blocked at
  the gateway by default, not only on reputation.
- The user reported the email quickly (25 minutes after delivery) — the reporting
  button and the awareness training worked as intended.
- Action: add a detection for first-time sign-ins from a new ASN within 30 minutes
  of a gateway click event (feeds Project 2).
