# Automated Multi-Version CI Testing Pipeline

[![CI](https://github.com/jaiakash1656/Automated-Multi-Version-CI-Testing-Pipeline/actions/workflows/test.yml/badge.svg)](https://github.com/jaiakash1656/Automated-Multi-Version-CI-Testing-Pipeline/actions/workflows/test.yml)

Automated continuous integration (CI) pipeline using GitHub Actions to validate formatting, linting, and unit tests across multiple Python versions.

## Features

- **Multi-Version Matrix**: Runs on Python `3.10`, `3.11`, and `3.12` (`fail-fast: false`).
- **Fast Caching & Concurrency**: Caches `pip` dependencies keyed on `requirements-dev.txt` and cancels stale in-progress runs per branch.
- **Automated Quality Checks**:
  - Formatting check with `black --check --diff .`
  - Lint validation with `flake8 .`
  - Unit tests and coverage with `pytest -v --cov=app --cov-report=term-missing`
- **CI Gate & Branch Protection**: A `CI Gate` job aggregates all matrix results and blocks pull requests from merging if any check fails.

## Local Usage

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

black --check .
flake8 .
pytest -v --cov=app --cov-report=term-missing
```

## Pipeline Overview

1. **Trigger**: Runs automatically on `push` and `pull_request` events targeting `main`.
2. **`test` Matrix Job**: Provisions Ubuntu runners for Python `3.10`, `3.11`, and `3.12`, restores the `pip` cache, installs `requirements-dev.txt`, and executes Black, Flake8, and Pytest.
3. **`CI Gate` Job**: Runs after `test` (`if: always()`), exiting with code `1` if `needs.test.result != 'success'`. Branch protection requires `CI Gate` to pass before any PR can merge into `main`.

## Execution Logs

_Execution logs and PR-blocking evidence will be embedded here after CI verification._
