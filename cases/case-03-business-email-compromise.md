# Case 03 — Business Email Compromise (Synthetic)

> **All data in this case is synthetic and fictional.** People, accounts, bank
> details, IPs (203.0.113.0/24), and domains are invented for training. No real
> funds were moved and no real person is described.

## Background

Fictional company: Example Corp. The finance manager's mailbox was accessed by
an attacker who created a hidden forwarding rule and sent a fraudulent payment
instruction to a supplier.

## Initial Alert

- **10:40 UTC** — Finance reports an email from the finance manager requesting
  an urgent change of supplier payment details; the manager denies sending it.

## Timeline (UTC)

| Time | Event | Source |
|---|---|---|
| Day −2, 16:20 | Anomalous sign-in to the finance manager's mailbox from 203.0.113.78 (new ASN, no MFA prompt recorded) | IdP sign-in log |
| Day −2, 16:22 | Inbox rule created: forward all mail to `archive-mailbox@example.net`, move to Deleted Items | Mailbox audit log |
| Day −2, 16:30 | Attacker reads supplier correspondence | Mailbox audit log |
| Day 0, 09:15 | Fraudulent payment-change email sent to supplier from the manager's mailbox | Sent items |
| Day 0, 10:40 | Finance flags the email; SOC opens SEV-1 | Ticket INC-2026-0063 |
| Day 0, 10:45 | Finance confirms no payment was made; supplier contacted and warned | Finance |
| Day 0, 10:50 | Account disabled; all sessions and tokens revoked | IdP |
| Day 0, 11:05 | Attacker inbox rule deleted; external forwarding removed | Mailbox admin |
| Day 0, 11:30 | Audit: no other mailboxes accessed from 203.0.113.78; no other rules created | IdP + mailbox audit |
| Day 0, 12:00 | Password reset; MFA re-registered with hardware key | IdP |
| Day 0, 13:00 | Account re-enabled after SOC sign-off; 14-day monitoring set | Ticket |

## Investigation Findings

- **Playbook used:** 02 (Business Email Compromise), with 07 (Account Compromise)
  run in parallel.
- **MITRE ATT&CK:** T1078 (Valid Accounts), T1136 (Create Account — mailbox rule
  as persistence is more precisely mailbox-rule manipulation; recorded here as
  attacker persistence in the mailbox), T1020 (Automated Exfiltration — mail
  forwarding).
- **Access method:** most likely phished credentials two days earlier; the user
  had received a credential-harvesting email the previous week but had not
  reported it. MFA was not enforced on the legacy mail protocol the attacker used.
- **Scope:** one mailbox; one fraudulent email; no funds moved; no other accounts.
- **Fraudulent instruction:** payment to a fictional account — recorded in the
  ticket only, not reproduced here.

## Root Cause

Stolen credentials plus MFA not enforced on a legacy authentication protocol,
giving the attacker silent mailbox access for two days before the fraud attempt.

## Lessons Learned

- Block legacy authentication protocols that bypass MFA — this was the control
  gap, not user error alone.
- The two-day dwell time was invisible because nobody reviewed mailbox-rule
  creation alerts; add a detection for external forwarding rules (feeds Project 2).
- Finance's verification call to the supplier (out-of-band) is what prevented
  the loss — formalise it: payment-detail changes always require a phone
  confirmation, no exceptions.
- Action: unreported phishing from the previous week — reinforce that reporting
  a phish is always safe and never punished.
