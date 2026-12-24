from __future__ import annotations

from datetime import datetime, timezone

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.qrng.analysis import analyse_bits, balance_diagnostic
from src.qrng.exports import make_csv, make_json
from src.qrng.quantum import bits_to_integer, build_qrng_circuit, generate_bits

st.set_page_config(page_title="Hadamard Harbor | QRNG Lab", page_icon="⚛️", layout="wide")
st.markdown(
    """
    <style>
      .block-container {max-width: 1180px; padding-top: 1.7rem;}
      .hero {padding: 1.55rem 1.7rem; border-radius: 17px;
             background: linear-gradient(120deg,#101a36,#244a70); color: #fff;
             margin-bottom: 1rem;}
      .hero p {color: #dceaff; margin-bottom: 0;}
      div[data-testid="stMetric"] {background: rgba(100,125,165,.10);
                                    padding: 12px; border-radius: 12px;}
    </style>
    <div class="hero">
      <h1>⚛️ Hadamard Harbor</h1>
      <p>A quantum bitstream exploration lab — one Hadamard gate, two possible outcomes.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.caption("Execution mode: lightweight classical sampling of ideal Hadamard outcomes · No Qiskit or API key required")
st.warning(
    "Scientific distinction: this application simulates a quantum circuit on a classical computer. "
    "Its output is not measured on a physical QPU and is not certified for cryptographic use."
)

if "history" not in st.session_state:
    st.session_state.history = []
if "latest" not in st.session_state:
    st.session_state.latest = None

with st.sidebar:
    st.header("Experiment settings")
    shots = st.number_input(
        "Number of measured bits", min_value=1, max_value=100_000,
        value=1024, step=256,
    )
    seed_text = st.text_input(
        "Simulator seed (optional)", value="",
        help="Leave blank for an unseeded simulator run. A seed supports repeatable demonstrations; it is not physical entropy.",
    )
    display_limit = st.slider("Bits to show on screen", 32, 2048, 256, 32)
    generate = st.button("Generate bitstream", type="primary", width='stretch')
    st.divider()
    st.caption("Circuit: |0⟩ → Hadamard gate → measurement → classical 0 or 1.")

if generate:
    seed = None
    if seed_text.strip():
        try:
            seed = int(seed_text.strip())
            if not 0 <= seed <= (2**32 - 1):
                raise ValueError
        except ValueError:
            st.error("Seed must be a whole number from 0 to 4,294,967,295, or left blank.")
            st.stop()

    try:
        with st.spinner("Running the quantum circuit on the local simulator..."):
            bits, metadata = generate_bits(int(shots), seed_simulator=seed)
        analysis = analyse_bits(bits)
        run = {
            "bits": bits,
            "metadata": metadata,
            "analysis": analysis,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        st.session_state.latest = run
        st.session_state.history.insert(
            0,
            {
                "time_utc": run["created_at"],
                "shots": len(bits),
                "zeros": analysis["zeros"],
                "ones": analysis["ones"],
                "entropy_bits_per_bit": analysis["shannon_entropy_bits_per_bit"],
            },
        )
        st.success("Simulation completed successfully.")
    except Exception as exc:
        st.error(f"The simulation could not be completed: {exc}")
        st.info("Check the application logs if this unexpected error continues.")

run = st.session_state.latest
if run is None:
    st.info("Choose a bit count in the sidebar and select **Generate bitstream** to run your first experiment.")
    st.subheader("The experiment")
    st.latex(r"H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}")
    st.code("q0: ── H ── M ──\n          |0>  ->  0 or 1", language="text")
    st.markdown(
        "The ideal Hadamard measurement model has equal theoretical outcome probabilities. "
        "A finite sample naturally fluctuates around that expectation."
    )
else:
    bits = run["bits"]
    analysis = run["analysis"]
    diagnostic = balance_diagnostic(len(bits), analysis["ones"])
    preview = bits[: min(32, len(bits))]
    preview_integer = bits_to_integer(preview)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Measured bits", f"{len(bits):,}")
    m2.metric("Zero outcomes", f"{analysis['zeros']:,}")
    m3.metric("One outcomes", f"{analysis['ones']:,}")
    m4.metric("Shannon entropy", f"{analysis['shannon_entropy_bits_per_bit']:.4f}", help="Empirical binary Shannon entropy, in bits per measured outcome.")
    st.caption(f"Observed frequencies: P(0) = {analysis['zero_probability']:.2%} · P(1) = {analysis['one_probability']:.2%}")

    tabs = st.tabs(["Bitstream", "Quantum circuit", "Statistics", "Downloads"])
    with tabs[0]:
        st.subheader("Generated binary sequence")
        visible_bits = bits[:display_limit]
        grouped = " ".join("".join(map(str, visible_bits[i:i + 8])) for i in range(0, len(visible_bits), 8))
        st.code(grouped + (" …" if len(bits) > display_limit else ""), language="text")
        st.caption(f"Showing {len(visible_bits):,} of {len(bits):,} measured bits, grouped into bytes for readability.")
        left, right = st.columns(2)
        left.metric(f"Integer from first {len(preview)} bits", f"{preview_integer:,}")
        right.metric("Hexadecimal preview", f"0x{preview_integer:0{max(1, (len(preview) + 3) // 4)}X}")
        count_fig = go.Figure(
            go.Bar(x=["0", "1"], y=[analysis["zeros"], analysis["ones"]],
                   text=[analysis["zeros"], analysis["ones"]], textposition="auto")
        )
        count_fig.update_layout(title="Observed measurement counts", xaxis_title="Outcome", yaxis_title="Count", height=360)
        st.plotly_chart(count_fig, width='stretch')

    with tabs[1]:
        st.subheader("One-qubit circuit")
        try:
            st.code(build_qrng_circuit(), language="text")
        except Exception:
            st.code("q0: ── H ── M ──\n          |0>  ->  0 or 1", language="text")
        st.markdown(
            "The Hadamard gate transforms the initial state into an equal superposition. "
            "Measurement returns a classical result for each simulator shot."
        )
        st.json(run["metadata"])

    with tabs[2]:
        st.subheader("Observed probabilities")
        probability_fig = go.Figure(
            go.Bar(x=["P(0)", "P(1)"], y=[analysis["zero_probability"], analysis["one_probability"]],
                   text=[f"{analysis['zero_probability']:.4f}", f"{analysis['one_probability']:.4f}"],
                   textposition="auto")
        )
        probability_fig.add_hline(y=0.5, line_dash="dash", annotation_text="Ideal probability: 0.5")
        probability_fig.update_layout(yaxis_range=[0, 1], yaxis_title="Observed probability", height=360)
        st.plotly_chart(probability_fig, width='stretch')
        c1, c2 = st.columns(2)
        c1.metric("Absolute deviation from 50% ones", f"{diagnostic['absolute_deviation_from_half']:.4f}")
        c2.metric("Descriptive tolerance", f"±{diagnostic['descriptive_tolerance']:.4f}")
        st.write(diagnostic["interpretation"])
        st.caption("This descriptive balance check is not a randomness certification or cryptographic test suite.")
        with st.expander("Full statistical summary"):
            st.json(analysis)

    with tabs[3]:
        st.subheader("Export this experiment")
        csv_data = make_csv(bits)
        json_data = make_json(bits, run["metadata"], run["created_at"])
        c1, c2 = st.columns(2)
        c1.download_button("Download CSV", csv_data, "hadamard_harbor_measurements.csv", "text/csv", width='stretch')
        c2.download_button("Download JSON", json_data, "hadamard_harbor_run.json", "application/json", width='stretch')
        st.caption("CSV contains one row per measurement. JSON contains the raw bitstream, metadata, derived integer, and summary statistics.")

if st.session_state.history:
    with st.expander("Session experiment history"):
        st.dataframe(pd.DataFrame(st.session_state.history), width='stretch', hide_index=True)

st.divider()
st.caption(
    "Hadamard Harbor is an educational simulator project. Genuine physical quantum randomness "
    "requires a physical quantum entropy source and appropriate hardware validation."
)
