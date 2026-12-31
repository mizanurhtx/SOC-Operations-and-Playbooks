import json
from pathlib import Path

from tools.check_ticket import main, validate

SAMPLE = Path(__file__).resolve().parents[1] / "cases" / "handoff.json"


def test_handoff_and_escalation():
    assert main([str(SAMPLE)]) == 0
    ticket = json.loads(SAMPLE.read_text())
    ticket["severity"] = "SEV-1"
    assert len(validate(ticket)) == 2
    ticket["notified"] += ["incident_commander", "ciso"]
    assert validate(ticket) == []
    ticket["status"] = "Closed"
    assert validate(ticket) == ["missing closure_reason"]


def test_invalid_ticket_types_and_exit_codes(tmp_path):
    path = tmp_path / "ticket.json"
    path.write_text("{")
    assert main([str(path)]) == 2
    path.write_text('{"severity": [], "status": {}, "notified": [{}]}')
    assert main([str(path)]) == 1
    assert validate([])
