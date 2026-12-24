from __future__ import annotations

import csv
import io
import json
from typing import Any

from .analysis import analyse_bits, validate_bits
from .quantum import bits_to_integer


def make_csv(bits: list[int]) -> str:
    values = validate_bits(bits)
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["index", "bit"])
    writer.writerows((index, bit) for index, bit in enumerate(values, start=1))
    return output.getvalue()


def make_json(bits: list[int], metadata: dict[str, Any], created_at: str) -> str:
    values = validate_bits(bits)
    payload = {
        "project": "Hadamard Harbor",
        "created_at_utc": created_at,
        "metadata": metadata,
        "measurements": values,
        "derived_values": {
            "bit_length": len(values),
            "unsigned_integer_big_endian_hex": hex(bits_to_integer(values)),
        },
        "analysis": analyse_bits(values),
        "scientific_note": (
            "Classical sampling of ideal Hadamard measurement probabilities; not a physical QPU measurement, "
            "a hardware entropy source, or a cryptographic certification."
        ),
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)
