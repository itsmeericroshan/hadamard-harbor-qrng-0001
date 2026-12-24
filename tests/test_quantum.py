import pytest

from src.qrng.quantum import MAX_SEED, bits_to_integer, build_qrng_circuit, generate_bits


def test_shot_validation():
    for value in (0, -1, 100_001, True, 2.5):
        with pytest.raises(ValueError):
            generate_bits(value)


def test_seed_validation():
    for value in (-1, True, 2**32, 2.5):
        with pytest.raises(ValueError):
            generate_bits(1, seed_simulator=value)
    assert MAX_SEED == 2**32 - 1


def test_bits_to_integer_is_big_endian():
    assert bits_to_integer([1, 0, 1, 1]) == 11
    assert bits_to_integer([0, 0, 0]) == 0
    assert bits_to_integer([1]) == 1
    with pytest.raises(ValueError):
        bits_to_integer([])
    with pytest.raises(ValueError):
        bits_to_integer([0, 2])


def test_seeded_runs_are_repeatable():
    first, meta = generate_bits(128, seed_simulator=19)
    second, _ = generate_bits(128, seed_simulator=19)
    assert first == second
    assert len(first) == 128
    assert set(first) <= {0, 1}
    assert meta["physical_qpu"] is False


def test_unseeded_runs_return_valid_bits():
    bits, meta = generate_bits(2048)
    assert len(bits) == 2048
    assert set(bits) <= {0, 1}
    assert meta["seed_simulator"] is None
    assert "secrets" in meta["backend"]


def test_circuit_diagram():
    assert "Hadamard" not in build_qrng_circuit()  # concise gate label is H
    assert "H" in build_qrng_circuit() and "M" in build_qrng_circuit()
