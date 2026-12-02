# Suspicious Outbound Network Traffic

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Suspicious Outbound Network Traffic

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Investigate unusual outbound network connections from a host or network segment — possible command-and-control (C2), data exfiltration, or unauthorised external access.

## 5. Scope

In scope: outbound connections to unknown, newly-registered, or threat-listed destinations; unusual ports, protocols, volumes, or timing. Out of scope: confirmed data exfiltration with a known incident (run Playbook 12 in parallel).

## 6. Incident Description

Firewall, proxy, DNS, or EDR telemetry shows a host connecting to an unusual external destination — a rare domain, a new IP, an unexpected country, an unusual port, or a large or regular beacon-like pattern.

## 7. Severity Classification

| SEV-1 (Critical) | Connection to a known C2 / malicious destination from a server or critical host; or large outbound transfer. |
| SEV-2 (High) | Suspicious beaconing or unknown destination from a workstation with other suspicious indicators. |
| SEV-3 (Medium) | Single unusual connection with no other indicators. |
| SEV-4 (Low) | Explained by a legitimate application or update service. |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1071.001 | Application Layer Protocol: Web Protocols |
| T1071.004 | Application Layer Protocol: DNS |
| T1105 | Ingress Tool Transfer |
| T1048 | Exfiltration Over Alternative Protocol |
| T1573 | Encrypted Channel |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- Firewall / proxy alert for a threat-listed domain or IP
- EDR network alert for an unusual process making external connections
- SIEM rule: first-seen external destination, rare user-agent, or beaconing pattern
- DNS alert for a newly-registered or high-entropy domain
- NetFlow / Zeek alert for unusual volume or off-hours transfer

## 10. Initial Alert Triage

1. Identify the host, process, user, destination (IP, domain, port, protocol), and volume/timing.
2. Check the destination against threat intelligence and domain age / reputation.
3. Determine whether the process is legitimate (signed, known, expected for that host).
4. Check for other hosts contacting the same destination.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Reconstruct the connection history: first seen, frequency, bytes in/out, regularity (beaconing interval).
2. Review the process tree: what launched the connecting process, what files it touched.
3. Correlate with DNS, proxy, and EDR logs for the same host and destination.
4. Determine what data, if any, left the network (volume, file access around the transfer).
5. Identify the infection or misconfiguration that caused the traffic.

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- Firewall / proxy / DNS logs for the destination
- EDR network and process telemetry
- NetFlow records for the host
- Threat-intelligence lookup results with timestamps
- Packet capture if available (store securely, limit retention)

## 13. Indicators of Compromise

- Destination IPs, domains, and ports
- JA3 / user-agent strings where available
- Process name, path, and hash making the connection
- Beaconing interval and byte patterns

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Legitimate cloud / SaaS applications using new IPs or CDNs
- Software updates, telemetry, or licence checks to vendor domains
- A new business application not yet allow-listed
- Backup or sync tools transferring large volumes off-hours

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Unusual outbound traffic] --> B{Destination threat-listed
or known C2?}
    B -->|Yes| C[SEV-1/2: isolate host, block dest]
    B -->|No| D{Process legitimate
and explained?}
    D -->|Yes| E[SEV-4: document, allow-list if approved]
    D -->|No| F[Investigate process + history]
    F --> G{Beaconing / data
transfer found?}
    G -->|Yes| H[Isolate, Playbook 12 if exfiltration]
    G -->|No| I[Monitor 72h, close or escalate]
```

## 16. Containment Procedure

- Block the destination IP or domain at the firewall and web proxy.
- Isolate the host via EDR and kill the process generating the traffic.
- If the traffic is on an unusual port, block that port at egress for the affected segment until the cause is known.
- Preserve firewall and proxy logs for the destination before any rule change overwrites them.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove the process / malware and persistence that generated the traffic.
- Remove any unauthorised software or configuration that caused the connection.

## 18. Recovery Procedure

- Confirm the host no longer contacts the destination after remediation.
- Restore the host to the network after SOC sign-off; monitor outbound traffic for 72 hours.

## 19. Escalation Requirements

Escalate to the SOC lead for server hosts, known-C2 destinations, large transfers, or multi-host scope. SEV-1 requires the incident commander.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Tell the host owner what was blocked and why in plain language. Notify the network team before blocking a destination that might be a shared business service.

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

- Move egress firewall rules toward deny-by-default with an allow-list; the destination in this incident should not have been reachable.
- Check proxy and firewall log retention — the investigation needed logs that were nearly gone.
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
