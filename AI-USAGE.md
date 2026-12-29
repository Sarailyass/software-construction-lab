# AI Usage

## Lab 10
AI assistance was used to understand Git commands, review code, troubleshoot errors, and understand software testing. All code was reviewed and tested before committing.

## Lab 11 - Reproducible Builds
- Generated: Cleaned up `.gitignore`, `.gitattributes`, and `AI-USAGE.md` formatting; added `pyproject.toml`, `README.md` setup instructions, and `NOTES.md` entries for Python/pytest versions, dependency drift, wheel contents, and Lab 11 answers.
- Checked: Recreated `.venv`, ran `pytest`, `python lock.py`, `git diff requirements.txt`, drift and rollback with `pytest==8.0.0`, `python -m build`, wheel inspection and clean-environment install in `..\wheel-test`, `ruff check .`, `mypy`, merge to `main`, and clean clone test in `..\fresh`.
- Rejected: PowerShell here-string literals accidentally appended to `.gitignore` and `AI-USAGE.md`, the placeholder `your-username/gradebook-service.git` remote URL, and adding a missing root `export.py` entry to `py-modules` because `export.py` resides in the separate nested `gradebook-service/` Lab 9 repository.

## Lab 12 - Continuous Integration
- Generated: GitHub Actions workflow `.github/workflows/ci.yml` (initial test job, `ruff` and `mypy` quality gates, Python 3.11/3.12/3.13 matrix, and `cache: pip`), README CI status badge, and `NOTES.md` entries for Lab 12 run timings, failed build evidence, and questions.
- Checked: Ran `pytest`, `ruff check .`, and `mypy lock.py result.py attendance.py ranking.py tests` locally before pushing; verified GitHub Actions runs on `ci` and `bad` branches (including the intentional unused `import os` failure and fix), matrix jobs, and cache timing comparison via the GitHub Actions API/page.
- Rejected: Including missing root `export.py` in the CI `mypy` command because `export.py` resides in the separate nested `gradebook-service/` Lab 9 repository (excluded by `ruff.toml`).
