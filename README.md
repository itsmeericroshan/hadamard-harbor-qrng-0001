# Hadamard Harbor ⚛️

**A Quantum Bitstream Exploration Lab** — one Hadamard gate, two possible outcomes.

Hadamard Harbor is a local academic demonstration of a one-qubit quantum random-number experiment. It models the ideal 50/50 measurement probabilities of a Hadamard-prepared qubit and samples the two possible outcomes using Python's standard library. The results are presented through an interactive Streamlit dashboard.

> **Scientific honesty:** the default backend is a classical simulator. The application demonstrates quantum-circuit construction and measurement statistics, but the generated bits are simulator output—not measurements from a physical quantum processor and not a certified cryptographic random source.

## Features

- One-qubit circuit: initialize in `|0⟩`, apply Hadamard, measure.
- Local classical sampling of ideal Hadamard outcomes; no IBM Quantum account, token, Docker, n8n, or Antigravity required.
- Configurable run size from 1 to 100,000 measured bits.
- Optional simulator seed for repeatable demonstrations.
- Binary bitstream display grouped into bytes.
- Big-endian integer preview from the first 32 bits (or all bits for shorter runs).
- Zero/one counts, empirical probabilities, and per-outcome Shannon entropy.
- A clearly labelled descriptive balance diagnostic.
- Interactive Plotly charts.
- CSV and JSON downloads.
- In-session run history.
- Automated tests and GitHub Actions CI.
- Windows setup, start, and test scripts.

## Requirements

- Windows 10/11 (the included `.bat` scripts target Windows).
- Python 3.11 or 3.12 and the Python Launcher (`py`).
- Internet access for the initial dependency installation.

Docker Desktop, n8n, IBM Quantum credentials, and external services are not required.

## Windows quick start

1. Download and extract the project ZIP.
2. Open the extracted `hadamard-harbor` folder.
3. Double-click `setup.bat`. It creates a local `.venv` and installs the packages.
4. Double-click `start.bat`.
5. Open [http://localhost:8501](http://localhost:8501) if the browser does not open automatically.

### PowerShell alternative

Open PowerShell in the project folder and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If Python 3.11 is not installed but Python 3.12 is, replace `py -3.11` with `py -3.12`. PowerShell activation is not required.

## Run tests

After setup, double-click `test.bat`, or run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Tests that exercise the actual standard-library sampler runtime require the dependencies to be installed. The suite also includes dependency-independent tests and an isolated simulator-pipeline test.

## GitHub upload

The ZIP contains a clean GitHub-ready folder, `.gitignore`, and a CI workflow. It does not contain a remote repository because repository creation must happen in your GitHub account.

1. Create an empty repository named **`hadamard-harbor-qrng`** using this link:
   [Create the GitHub repository](https://github.com/new?name=hadamard-harbor-qrng)
2. Do not select options to add a README, license, or `.gitignore`; those files are already included.
3. Open PowerShell inside the extracted `hadamard-harbor` folder and run (replace the username):

```powershell
git init
git add .
git commit -m "Initial release: Hadamard Harbor QRNG"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/hadamard-harbor-qrng.git
git push -u origin main
```

4. Alternatively, run `publish_github.bat` and paste the HTTPS URL of your empty repository.
5. Refresh the new GitHub repository. The source, tests, docs, and GitHub Actions workflow will be there.

## Project structure

```text
hadamard-harbor/
├── app.py
├── requirements.txt
├── pyproject.toml
├── setup.bat
├── start.bat
├── stop.bat
├── test.bat
├── publish_github.bat
├── src/qrng/
│   ├── quantum.py       # ideal Hadamard probability sampling
│   ├── analysis.py      # Counts, probabilities, entropy, diagnostic
│   └── exports.py       # CSV and JSON serialization
├── tests/               # Unit, pipeline, and integrity tests
├── docs/                # Architecture, theory, methodology, and guides
├── reports/             # Validation notes and report template
└── .github/workflows/   # Automated test workflow
```

## Scientific interpretation

For an ideal Hadamard-prepared qubit, the theoretical probabilities are `P(0) = 0.5` and `P(1) = 0.5`. A finite sample normally fluctuates around these values; a perfect 50/50 split is not expected in every run.

The dashboard reports empirical counts, empirical probabilities, and plug-in Shannon entropy. The balance diagnostic is a broad descriptive check only. Passing a statistical check does not establish unpredictability, independence, cryptographic suitability, or true physical entropy.

A fixed simulator seed is useful for reproducible demonstrations. It does not create physical entropy. For a physical QRNG, a real quantum device or dedicated quantum entropy source and a suitable validation process would be required.

## Documentation

- [Architecture](docs/architecture.md)
- [Quantum theory](docs/theory.md)
- [Methodology](docs/methodology.md)
- [User guide](docs/user_guide.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Technical references](docs/research_references.md)
- [Testing report](docs/testing_report.md)
- [Final project report template](reports/final_project_report.md)

## References

- [IBM Quantum documentation](https://quantum.cloud.ibm.com/docs)
- [standard-library sampler documentation](https://docs.python.org/3/library/secrets.html)
- [Streamlit documentation](https://docs.streamlit.io/)

## License

MIT. See [LICENSE](LICENSE).
