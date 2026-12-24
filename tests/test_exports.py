import csv
import io
import json

import pytest

from src.qrng.exports import make_csv, make_json


def test_csv_has_header_and_all_measurements():
    rows = list(csv.reader(io.StringIO(make_csv([0, 1, 0]))))
    assert rows[0] == ["index", "bit"]
    assert rows[1:] == [["1", "0"], ["2", "1"], ["3", "0"]]


def test_json_contains_metadata_analysis_and_scientific_note():
    payload = json.loads(make_json([0, 1], {"backend": "test"}, "2026-12-24T00:00:00Z"))
    assert payload["project"] == "Hadamard Harbor"
    assert payload["measurements"] == [0, 1]
    assert payload["metadata"]["backend"] == "test"
    assert payload["derived_values"]["unsigned_integer_big_endian_hex"] == "0x1"
    assert payload["analysis"]["shannon_entropy_bits_per_bit"] == pytest.approx(1.0)
    assert "not a physical QPU" in payload["scientific_note"]


def test_exports_reject_invalid_bits():
    with pytest.raises(ValueError):
        make_csv([])
    with pytest.raises(ValueError):
        make_json([0, 2], {}, "now")


def test_json_export_handles_maximum_bitstream_length():
    bits = [1] * 100_000
    payload = json.loads(make_json(bits, {"backend": "test"}, "now"))
    encoded = payload["derived_values"]["unsigned_integer_big_endian_hex"]
    assert encoded.startswith("0x")
    assert len(encoded) == 25_002
    assert payload["analysis"]["total_bits"] == 100_000
