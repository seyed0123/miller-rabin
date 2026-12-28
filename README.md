# Probabilistic Primality Testing Laboratory

A Persian-language university assignment for implementing the **Fermat** and **Miller–Rabin** primality tests, studying one-sided error, analyzing Carmichael numbers, and comparing execution time. The web interface is Persian and right-to-left; all computations are performed in Python.

## Assignment Statement

The complete assignment statement, function contracts, required files, test expectations, report requirements, and grading rubric are in this [file](docs/assignment.fa.pdf)


## Installation

Run from the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -e .
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Running the Web Interface

```bash
python -m backend.app
```

Then open <http://127.0.0.1:5000> in a browser. The same Flask server serves both the frontend and the API

## Running Tests

```bash
python -m pytest -ra
```

This runs the test suite against the implementation in `src/primality/`. The tests cover Fermat and Miller–Rabin results, validation rules, modular arithmetic helpers, trace events, early stopping, reproducibility with fixed seeds, edge cases, and the HTTP API.

## Project Structure

```text
.
├── README.md
├── requirements.txt
├── pyproject.toml
├── docs/
│   ├── preamble.tex        # Shared LaTeX template and Vazirmatn font setup
│   └── assignment.fa.tex   # Single assignment statement and run guide
├── src/primality/
│   ├── __init__.py
│   ├── fermat.py           # fermat_test
│   ├── miller_rabin.py     # miller_rabin_test
│   ├── utils.py            # gcd, modular_exponentiation
│   └── support.py          # Shared validate and record helpers
├── tests/
│   ├── conftest.py
│   ├── test_fermat.py
│   ├── test_miller_rabin.py
│   ├── test_edge_cases.py
│   └── test_api.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── backend/
│   ├── __init__.py
│   └── app.py
└── .github/workflows/tests.yml
```


## Error Bound

For Miller–Rabin with independent uniformly chosen bases, for any fixed composite `n`:

```text
P(all k rounds pass | n is a fixed composite) <= 4^(-k)
```

This bound does not represent the probability that `n` is composite after observing a passing result. For a fixed seed, the bound is not reported for that deterministic run. Fermat has no comparable general bound because of Carmichael numbers.

## GitHub Actions

Each push and pull request runs the workflow **«آزمون‌های آزمایشگاه»** on Python 3.10 and 3.12. It installs the dependencies and runs:

```bash
python -m pytest -ra --junitxml=results.xml
```

Test results are available in the **Actions** tab and as XML artifacts. A failing test fails the workflow.
