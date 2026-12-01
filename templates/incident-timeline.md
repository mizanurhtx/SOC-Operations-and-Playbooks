# Incident Timeline

Incident: INC-YYYY-NNNN — [title]
All times in UTC. Use 24-hour format. Record the source of each entry.

| Time (UTC) | Event | Source | Analyst notes |
|---|---|---|---|
| YYYY-MM-DD HH:MM | [e.g. Phishing email delivered to 14 mailboxes] | Email gateway | |
| YYYY-MM-DD HH:MM | [e.g. First user click recorded] | Gateway click tracking | |
| YYYY-MM-DD HH:MM | [e.g. Credential submitted from 203.0.113.45] | IdP sign-in log | |
| YYYY-MM-DD HH:MM | [e.g. SOC alert acknowledged] | SIEM / ticket | |
| YYYY-MM-DD HH:MM | [e.g. Host isolated via EDR] | EDR console | |

## Guidance

- Build the timeline as the investigation proceeds; do not reconstruct it from
  memory at the end.
- Include attacker actions, detection events, and response actions in one timeline.
- Mark uncertain times as approximate and say why.
- The timeline is the basis for the root-cause analysis and the executive report.
