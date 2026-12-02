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

Real logs from GitHub Actions runs are archived in `docs/logs/`:

- [Passing Run Log](docs/logs/pass-run.txt) (`46826936753`)
- [Cached Re-Run Log](docs/logs/cache-run.txt) (`46826936753`)
- [Failing Run Log](docs/logs/fail-run.txt) (`46827424815`)
- [PR Blocked Evidence](docs/logs/pr-blocked.txt) — [Open Failing PR #2](https://github.com/jaiakash1656/Automated-Multi-Version-CI-Testing-Pipeline/pull/2)

### Passing Run Excerpt (Python 3.10, 3.11, 3.12 + CI Gate)

```text
test (py3.12)	Run tests with Pytest	2026-12-02T06:44:04.1586933Z ============================== 7 passed in 0.06s ===============================
test (py3.11)	Run tests with Pytest	2026-12-02T06:44:12.5240658Z ============================== 7 passed in 0.05s ===============================
test (py3.10)	Run tests with Pytest	2026-12-02T06:44:07.4388471Z ============================== 7 passed in 0.04s ===============================
✓ test (py3.12) in 9s
✓ test (py3.11) in 19s
✓ test (py3.10) in 13s
✓ CI Gate in 3s
```

### Cache-Hit Excerpt

```text
test (py3.12)	Set up Python 3.12	2026-12-02T06:45:10.6713800Z Cache restored successfully
test (py3.11)	Set up Python 3.11	2026-12-02T06:45:21.6204314Z Cache restored successfully
test (py3.10)	Set up Python 3.10	2026-12-02T06:45:15.4582195Z Cache restored successfully
```

### Failing Run & PR-Blocked Excerpt

```text
test (py3.12)	Run tests with Pytest	2026-12-02T06:47:47.9947753Z FAILED tests/test_calculator.py::test_add - assert 5 == 6
test (py3.12)	Run tests with Pytest	2026-12-02T06:47:47.9948583Z ========================= 1 failed, 6 passed in 0.05s ==========================
test (py3.12)	Run tests with Pytest	2026-12-02T06:47:48.0223904Z ##[error]Process completed with exit code 1.
```

PR #2 (`mergeStateStatus: BLOCKED`) remains open and unmerged because `CI Gate` and all matrix jobs failed.

### Screenshots

#### Passing Multi-Version Matrix & CI Gate (`main`)
![Passing CI Matrix and CI Gate](docs/screenshots/ci-passing-matrix.png)

#### Failing Run Exiting with Code 1 (`demo/failing-test`)
![Failing CI Run](docs/screenshots/ci-failing-run.png)

#### Open Blocked Pull Request (#2)
![Blocked Pull Request #2](docs/screenshots/pr-blocked.png)
