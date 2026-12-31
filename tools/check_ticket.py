"""Check a tabletop handoff for an incident owner, evidence and escalation."""
import argparse
import json
import re
from pathlib import Path

ROUTES = {
    "SEV-1": {"soc_lead", "incident_commander", "ciso"},
    "SEV-2": {"soc_lead", "service_owner"},
    "SEV-3": {"soc_lead"},
    "SEV-4": set(),
}
STATES = {"Open", "Investigating", "Contained", "Eradicated", "Recovering", "Closed"}


def valid_text(value):
    return isinstance(value, str) and bool(value.strip())


def validate(ticket):
    if not isinstance(ticket, dict):
        return ["expected a ticket object"]
    errors = []
    if not re.fullmatch(r"INC-[0-9]{4}-[0-9]{4}", str(ticket.get("id"))):
        errors.append("id must match INC-YYYY-NNNN")
    for key in ("owner", "summary", "severity_reason"):
        if not valid_text(ticket.get(key)):
            errors.append(f"missing {key}")
    evidence = ticket.get("evidence")
    if not isinstance(evidence, list) or not evidence or not all(map(valid_text, evidence)):
        errors.append("provide evidence references")
    state = ticket.get("status")
    if not valid_text(state) or state not in STATES:
        errors.append("invalid status")
    action = "closure_reason" if state == "Closed" else "next_action"
    if not valid_text(ticket.get(action)):
        errors.append(f"missing {action}")
    severity = ticket.get("severity")
    notified = ticket.get("notified", [])
    if not valid_text(severity) or severity not in ROUTES:
        errors.append("invalid severity")
    elif not isinstance(notified, list) or not all(map(valid_text, notified)):
        errors.append("notified must list role names")
    else:
        for role in sorted(ROUTES[severity].difference(notified)):
            errors.append(f"missing notification record for {role}")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticket", type=Path)
    args = parser.parse_args(argv)
    try:
        ticket = json.loads(args.ticket.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print(f"Cannot load ticket: {exc}")
        return 2
    errors = validate(ticket)
    for error in errors:
        print(f"FAIL  {error}")
    if errors:
        return 1
    print(f"PASS  {ticket['id']}  {ticket['severity']}  {ticket['status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
