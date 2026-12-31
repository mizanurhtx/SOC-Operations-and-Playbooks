# SOC Operations and Incident Response Playbooks

When an analyst opens a phishing ticket, the next decision is whether to close it, collect more evidence, or escalate. This playbook library gives analysts a consistent way to make and document that call.

## Practice a shift handoff

Run `python tools/check_ticket.py cases/handoff.json`. The synthetic SEV-2 ticket passes. In a copy, change the severity to SEV-1 and rerun the command with the new path. The checker should flag two missing notification records, one for the incident commander and one for the CISO.

The [example handoff](cases/handoff.json) extends Case 01 for practice. Document the evidence, owner and next action. A closed ticket needs a closure reason. Exit codes are 0 for complete, 1 for incomplete and 2 for unreadable input. This local exercise checks the minimum fields and roles. Review the full matrix for conditional notifications such as legal or privacy. It never contacts anyone.

## Walkthrough

Read the [phishing case](cases/case-01-phishing-credential-harvest.md) alongside the [phishing playbook](playbooks/01-phishing-email-investigation.md). Record the indicators and affected accounts in the [incident ticket](templates/incident-ticket.md), then use the [severity](severity-matrix.md) and [escalation](escalation-matrix.md) matrices to justify the handoff.

Run these commands from the repository root with a Python virtual environment active.

```bash
python -m pip install -r requirements-dev.txt
python tools/playbook_check.py
```

## Validation and scope

The library covers 12 incident types and includes evidence handling, approval boundaries, and closure criteria. The checker validates document structure. The scenarios are synthetic and the procedures require local approval paths and tooling before operational use.

[Testing notes](TESTING.md) · [CI runs](https://github.com/mizanurhtx/SOC-Operations-and-Playbooks/actions) · [Sources](SOURCES.md) · [License](LICENSE)
