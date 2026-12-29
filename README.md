# gradebook-service

![CI](https://github.com/Sarailyass/software-construction-lab/actions/workflows/ci.yml/badge.svg)

Student gradebook service for the Software Construction & Development lab.

## Setup

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install -e . --no-deps
python -m pytest
```

On Linux and macOS, replace the activation command with `source .venv/bin/activate`.
If PowerShell blocks the activation script, run `.venv\Scripts\python` instead of `python`.
