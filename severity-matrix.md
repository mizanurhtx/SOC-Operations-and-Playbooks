# Incident Severity Matrix

| Severity | Definition | Examples | Response target | Who is notified |
|---|---|---|---|---|
| **SEV-1 — Critical** | Active, confirmed impact on business operations, sensitive data, or a critical system; or an incident still spreading | Confirmed ransomware; privileged-account compromise; confirmed exfiltration of regulated/customer data; BEC with funds transferred | Acknowledge 15 min; incident commander engaged within 1 hour | CISO, incident commander, SOC lead, legal (where data is involved) |
| **SEV-2 — High** | Confirmed malicious activity with limited scope, or a high likelihood of escalation | Single-user credential compromise with attacker activity; malware executed on a workstation; internet-facing critical vulnerability with no exploitation seen | Acknowledge 15 min; triage within 1 hour | SOC lead; service owner |
| **SEV-3 — Medium** | Suspicious activity, not yet confirmed malicious, or a contained event | Reported phish with no clicks; brute-force attempts with no success; single suspicious DNS domain | Triage within 4 business hours | SOC lead (in ticket) |
| **SEV-4 — Low** | Likely benign or a single blocked event | Gateway-blocked phish; explained anomalous sign-in; low-volume failed logins | Triage within 1 business day | Ticket only |

## Rules

1. **When in doubt, classify one level higher.** The SOC lead downgrades; an analyst never downgrades a SEV-1 or SEV-2 alone.
2. **A successful login after repeated failures warrants investigation.** Correlate account, device, source, MFA and user confirmation. Use Playbook 07 and escalate suspected compromise to at least SEV-2 while verifying the activity.
3. **Any confirmed ransomware is SEV-1** regardless of host count.
4. **Any confirmed exfiltration of regulated or customer data is SEV-1** regardless of volume.
5. Severity is reviewed at every shift handover and after each major new finding.
6. Severity definitions are aligned to NIST SP 800-61 Rev. 3 incident handling
   priorities (functional impact, information impact, recoverability) and to
   NIST CSF 2.0 Respond (RS).

## Impact Factors (used to set severity within a class)

- **Functional impact:** how many users/systems cannot work.
- **Information impact:** what data was accessed, and its classification.
- **Recoverability:** whether clean backups or known-good rebuilds exist.
- **Scope:** one host vs. many; one account vs. privileged accounts.
- **Spread:** whether the incident is still active.
