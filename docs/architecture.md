# Architecture — Hadamard Harbor

## Overview

Hadamard Harbor is a local-first educational application with four main layers:

1. **Presentation (`app.py`)** — Streamlit controls, result panels, charts, run history, and downloads.
2. **Quantum execution (`src/qrng/quantum.py`)** — constructs the one-qubit circuit, transpiles it, and runs it on standard-library sampler.
3. **Analysis (`src/qrng/analysis.py`)** — validates measurement values and computes counts, empirical probabilities, Shannon entropy, and a descriptive balance diagnostic.
4. **Export (`src/qrng/exports.py`)** — serializes measurements, derived values, analysis, and metadata into CSV and JSON.

## Data flow

User chooses the number of shots → Streamlit calls `generate_bits` → circuit is transpiled for `Statevector.sample_memory` → simulator returns measurement memory → the memory is validated and converted to bits → analysis calculates summary statistics → dashboard renders results → user downloads CSV or JSON.

## Architecture diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[Quantum Execution Module]
    C --> D[One-qubit Circuit: H + Measurement]
    D --> E[standard-library sampler Simulator]
    E --> F[Validated Bitstream]
    F --> G[Analysis Module]
    F --> H[Export Module]
    G --> I[Metrics and Plotly Charts]
    H --> J[CSV / JSON Downloads]
    I --> B
    J --> B
```

## Design boundaries

- standard-library sampler local simulation is the only implemented execution backend in this release.
- A physical QPU is never silently substituted for a simulator.
- Statistics are descriptive; they are not a certification of randomness or security.
- The core application does not depend on Docker, n8n, an IBM account, or API keys.
- Run history exists only in the active Streamlit session; generated results are not uploaded elsewhere.
