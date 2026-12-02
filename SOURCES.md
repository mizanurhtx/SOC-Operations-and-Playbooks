# Sources

Authoritative references for this repository. Verification date for all
entries: **2026-12-01**.

| Source | Publisher | URL | Relevant section | Verified | Supports |
|---|---|---|---|---|---|
| NIST SP 800-61 Rev. 3, *Incident Handling Guide* | NIST | <https://csrc.nist.gov/pubs/sp/800/61/r3/final> | Incident response lifecycle: preparation; detection & analysis; containment, eradication & recovery; post-incident activity | 2026-12-01 | The four-phase structure and the containment/eradication/recovery/lessons-learned sequence used in every playbook |
| NIST Cybersecurity Framework (CSF) 2.0 | NIST | <https://www.nist.gov/cyberframework> | Respond (RS) and Recover (RC) functions; Govern (GV) for roles and responsibilities | 2026-12-01 | Framework alignment of the playbook set and the severity/escalation matrices |
| NIST SP 800-53 Rev. 5 | NIST | <https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final> | IR (Incident Response), AU (Audit), SI (System & Information Integrity) control families | 2026-12-01 | Control references in the playbooks' evidence and handling guidance |
| MITRE ATT&CK Enterprise | MITRE | <https://attack.mitre.org/> | Enterprise techniques including T1566 Phishing, T1078 Valid Accounts, T1059.001 PowerShell, T1486 Data Encrypted for Impact, T1110 Brute Force, T1071 Application Layer Protocol, T1048 Exfiltration, T1136 Create Account | 2026-12-01 | Every technique ID and name in section 8 of each playbook |
| CIS Critical Security Controls v8.1 | Center for Internet Security | <https://www.cisecurity.org/controls> | Controls 10 (Malware Defenses), 17 (Incident Response Management), 3 (Data Protection) | 2026-12-01 | Control mapping behind the malware, ransomware, and exfiltration playbooks |
| CISA — Cybersecurity Best Practices | CISA | <https://www.cisa.gov/topics/cybersecurity-best-practices> | Incident response guidance | 2026-12-01 | General response and communication guidance |
| CISA Known Exploited Vulnerabilities Catalog | CISA | <https://www.cisa.gov/known-exploited-vulnerabilities-catalog> | KEV entries and remediation due dates | 2026-12-01 | Playbook 10 (critical exploited vulnerability) — KEV as the triage trigger and deadline benchmark |
| Microsoft Learn — Microsoft Entra ID sign-in logs & Conditional Access | Microsoft | <https://learn.microsoft.com/en-us/entra/> | Sign-in logs, risky sign-ins, Conditional Access | 2026-12-01 | Detection sources and investigation steps in Playbooks 02, 06, and 07 |
| Microsoft Learn — Microsoft Defender for Endpoint | Microsoft | <https://learn.microsoft.com/en-us/defender-endpoint/> | Detection, device isolation, and investigation features | 2026-12-01 | Containment actions in Playbooks 03, 04, and 05 (EDR network containment as a tool-class capability) |
