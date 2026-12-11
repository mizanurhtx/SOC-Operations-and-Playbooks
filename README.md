# SOC Operations and Incident Response Playbooks

When an analyst opens a phishing ticket, the next decision is whether to close it, collect more evidence, or escalate. This playbook library gives analysts a consistent way to make and document that call.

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
