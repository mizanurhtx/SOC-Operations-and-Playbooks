"""Tests for tools/playbook_check.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

import playbook_check

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write_playbook(tmp_path, sections):
    path = tmp_path / "playbook.md"
    path.write_text("\n".join(f"## {n}. {t}\nContent" for n, t in sections) + "\n")
    return str(path)


def test_required_sections_list_has_24_entries():
    assert len(playbook_check.REQUIRED_SECTIONS) == 24
    numbers = [n for n, _ in playbook_check.REQUIRED_SECTIONS]
    assert numbers == list(range(1, 25))


def test_good_playbook_passes(tmp_path):
    path = write_playbook(tmp_path, playbook_check.REQUIRED_SECTIONS)
    assert playbook_check.check_file(path) == []


def test_missing_sections_reported(tmp_path):
    sections = [s for s in playbook_check.REQUIRED_SECTIONS if s[0] not in (7, 22)]
    problems = playbook_check.check_file(write_playbook(tmp_path, sections))
    assert any("missing section: ## 7. Severity Classification" in p for p in problems)
    assert any("missing section: ## 22. Lessons Learned" in p for p in problems)


def test_wrong_title_reported(tmp_path):
    sections = [(n, "Wrong Title" if n == 4 else t)
                for n, t in playbook_check.REQUIRED_SECTIONS]
    problems = playbook_check.check_file(write_playbook(tmp_path, sections))
    assert len(problems) == 1
    assert "section 4 is titled 'Wrong Title', expected 'Objective'" in problems[0]


def test_duplicate_heading_reported(tmp_path):
    sections = playbook_check.REQUIRED_SECTIONS + [(10, "Initial Alert Triage")]
    problems = playbook_check.check_file(write_playbook(tmp_path, sections))
    assert any("duplicate heading: ## 10." in p for p in problems)


def test_real_playbooks_pass():
    for name in sorted(os.listdir(os.path.join(REPO_ROOT, "playbooks"))):
        path = os.path.join(REPO_ROOT, "playbooks", name)
        assert playbook_check.check_file(path) == [], name


def test_main_exit_codes(tmp_path, capsys):
    good = write_playbook(tmp_path, playbook_check.REQUIRED_SECTIONS)
    assert playbook_check.main([str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "1/1 playbooks passed" in out

    bad_sections = [s for s in playbook_check.REQUIRED_SECTIONS if s[0] != 16]
    bad = tmp_path / "broken.md"
    bad.write_text("\n".join(f"## {n}. {t}" for n, t in bad_sections) + "\n")
    assert playbook_check.main([str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "FAIL broken.md" in out
    assert "missing section: ## 16. Containment Procedure" in out


def test_out_of_order_and_empty_sections(tmp_path):
    path = write_playbook(tmp_path, reversed(playbook_check.REQUIRED_SECTIONS))
    with open(path, "a") as stream:
        stream.write("## 25. Blank\n")
    errors = playbook_check.check_file(path)
    assert "empty section: 25" in errors
    assert "numbered sections are out of order" in errors
