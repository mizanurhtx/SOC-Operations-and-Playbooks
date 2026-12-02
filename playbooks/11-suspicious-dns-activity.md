# Suspicious DNS Activity

| Field | Value |
|---|---|
| **Version** | 1.0 |
| **Last reviewed** | 2026-12-01 |
| **Owner** | SOC Team |
| **Classification** | Internal — SOC use |
| **Status** | Documentation only — reviewed, not tested in a production incident |

> **Note on status.** This playbook is a documented procedure based on NIST SP 800-61 Rev. 3, the NIST CSF 2.0, MITRE ATT&CK, and CIS Controls v8.1. It has been reviewed for technical accuracy against the sources listed in section 24 and in `../SOURCES.md`, but it has not been exercised in a live incident. Treat it as a starting procedure and adapt it to your environment, tooling, and authorisation model before use.

## 1. Document Title

Suspicious DNS Activity

## 2. Version

1.0 — last reviewed 2026-12-01.

## 3. Last Reviewed Date

2026-12-01

## 4. Objective

Investigate anomalous DNS queries that may indicate command-and-control, DNS tunnelling, data exfiltration, or access to malicious infrastructure.

## 5. Scope

In scope: DNS queries from endpoints and servers to suspicious, newly-registered, high-entropy, or threat-listed domains; abnormal query volumes and types. Out of scope: general web-filtering policy violations with no security indicator (handled by acceptable-use process).

## 6. Incident Description

DNS logs show queries to a domain with poor reputation, a newly-registered domain, a high-entropy / algorithmically-generated subdomain pattern, an unusual query type (TXT, NULL) at volume, or a sudden spike in queries from a host.

## 7. Severity Classification

| SEV-1 (Critical) | DNS tunnelling / exfiltration pattern confirmed, or queries to known C2 from a server. |
| SEV-2 (High) | Queries to a threat-listed domain from a workstation with other suspicious indicators. |
| SEV-3 (Medium) | Single suspicious domain with no other indicators. |
| SEV-4 (Low) | Explained by a legitimate service (e.g. a CDN or software-update domain). |

Severity definitions follow the severity matrix in `../severity-matrix.md`. When in doubt, classify one level higher and let the SOC lead downgrade it.

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique Name |
|---|---|
| T1071.004 | Application Layer Protocol: DNS |
| T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol |
| T1568.002 | Dynamic Resolution: Domain Generation Algorithms |
| T1105 | Ingress Tool Transfer |

Mapping is to MITRE ATT&CK Enterprise. Technique IDs were verified against attack.mitre.org (verification date 2026-12-01). The mapping describes the adversary behaviour this playbook addresses; a single incident may involve additional techniques.

## 9. Detection Sources

- DNS security solution (e.g. Cisco Umbrella) block / alert for a malicious domain
- SIEM rule: high-entropy subdomain, DGA pattern, or TXT-query volume spike
- EDR alert for a process making direct DNS queries bypassing the resolver
- Threat-intelligence match on a queried domain

## 10. Initial Alert Triage

1. Identify the querying host, process, user, domain, query type, and volume.
2. Check the domain: age, reputation, threat-intelligence verdict, and whether it resolves.
3. Determine whether the querying process is legitimate.
4. Check for other hosts querying the same domain.

**Triage target:** acknowledge the alert within 15 minutes during business hours; classify severity within 1 hour.

## 11. Investigation Procedure

1. Analyse the query pattern: frequency, subdomain entropy, query types, response sizes — tunnelling shows long, high-entropy subdomains and large TXT responses.
2. Correlate with proxy / firewall logs: did the host also connect to the resolved IP?
3. Review the host's process tree and recent file / network activity in EDR.
4. Determine the cause: malware, misconfigured software, or a legitimate service.
5. Estimate data volume if tunnelling is suspected (query count x payload size).

Record every step, finding, and timestamp in the incident ticket as you go. Do not rely on memory.

## 12. Evidence Collection

- DNS query logs for the host and domain (full window)
- Domain registration / reputation lookup results with timestamps
- EDR process and network telemetry for the querying host
- Proxy / firewall logs for the resolved IPs
- Packet capture if available

## 13. Indicators of Compromise

- Suspicious domains and subdomains
- Resolved IPs
- Query patterns (type, entropy, frequency)
- Process name and hash making the queries

> IOCs are incident-specific. The items above are the *types* of indicator to collect for this incident class. Confirmed IOCs for a real incident belong in the ticket and in the detection / blocklist workflow, not in this playbook.

## 14. False-Positive Considerations

- Content-delivery and software-update domains with long generated subdomains
- Security tools and browsers performing DNS prefetching
- Legitimate DNS-based services (e.g. email authentication lookups, DNS-based blocklists)

Before closing as a false positive, record the evidence that explains the activity and the name of the person who confirmed it.

## 15. Investigation Decision Tree

```mermaid
flowchart TD
    A[Suspicious DNS] --> B{Domain threat-listed
or DGA / tunnelling pattern?}
    B -->|Yes| C[Block domain, isolate host if needed]
    B -->|No| D{Process legitimate
and explained?}
    D -->|Yes| E[SEV-4: document, close]
    D -->|No| F[EDR review of host]
    F --> G{Malware / exfiltration
evidence?}
    G -->|Yes| H[SEV-1/2: Playbook 03 or 12]
    G -->|No| I[Monitor 72h, close]
```

## 16. Containment Procedure

- Block the queried domain at the DNS filter and web proxy.
- Isolate the host via EDR and kill the process making the queries.
- Flush the DNS cache on the host so a cached answer does not keep the connection alive.
- Check other hosts for the same queries — DNS tunnelling is rarely a single-host problem.

**Authorisation rule:** an analyst may isolate a single standard workstation and block a known-malicious indicator. Isolating a server, disabling a privileged account, taking a service offline, or blocking a shared business service requires SOC-lead (or incident-commander) approval. Record the approver and time in the ticket.

## 17. Eradication Procedure

- Remove the malware or misconfigured software causing the queries.
- Remove any persistence found on the host.

## 18. Recovery Procedure

- Confirm DNS queries to the domain stop after remediation.
- Restore the host to the network after SOC sign-off; monitor DNS activity for 72 hours.

## 19. Escalation Requirements

Escalate to the SOC lead for tunnelling / exfiltration patterns, server hosts, or multi-host scope. SEV-1 requires the incident commander.

Escalation contacts and timeframes are defined in `../escalation-matrix.md`.

## 20. Communication Requirements

Notify the host owner in plain language. Notify the network / DNS team before blocking a domain that could be a shared service.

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

- Confirm DNS query logging covers all hosts, including those using public resolvers that bypass internal DNS.
- Tune the long-label DNS detection: record what normal looks like before raising the threshold.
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
