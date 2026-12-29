# Task 2 — Breaking the Service

## (a) GET /students/NOPE

Command:

Result:

Server error:

## (b) POST /students with body 5

Command:

Result:

Server error:

## (c) Mark with score "abc"

### Create student S1

Command:

Result:

### Create assessment A1

Command:

Result:

### POST mark with score "abc"

Command:

Result:

Server error:

### GET /students/S1

Command:

Result:

Server error:

## (d) Assessment total "0"

Command:

Result:

Server error:

### GET /report

Command:

Result:

Server error:

Why gradebook.json was deleted:

## (e) Mark for non-existent assessment

Command:

Result:

Server error:

Why gradebook.json was deleted again:

## Ruff Check

Command:

Result:

### Bare except lines
## (b) POST /students with body 5

Command:
curl.exe -i -X POST http://localhost:8000/students -H "Content-Type: application/json" --data "5"

Result:
No HTTP response. curl reported:
curl: (52) Empty reply from server

Server error:
Check the server terminal for the error/traceback caused by the invalid JSON body.
## (c) Mark with score "abc"

### Create student S1

Command:
curl.exe -i -X POST http://localhost:8000/students -H "Content-Type: application/json" --data-binary "@student.json"

Result:
HTTP 200 OK
{"error": "exists"}

S1 already existed in gradebook.json.

### Create assessment A1

Command:
curl.exe -i -X POST http://localhost:8000/assessments -H "Content-Type: application/json" --data-binary "@assessment.json"

Result:
HTTP 200 OK
{"id": "A1", "title": "Test", "weight": "100", "total": "100"}

### POST mark with score "abc"

Command:
curl.exe -i -X POST http://localhost:8000/marks -H "Content-Type: application/json" --data-binary "@mark.json"

Result:
HTTP 200 OK
{"error": "student required"}

Server error:
No server crash/error was observed.

### GET /students/S1

Command:
curl.exe -i http://localhost:8000/students/S1

Result:
HTTP 200 OK
{"id": "S1", "name": "Sara Ilyas", "joined": "2026-10-06 18:40:56.373157", "percentage": "0"} 
## (d) Assessment with total 0

Deleted gradebook.json and restarted the service to reset the stored data.

Created student S1.

Created assessment A0 with:
total = "0"

Added a mark:
student = S1
assessment = A0
score = "50"

Command:
curl.exe -i http://localhost:8000/report

Result:
curl: (52) Empty reply from server

Server error:
ZeroDivisionError: division by zero

The error occurred because pct() divides the score by the assessment total, and the total was 0.
## (e) Mark for non-existent assessment

Deleted gradebook.json and restarted the service.

Re-created student S1 because deleting the file cleared the stored data.

Posted a mark for assessment NOPE, which does not exist.

Command:
curl.exe -i -X POST http://localhost:8000/marks -H "Content-Type: application/json" --data-binary "@mark_missing.json"

Result:
HTTP/1.0 200 OK
{"ok": true}

The service incorrectly accepted the mark because it checks whether the student exists but does not check whether the assessment exists. 
<<<<<<< HEAD
# Lab 10 notes
=======
Bug	Cause	Fix	Test
Bug A – Trailing slash	Student endpoint does not correctly handle /students/S1/
>>>>>>> 9d8fc4c (Add bonus function with tests)

## Task 4: Git Bisect
First bad commit: 5a4b3f4839c84fec1e968a9241aead5472eed064 - Tidy can_sit_exam

# Task 6: Git Concepts and Code Review

## (a) How is merge different from rebase?

Merge combines changes from two branches and creates a merge commit when needed. Rebase moves commits onto another base commit, creating a cleaner, linear history with new commit hashes.

## (b) Why must you not rebase pushed commits?

Rebasing changes commit history and creates new commit hashes. If commits have already been pushed and shared, rebasing can cause conflicts and disrupt other developers who depend on the original history.

## (c) Why did the given ranking.py test pass although the code had problems?

The original test checked only normal input. It did not test edge cases such as zero marks, an empty class, or repeated calls to honour_list(). Therefore, the bugs remained undetected even though the test passed.

# Lab 11 notes

Python version: Python 3.14.7
pytest version: pytest 9.2.0

A classmate who installs `pytest` next month may get a different version because `pip install pytest` has no pin and always downloads the latest release available on PyPI at install time (along with newer versions of its transitive dependencies).

## Task 3: Locked Dependencies

Requested packages in `[project.optional-dependencies].dev`:
- `pytest` (`pytest==9.2.0`)
- `ruff` (`ruff==0.17.8`)
- `mypy` (`mypy==2.5.0`)
- `build` (`build==1.6.1`)

Two transitive packages in `requirements.txt` that were not requested directly:
- `pluggy` (`pluggy==1.7.0`, required by `pytest`)
- `iniconfig` (`iniconfig==2.3.1`, required by `pytest`)

## Task 4: Rebuild and Drift

Rebuilding `.venv` from `requirements.txt` and running `python lock.py` produced an empty `git diff requirements.txt`.

After installing `pytest==8.0.0` and running `python lock.py`, `git diff requirements.txt` showed:

```diff
-pytest==9.2.0
+pytest==8.0.0
```

After running `git checkout requirements.txt`, `python -m pip install -r requirements.txt`, and `python lock.py`, `git diff requirements.txt` was empty again.

## Task 5: Wheel Contents

