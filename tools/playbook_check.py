#!/usr/bin/env python3
"""Check every playbook has all 24 required sections.

Each playbook in playbooks/ follows the same 24-section structure
(Document Title through References). This script reads the `## N. Title`
headings from each file and reports anything missing, mis-titled, or
duplicated, so a half-finished edit gets caught before review.

Usage:
    python3 tools/playbook_check.py                 # check playbooks/
    python3 tools/playbook_check.py playbooks/01-phishing-email-investigation.md
    python3 tools/playbook_check.py some/other/dir

Exit code 0 when every file passes, 1 when any file has a problem.
"""
import argparse
import os
import re
import sys

HEADING_RE = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$")

# The 24 headings, in order, exactly as they appear in the playbooks.
REQUIRED_SECTIONS = [
    (1, "Document Title"),
    (2, "Version"),
    (3, "Last Reviewed Date"),
    (4, "Objective"),
    (5, "Scope"),
    (6, "Incident Description"),
    (7, "Severity Classification"),
    (8, "MITRE ATT&CK Mapping"),
    (9, "Detection Sources"),
    (10, "Initial Alert Triage"),
    (11, "Investigation Procedure"),
    (12, "Evidence Collection"),
    (13, "Indicators of Compromise"),
    (14, "False-Positive Considerations"),
    (15, "Investigation Decision Tree"),
    (16, "Containment Procedure"),
    (17, "Eradication Procedure"),
    (18, "Recovery Procedure"),
    (19, "Escalation Requirements"),
    (20, "Communication Requirements"),
    (21, "Evidence Preservation"),
    (22, "Lessons Learned"),
    (23, "Post-Incident Recommendations"),
    (24, "References"),
]

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_headings(path):
    """Return a list of (number, title) for each `## N. Title` heading."""
    headings = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            match = HEADING_RE.match(line.rstrip("\n"))
            if match:
                headings.append((int(match.group(1)), match.group(2)))
    return headings


def check_file(path):
    """Return a list of problems found in one playbook file (empty = pass)."""
    headings = read_headings(path)
    problems = []
    numbers = [number for number, _ in headings]
    if numbers != sorted(numbers):
        problems.append("numbered sections are out of order")
    if set(numbers) - dict(REQUIRED_SECTIONS).keys():
        problems.append("unexpected section number")
    with open(path, encoding="utf-8") as stream:
        section = None
        for line in stream:
            match = HEADING_RE.match(line)
            if match:
                if section is not None:
                    problems.append(f"empty section: {section}")
                section = match.group(1)
            elif line.strip():
                section = None
        if section is not None:
            problems.append(f"empty section: {section}")
    seen = {}
    for number, title in headings:
        if number in seen:
            problems.append(f"duplicate heading: ## {number}. {title}")
        seen[number] = title
    for number, title in REQUIRED_SECTIONS:
        if number not in seen:
            problems.append(f"missing section: ## {number}. {title}")
        elif seen[number] != title:
            problems.append(
                f"section {number} is titled '{seen[number]}', expected '{title}'"
            )
    return problems


def collect_files(target):
    if os.path.isfile(target):
        return [target]
    return sorted(
        os.path.join(target, name)
        for name in os.listdir(target)
        if name.endswith(".md")
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check playbooks have all 24 required sections."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=os.path.join(REPO_ROOT, "playbooks"),
        help="playbook file or directory to check (default: playbooks/)",
    )
    args = parser.parse_args(argv)
    files = collect_files(args.target)
    if not files:
        print(f"no .md files found under {args.target}")
        return 1
    failed = 0
    for path in files:
        problems = check_file(path)
        name = os.path.basename(path)
        if problems:
            failed += 1
            print(f"FAIL {name}")
            for problem in problems:
                print(f"     - {problem}")
        else:
            print(f"OK   {name}")
    print(f"{len(files) - failed}/{len(files)} playbooks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
