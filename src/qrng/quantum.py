from __future__ import annotations

import random
import secrets
from typing import Any

from .analysis import validate_bits

MAX_SHOTS = 100_000
MAX_SEED = (2**32) - 1


def build_qrng_circuit() -> str:
    """Return a text diagram of the ideal one-qubit Hadamard experiment."""
    return "q0: |0> ── H ── M ──> 0 or 1"


def bits_to_integer(bits: list[int] | tuple[int, ...]) -> int:
    """Interpret a bit sequence as a big-endian, unsigned integer."""
    values = validate_bits(bits)
    return int("".join(str(bit) for bit in values), 2)


def generate_bits(
    shots: int, seed_simulator: int | None = None
) -> tuple[list[int], dict[str, Any]]:
    """Classically sample the ideal 50/50 outcomes of a Hadamard measurement.

    This intentionally uses only Python's standard library to avoid native
    quantum-simulator dependencies in hosted environments. Unseeded runs use
    the operating system's cryptographic random source; seeded runs are
    deterministic demonstrations. Neither mode is a physical QPU measurement.
    """
    if type(shots) is not int or not 1 <= shots <= MAX_SHOTS:
        raise ValueError(f"shots must be an integer between 1 and {MAX_SHOTS}")
    if seed_simulator is not None and (
        type(seed_simulator) is not int or not 0 <= seed_simulator <= MAX_SEED
    ):
        raise ValueError(
            f"seed_simulator must be an integer between 0 and {MAX_SEED}, or None"
        )

    if seed_simulator is None:
        bits = [secrets.randbits(1) for _ in range(shots)]
        source = "Python secrets (operating-system randomness)"
    else:
        generator = random.Random(seed_simulator)
        bits = [generator.getrandbits(1) for _ in range(shots)]
        source = "Python random.Random (seeded demonstration)"

    validate_bits(bits)
    metadata = {
        "execution_mode": "classical_sampling_of_ideal_hadamard_probabilities",
        "backend": source,
        "shots": shots,
        "seed_simulator": seed_simulator,
        "physical_qpu": False,
        "circuit": "1 qubit: |0> -> Hadamard gate -> measurement",
        "theoretical_probabilities": {"0": 0.5, "1": 0.5},
        "scientific_note": (
            "Classical sampling of the ideal 50/50 measurement distribution; "
            "not a quantum circuit simulator or physical QPU measurement."
        ),
    }
    return bits, metadata
