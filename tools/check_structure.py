#!/usr/bin/env python3
"""Check every playbook in playbooks/ has all 24 required sections.

This is a structure check only. It does not judge whether a playbook is
correct, complete in substance, or usable in a live incident — the
playbooks are documentation, reviewed but not exercised in a live
incident (see TESTING.md). What it does catch: a section accidentally
deleted, renamed, or reordered during an edit.

Usage:
    python tools/check_structure.py
Exit code 0 when every playbook matches, 1 otherwise.
"""

import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAYBOOKS_DIR = os.path.join(BASE, "playbooks")

# The 24 sections, in order. Keep in sync with the playbook template.
EXPECTED = [
    "## 1. Document Title",
    "## 2. Version",
    "## 3. Last Reviewed Date",
    "## 4. Objective",
    "## 5. Scope",
    "## 6. Incident Description",
    "## 7. Severity Classification",
    "## 8. MITRE ATT&CK Mapping",
    "## 9. Detection Sources",
    "## 10. Initial Alert Triage",
    "## 11. Investigation Procedure",
    "## 12. Evidence Collection",
    "## 13. Indicators of Compromise",
    "## 14. False-Positive Considerations",
    "## 15. Investigation Decision Tree",
    "## 16. Containment Procedure",
    "## 17. Eradication Procedure",
    "## 18. Recovery Procedure",
    "## 19. Escalation Requirements",
    "## 20. Communication Requirements",
    "## 21. Evidence Preservation",
    "## 22. Lessons Learned",
    "## 23. Post-Incident Recommendations",
    "## 24. References",
]


def headings(path):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.startswith("## ")]


def main():
    files = sorted(
        f for f in os.listdir(PLAYBOOKS_DIR) if f.endswith(".md")
    )
    if len(files) != 12:
        print(f"FAIL: expected 12 playbooks in playbooks/, found {len(files)}")
        return 1

    failures = 0
    for name in files:
        path = os.path.join(PLAYBOOKS_DIR, name)
        found = headings(path)
        if found == EXPECTED:
            print(f"OK   {name} ({len(found)} sections)")
            continue
        failures += 1
        missing = [h for h in EXPECTED if h not in found]
        extra = [h for h in found if h not in EXPECTED]
        print(f"FAIL {name}")
        for h in missing:
            print(f"     missing section: {h}")
        for h in extra:
            print(f"     unexpected section: {h}")
        if not missing and not extra:
            print("     sections present but in the wrong order")

    if failures:
        print(f"\n{failures} playbook(s) failed the structure check.")
        return 1
    print(f"\nAll {len(files)} playbooks have the 24 required sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
