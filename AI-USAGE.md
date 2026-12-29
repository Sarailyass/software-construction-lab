# AI Usage

## Lab 10
AI assistance was used to understand Git commands, review code, troubleshoot errors, and understand software testing. All code was reviewed and tested before committing.

## Lab 11 - Reproducible Builds
- Generated: Cleaned up `.gitignore`, `.gitattributes`, and `AI-USAGE.md` formatting; added `pyproject.toml`, `README.md` setup instructions, and `NOTES.md` entries for Python/pytest versions, dependency drift, wheel contents, and Lab 11 answers.
- Checked: Recreated `.venv`, ran `pytest`, `python lock.py`, `git diff requirements.txt`, drift and rollback with `pytest==8.0.0`, `python -m build`, wheel inspection and clean-environment install in `..\wheel-test`, `ruff check .`, `mypy`, merge to `main`, and clean clone test in `..\fresh`.
- Rejected: PowerShell here-string literals accidentally appended to `.gitignore` and `AI-USAGE.md`, the placeholder `your-username/gradebook-service.git` remote URL, and adding a missing root `export.py` entry to `py-modules` because `export.py` resides in the separate nested `gradebook-service/` Lab 9 repository.
