# Build validation record

Validation date: 2026-12-24

## Checks executed in the packaging environment

- Python version: 3.13.5.
- Python bytecode compilation: PASS for all application, source, and test Python files.
- AST syntax validation: PASS for all Python files.
- Automated test suite: **18 passed, 1 skipped**.
- Standard-library sampling pipeline: PASS using Python's built-in randomness modules.
- Maximum 100,000-bit JSON export regression test: PASS.
- Real standard-library sampler integration: SKIPPED because Required Python packages are not installed in this packaging environment.
- Streamlit browser acceptance: NOT VERIFIED because Streamlit is not installed in this packaging environment.
- Windows batch-script execution: NOT VERIFIED because this packaging environment is Linux.

## Environment limitation

An attempt to install the runtime packages could not reach the Python package index because outbound DNS/network access was unavailable. Therefore, no claim is made that the real classical sampling of ideal Hadamard outcomes or the Streamlit browser interface was launched here.

## Required verification on the target Windows computer

1. Run `setup.bat` with Python 3.11 or 3.12 installed and internet access available.
2. Run `test.bat`; all standard-library sampling tests should pass.
3. Run `start.bat` and open `http://localhost:8501`.
4. Generate a run and verify the circuit, metrics, charts, CSV, and JSON downloads.
5. Save the terminal output and screenshots as your actual demonstration evidence.
