# Suspicious PowerShell Execution

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Suspicious PowerShell Execution

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Investigate suspicious PowerShell activity — encoded commands, download cradles, and obfuscation — and determine whether it is legitimate administration, a script, or an attack.

## 5. Scope

In scope: PowerShell executions flagged by EDR / SIEM on Windows endpoints and servers, including encoded commands, remote downloads, and AMSI-triggered events. Out of scope: general malware execution where PowerShell is only one part (see Playbook 03).

## 6. Incident Description

Telemetry shows PowerShell running with encoded arguments, downloading content from the internet, bypassing execution policy, or spawning from an unusual parent process (Office, browser, or a script host).

## 7. Severity Classification

| SEV-1 (Critical) | Encoded PowerShell on a server / DC with credential access or lateral movement. |
| SEV-2 (High) | Download cradle or encoded command executed on a workstation; or multiple hosts. |
| SEV-3 (Medium) | Suspicious flags with no download/execution and no known-malicious content. |
| SEV-4 (Low) | Admin script with an explainable purpose, confirmed with the owner. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1059.001 | Command and Scripting Interpreter: PowerShell |
| T1140 | Deobfuscate/Decode Files or Information |
| T1027 | Obfuscated Files or Information |
| T1105 | Ingress Tool Transfer |
| T1059.003 | Command and Scripting Interpreter: Windows Command Shell |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- EDR detection for encoded / obfuscated PowerShell
- SIEM rule: PowerShell with -EncodedCommand, -ExecutionPolicy Bypass, or download cradle (IEX, Invoke-WebRequest, bitsadmin, certutil)
- Windows Event ID 4104 (script-block logging) with suspicious content
- AMSI alert from Defender / EDR
- Parent process is winword.exe, excel.exe, outlook.exe, or a browser

## 10. Initial Alert Triage

1. Capture the full command line and the script-block text (Event 4104) before it scrolls out of retention.
2. Decode the command in a safe, isolated environment — never execute it.
3. Identify the parent process, user, host criticality, and whether content was downloaded or executed.
4. Check the decoded content against threat intelligence and known-malicious patterns.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Reconstruct the chain: what launched PowerShell, what it downloaded, what it executed, and what it touched.
2. Review child processes, file writes, registry changes, and network connections from the host.
3. Determine the origin: phishing attachment, malicious document macro, web download, or legitimate admin script.
4. Search the fleet for the same command pattern, decoded payload hash, or contacted domain.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- Full PowerShell command line and Event ID 4104 script blocks
- Decoded payload (stored as text, never executed)
- EDR process tree and network telemetry
- Downloaded file hashes
- Parent-process and user context

## 13. Indicators of Compromise

- Encoded command strings and decoded payload hashes
- Download URLs and domains
- File paths written by the script
- Registry keys or scheduled tasks created
- Command-line patterns (e.g. -enc, IEX (New-Object Net.WebClient))

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Legitimate admin and automation scripts, including deployment and configuration-management scripts
- Software installers that invoke PowerShell with encoded arguments
- Security tools and vulnerability scanners running PowerShell checks

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Suspicious PowerShell] --> B[Capture command line + 4104]
    B --> C[Decode safely, do not execute]
    C --> D{Malicious content or
download / execution?}
    D -->|No, explained| E[Confirm with owner, SEV-4, close]
    D -->|Unclear| F[Isolate host, deeper EDR review]
    D -->|Yes| G[Isolate host, SEV-2/1]
    G --> H[Scope fleet, remove persistence]
    H --> I[Reset creds if needed, monitor]
```

## 16. Containment Procedure

- Kill the PowerShell process tree on the affected host and isolate the host via EDR.
- Remove any persistence the script created: scheduled tasks, run keys, services, and files in Temp / AppData.
- Block the domains or IPs the script reached out to at the firewall and proxy.
- If the script ran from a shared location, check every host that mounts it before reconnecting the first one.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove downloaded files, persistence (scheduled tasks, run keys, services), and any dropped tools.
- Remove any malicious scripts from shared locations if the script was distributed.

## 18. Recovery Procedure

- Confirm the host is clean via EDR scan and a review of subsequent PowerShell telemetry.
- Restore the host to the network after SOC sign-off; monitor PowerShell activity on the host for 72 hours.

## 19. Escalation Requirements

Escalate to the SOC lead for server hosts, domain controllers, multiple hosts, or any credential-access / lateral-movement evidence. SEV-1 requires the incident commander.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

If the script was a legitimate admin task, tell the owner what was flagged and why, so future scripts avoid the pattern. For confirmed incidents, keep updates in the ticket and notify the SOC lead.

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

- Confirm Script Block Logging and Module Logging are on for the affected hosts; without them the next PowerShell incident is guesswork.
- Consider Constrained Language Mode for standard users who do not need full PowerShell.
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
