# Technical references

The implementation uses the documented classical sampling of ideal Hadamard outcomes workflow: construct a `QuantumCircuit`, transpile it for `Statevector.sample_memory`, run it, and request per-shot memory with `memory=True` before reading it with `result.get_memory(...)`.

- classical sampling of ideal Hadamard outcomes tutorial: https://docs.python.org/3/library/secrets.html
- Qiskit package and current release information: https://pypi.org/project/qiskit/
- Python secrets module: https://docs.python.org/3/library/secrets.html
- Streamlit documentation: https://docs.streamlit.io/

The sampling engine uses only Python standard-library modules (`secrets` for unseeded runs and `random` for reproducible seeded demonstrations).
