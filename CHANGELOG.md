# Changelog

All notable changes to this repository are documented here. Dates are in
`YYYY-MM-DD` format.

## [Unreleased]

- `tools/playbook_check.py` + `tests/test_playbook_check.py` (7 tests):
  validates all 24 sections in every playbook.
- `tools/check_structure.py` and `.github/workflows/ci.yml`: structure check
  on every push and pull request.
- `.markdownlint.json`: MD013 (80-char line limit) and MD060 (table pipe
  spacing) disabled — tables and source URLs do not fit 80 columns.
- Playbooks: §16 now has incident-specific containment steps (it previously
  held only the authorisation rule); §17/§18 rewritten as plain bullets
  (they were rendered as a Python list); §23 gains incident-specific
  recommendations.
- Fixed the `markdown-lint` workflow: its placeholder grep matched the
  repo's own README and TESTING.md, so it failed on every run.

## [1.0.0] — 2026-12-01

### Added

- 12 incident response playbooks (01–12), each with all 24 required sections,
  MITRE ATT&CK Enterprise mappings, and Mermaid decision trees.
- `severity-matrix.md` and `escalation-matrix.md`.
- 5 templates: incident ticket, investigation checklist, evidence collection,
  incident timeline, executive incident report.
- 3 synthetic sample cases with timelines.
- `diagrams/incident-response-workflow.md`.
- README, LICENSE (MIT), SECURITY.md, CONTRIBUTING.md, SOURCES.md, TESTING.md.
- GitHub Actions Markdown-lint workflow, `.gitignore`, `.editorconfig`.
