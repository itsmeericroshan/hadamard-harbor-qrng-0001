from __future__ import annotations

import math
from collections import Counter
from collections.abc import Sequence


def validate_bits(bits: Sequence[int]) -> list[int]:
    """Return a validated copy of a non-empty sequence containing only 0/1 ints."""
    values = list(bits)
    if not values:
        raise ValueError("bits must contain at least one measurement")
    if any(type(value) is not int or value not in (0, 1) for value in values):
        raise ValueError("each measurement must be the integer 0 or 1")
    return values


def analyse_bits(bits: Sequence[int]) -> dict[str, int | float]:
    """Calculate empirical counts, probabilities, and per-bit Shannon entropy."""
    values = validate_bits(bits)
    counts = Counter(values)
    total = len(values)
    zeros = counts.get(0, 0)
    ones = counts.get(1, 0)
    p0 = zeros / total
    p1 = ones / total
    entropy = -sum(p * math.log2(p) for p in (p0, p1) if p > 0)
    return {
        "total_bits": total,
        "zeros": zeros,
        "ones": ones,
        "zero_probability": p0,
        "one_probability": p1,
        "shannon_entropy_bits_per_bit": entropy,
    }


def balance_diagnostic(total: int, ones: int) -> dict[str, float | str | bool]:
    """Describe deviation from p(1)=0.5; this is not a randomness certification."""
    if type(total) is not int or total < 1:
        raise ValueError("total must be a positive integer")
    if type(ones) is not int or not 0 <= ones <= total:
        raise ValueError("ones must be an integer between 0 and total")

    probability = ones / total
    deviation = abs(probability - 0.5)
    # A deliberately broad five-standard-error diagnostic band for a fair Bernoulli source.
    tolerance = min(0.5, 2.5 / math.sqrt(total))
    within = deviation <= tolerance
    interpretation = (
        "Observed balance is within this broad sample-size-based diagnostic band. "
        "This does not prove randomness or independence."
        if within
        else "Observed balance is outside this broad diagnostic band. Repeat the experiment "
        "and investigate; this result alone does not prove a faulty generator."
    )
    return {
        "one_probability": probability,
        "absolute_deviation_from_half": deviation,
        "descriptive_tolerance": tolerance,
        "within_descriptive_tolerance": within,
        "interpretation": interpretation,
    }
