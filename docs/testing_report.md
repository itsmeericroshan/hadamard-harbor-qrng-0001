# Testing report

## Build-environment verification

The project package is tested before delivery. The verification record must distinguish dependency-independent checks from tests that require the real standard-library sampler runtime.

- Source syntax compilation: recorded in `reports/build_validation.md`.
- Pytest suite: recorded in `reports/build_validation.md` after the final run.
- Sampling implementation: uses Python's standard library and does not require Qiskit or Qiskit Aer.
- Streamlit browser acceptance: must be performed on a machine where the dependencies are installed and the app can be launched.

## Local acceptance checklist

After running `setup.bat` on Windows:

1. Run `test.bat` and save the terminal output.
2. Run `start.bat` and open `http://localhost:8501`.
3. Generate a 1,024-bit run.
4. Verify the bitstream, metrics, charts, and circuit view.
5. Download and inspect one CSV and one JSON file.
6. Repeat with a fixed seed and check that the same simulator environment gives a repeatable result.
7. Record Python and Streamlit versions in your report.

Do not replace an unverified item with PASS until you run the check.


## Hosted deployment crash mitigation (24 December 2026)

The hosted runtime previously showed a segmentation fault after startup. To reduce native-extension risk, this build removes Qiskit and Qiskit Aer entirely. It uses Python's standard library to sample the ideal 50/50 outcome distribution. This is an educational classical sampler, not execution of a quantum circuit or a physical QRNG. The complete test suite should be run again after deployment.