Built artifacts in `dist/`:
- `gradebook_service-0.1.0-py3-none-any.whl`
- `gradebook_service-0.1.0.tar.gz`

Files inside `gradebook_service-0.1.0-py3-none-any.whl`:
- `attendance.py`
- `ranking.py`
- `result.py`
- `gradebook_service-0.1.0.dist-info/METADATA`
- `gradebook_service-0.1.0.dist-info/WHEEL`
- `gradebook_service-0.1.0.dist-info/top_level.txt`
- `gradebook_service-0.1.0.dist-info/RECORD`

Project files not inside the wheel:
- Tests and other folders: `tests/`, `test/`, `src/`, `gradebook-service/`
- Config, locking, and tooling files: `lock.py`, `requirements.txt`, `pyproject.toml`, `pytest.ini`, `ruff.toml`, `.gitignore`, `.gitattributes`
- Docs and data files: `README.md`, `NOTES.md`, `AI-USAGE.md`, `REVIEW.md`, `assessment.json`, `assessment0.json`, `mark.json`, `mark0.json`, `mark_missing.json`, `student.json`

Verification in `..\wheel-test`: `result.letter(70)` printed `B`.

Note: `export.py` is located inside the separate nested `gradebook-service/` Lab 9 repository (excluded by `ruff.toml`), so `py-modules` in `pyproject.toml` lists `["result", "attendance", "ranking"]`.

## Task 6: Lab 11 Questions

### (a) Range or pin — when do you use each?
Use **version ranges** (for example `pytest>=8`) in `pyproject.toml` to declare what versions the project is compatible with and accepts. Use **exact pins** (for example `pytest==9.2.0`) in the lockfile (`requirements.txt`) to record the exact versions of every direct and transitive package so anyone rebuilding the environment gets the same result every time.

### (b) Why is `requirements.txt` committed but `.venv` is not?
`requirements.txt` is a small, readable text file that lets Git track exact package versions and diffs across teammates and machines. `.venv` is a large, machine-specific folder containing installed binaries and paths tied to one computer and OS, and it can always be recreated from `requirements.txt`.

### (c) Why test the setup steps on a fresh copy?
Your existing working folder can hide missing dependencies, uncommitted files, cached artifacts, or already-installed packages that make the steps appear to work only on your machine. Testing on a fresh `git clone` proves that a teammate or server starting only from what is in the repository can follow `README.md` and run the tests successfully.

# Lab 12 notes

## Task 1: First Workflow
- Run name: `Lab 12 Task 1: add initial CI workflow and AI usage section` (workflow `CI`, run ID `52564547664`)
- Result: `success`
- Duration: `28s` total (`checks` job took `17s`; `pip install -r requirements.txt` took `8s`)

## Task 2: Quality Gates
- Run ID `52565569033` passed (`16s` job): `pytest`, `ruff check .`, and `mypy lock.py result.py attendance.py ranking.py tests` all green.

## Task 3: A Red Build
- Failed run on branch `bad` (`2235b0e`, run ID `52566690714`):
  - Failed step: `Run ruff check .`
  - Error lines:
    - `I001 [*] Import block is un-sorted or un-formatted` (`result.py:1:1`)
    - ``F401 [*] `os` imported but unused`` (`result.py:1:8`)
  - Earlier steps that passed: `Set up job`, `actions/checkout@v4`, `actions/setup-python@v5`, `python -m pip install -r requirements.txt`, `python -m pip install -e . --no-deps`, and `python -m pytest`.
  - `mypy` was skipped because GitHub Actions stops a job at the first failing step.
  - Why the job is red anyway: every quality gate step in the job must pass; one red gate fails the entire job so bad code cannot be merged.
- Fixed in `c6767f0` by removing the unused `import os` from `result.py` and pushing `bad` again.
- Fix run ID `52567901473` turned green (`success`).

## Task 4: Matrix
- Run ID `52569008356` (`b5f6f06`) ran all 3 matrix jobs and all passed:
  - `checks (3.11)`: `success` (`16s`)
  - `checks (3.12)`: `success` (`18s`)
  - `checks (3.13)`: `success` (`16s`)

## Task 5: Caching and Badge
- Added `cache: pip` under `actions/setup-python@v5` and the CI status badge to `README.md`.
- Time of `python -m pip install -r requirements.txt`:
  - First run with `cache: pip` (run ID `52572717397`, `9380e49`): `3.11` = `5s`, `3.12` = `5s`, `3.13` = `6s`
  - Second run (`Run CI again`, run ID `52573141624`, `bf35c79`): `3.11` = `4s`, `3.12` = `4s`, `3.13` = `6s`

## Task 6: Lab 12 Questions

### (a) What is a quality gate?
A quality gate is an automated check (such as `pytest`, `ruff check .`, or `mypy`) that must pass before code is accepted or merged. If a gate fails (turns red), it blocks merging until the issue is fixed.

### (b) What can a matrix find that one Python version cannot?
A matrix can catch version-specific bugs, syntax incompatibilities, deprecated/removed standard library features, or dependency wheels that fail to install on older or newer Python releases (for example, code that works on 3.12 but breaks on 3.11 or 3.13).

### (c) Why protect `main`?
Protecting `main` ensures no one (including admins) can push broken code directly or merge a pull request whose required checks are failing. Every change must go through a pull request and pass CI first, keeping `main` always in a working, deployable state.
