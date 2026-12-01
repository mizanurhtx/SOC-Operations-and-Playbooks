# Investigation Checklist

Tick each item as it is completed and record the time. Items marked **(approval)**
require the authorisation stated in the playbook and `escalation-matrix.md`.

## Triage

- [ ] Alert acknowledged and ticket opened
- [ ] Playbook selected
- [ ] Severity classified (severity-matrix.md)
- [ ] SOC lead notified (SEV-2+) / incident commander engaged (SEV-1)

## Investigation

- [ ] Detection source and alert details captured
- [ ] Affected hosts / accounts / data identified
- [ ] Timeline started (incident-timeline.md)
- [ ] Relevant logs collected (SIEM, EDR, IdP, gateway, firewall, DNS)
- [ ] MITRE ATT&CK techniques identified
- [ ] Scope confirmed — no other hosts/accounts affected (or scope extended)
- [ ] False-positive explanations checked and recorded

## Evidence

- [ ] Evidence-collection record opened (evidence-collection.md)
- [ ] Hashes (SHA-256) recorded for collected evidence
- [ ] Chain of custody started
- [ ] Evidence stored in the designated evidence store

## Containment

- [ ] Malicious indicators blocked (domain / IP / hash)
- [ ] Host isolated via EDR (if required)
- [ ] Sessions revoked / account disabled **(approval)**
- [ ] Server isolated or service taken offline **(approval)**

## Eradication

- [ ] Malware / persistence removed
- [ ] Attacker-created accounts, rules, and consents removed
- [ ] Credentials reset where exposure is suspected
- [ ] Root cause / initial-access vector closed

## Recovery

- [ ] Systems rebuilt or restored from verified-clean sources
- [ ] Clean scan / verification completed
- [ ] Users confirmed working
- [ ] Monitoring period set (72 hours standard; 14 days for SEV-1)

## Closure

- [ ] Lessons-learned review held
- [ ] Detection / playbook updated
- [ ] Executive report completed (SEV-1/2)
- [ ] Ticket closed with root cause recorded
