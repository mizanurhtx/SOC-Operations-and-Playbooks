# Contributing

Contributions that improve accuracy, clarity, or usefulness are welcome.

## Ground rules

1. **Accuracy first.** Do not add a technical claim, command, API endpoint,
   product feature, or detection without an authoritative source. Add the source
   to `SOURCES.md` with publisher, URL, relevant section, and verification date.
2. **No invented results.** Do not add test results, screenshots, or performance
   figures that were not actually produced. State what was measured and how.
3. **Synthetic data only.** No real logs, credentials, personal data, or employer
   information — ever.
4. **Defensive purpose only.** No malware, exploits, credential theft, or
   evasion techniques.
5. **Honest status.** If something is documentation only, simulated, or planned,
   say so. Do not upgrade a status without evidence.

## How to contribute

1. Open an issue describing the change, or fork the repository and open a pull
   request against `main`.
2. Keep changes focused: one playbook, detection, tool, or document per PR.
3. Use clear commit messages:
   - `feat: …` — new content or functionality
   - `docs: …` — documentation improvements
   - `test: …` — tests
   - `fix: …` — corrections
   - `security: …` — security improvements
4. Run the repository's checks before submitting (see its `TESTING.md`).

## Style

- Clear, technical, concise, professional writing.
- Markdown: ATX headings, fenced code blocks with a language tag.
- Mermaid diagrams must render — keep syntax simple and validate fences.
- Python (where applicable): PEP 8, type hints, docstrings, `pytest`, Ruff, Bandit.
