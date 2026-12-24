import math

import pytest

from src.qrng.analysis import analyse_bits, balance_diagnostic, validate_bits


def test_counts_for_known_sequence():
    result = analyse_bits([0, 1, 1, 0, 1])
    assert result["total_bits"] == 5
    assert result["zeros"] == 2
    assert result["ones"] == 3
    assert result["one_probability"] == pytest.approx(0.6)
    assert result["zero_probability"] + result["one_probability"] == pytest.approx(1.0)


def test_entropy_is_one_for_balanced_sequence():
    assert analyse_bits([0, 1])["shannon_entropy_bits_per_bit"] == pytest.approx(1.0)


def test_entropy_is_zero_for_constant_sequence():
    assert analyse_bits([1, 1, 1])["shannon_entropy_bits_per_bit"] == pytest.approx(0.0)


def test_empty_input_rejected():
    with pytest.raises(ValueError):
        analyse_bits([])


def test_invalid_values_rejected():
    for values in ([0, 2], [True, 0], [0.0, 1], ["0", 1]):
        with pytest.raises(ValueError):
            validate_bits(values)


def test_validate_bits_returns_copy():
    original = [0, 1]
    assert validate_bits(original) == original
    assert validate_bits(original) is not original


def test_balance_diagnostic_validates_and_describes():
    assert balance_diagnostic(100, 50)["within_descriptive_tolerance"] is True
    assert balance_diagnostic(100, 0)["within_descriptive_tolerance"] is False
    with pytest.raises(ValueError):
        balance_diagnostic(0, 0)
    with pytest.raises(ValueError):
        balance_diagnostic(10, 11)
    with pytest.raises(ValueError):
        balance_diagnostic(True, 0)


def test_known_entropy_value():
    result = analyse_bits([0, 0, 0, 1])
    expected = -(0.75 * math.log2(0.75) + 0.25 * math.log2(0.25))
    assert result["shannon_entropy_bits_per_bit"] == pytest.approx(expected)
