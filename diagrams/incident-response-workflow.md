# Incident Response Workflow

## High-Level Flow (NIST SP 800-61 Rev. 3)

```mermaid
flowchart TD
    A[Preparation: playbooks, tooling, contacts, baselines] --> B[Detection & Analysis: alert triaged, severity set]
    B --> C{Confirmed incident?}
    C -->|No — false positive| D[Document evidence, close, tune detection]
    C -->|Yes| E[Containment: short-term — stop the spread]
    E --> F[Containment: long-term — keep the business running safely]
    F --> G[Eradication: remove the cause and persistence]
    G --> H[Recovery: restore from clean sources, verify]
    H --> I[Post-Incident Activity: lessons learned, playbook & detection updates]
    I --> A
```

## Alert-to-Closure Flow (analyst view)

```mermaid
flowchart TD
    A[Alert arrives: SIEM / EDR / gateway / IdP / user report] --> B[Open ticket from templates/incident-ticket.md]
    B --> C[Pick the matching playbook]
    C --> D[Triage — playbook section 10]
    D --> E[Set severity — severity-matrix.md]
    E --> F[Investigate — sections 11–14]
    F --> G{Malicious?}
    G -->|No| H[Record false-positive evidence, close]
    G -->|Yes| I[Contain — section 16, within authorisation]
    I --> J[Eradicate — section 17]
    J --> K[Recover — section 18]
    K --> L[Preserve evidence throughout — section 21]
    L --> M[Lessons learned — sections 22–23]
    M --> N[Executive report if SEV-1/2 — templates/executive-incident-report.md]
```

## Human Approval Points

```mermaid
flowchart LR
    A[Analyst action] --> B{Needs approval?}
    B -->|Workstation isolation, indicator block, standard-user session revoke| C[Proceed — log it]
    B -->|Server isolation, privileged-account disable, service outage| D[SOC Lead / Incident Commander approval]
    D --> E[Proceed — record approver + time]
```

Approval rules are defined in `escalation-matrix.md` and repeated in section 16
of every playbook. No automated tool in this portfolio takes containment action
on its own.
