# Escalation Matrix

Replace the role placeholders below with real names and contact methods before
operational use. Do **not** publish personal phone numbers in a public repository.

| Level | Role | Engaged when | Response expectation |
|---|---|---|---|
| 1 | SOC Analyst (on shift) | Every alert | Acknowledge within 15 minutes (business hours) |
| 2 | SOC Lead | SEV-2 and above; any analyst uncertainty about containment; any server or privileged-account involvement | Within 1 hour |
| 3 | Incident Commander | SEV-1; any incident still spreading; any ransomware; any confirmed data exfiltration | Immediately |
| 4 | CISO | SEV-1; any incident with regulatory, legal, or reputational impact | Immediately (via incident commander) |
| 5 | Executive leadership | SEV-1 with business-wide impact | Via CISO |
| — | Legal counsel | Any confirmed exfiltration of regulated/customer data; any ransom demand; any law-enforcement contact | Via CISO / incident commander |
| — | Privacy Officer | Any incident involving personal data | Via legal counsel |
| — | Finance | Any BEC or payment-fraud incident; any suspected funds transfer | Immediately — time-critical |
| — | Communications / PR | Any incident likely to become public | Via legal counsel only |

## Authorisation Rules

| Action | Who may authorise |
|---|---|
| Isolate a single standard workstation (EDR network containment) | Analyst, per procedure |
| Block a known-malicious domain, IP, or hash | Analyst, per procedure |
| Revoke sessions for a standard user account | Analyst, per procedure |
| Disable a privileged or service account | SOC Lead |
| Isolate a server or business-critical host | SOC Lead |
| Take a service offline / segment a network | Incident Commander |
| Notify regulators, customers, or law enforcement | Legal counsel / executive leadership |
| Discuss or pay a ransom | Executive leadership + legal counsel only |
| Make a public statement | Communications, via legal counsel only |

## Shift Handover

- Every open SEV-1/2 incident is handed over verbally and in the ticket at shift change.
- The handover states: current severity, what is known, what is unknown, what is
  being waited on, and the next action with an owner.
