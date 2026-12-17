# SPDX-License-Identifier: MIT
"""Stdlib-only checks: entry.jpg is a whole 1024x1024 JPEG <= 1 MiB
and main.py writes its bytes unchanged to entry.png."""

import importlib.util
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576


def _jpeg_dimensions(data: bytes) -> tuple[int, int]:
    assert data[:2] == b"\xff\xd8", "missing JPEG SOI marker"
    assert data[-2:] == b"\xff\xd9", "missing JPEG EOI marker"
    i = 2
    while i < len(data) - 1:
        assert data[i] == 0xFF, f"expected marker at offset {i}"
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):  # SOF0 / SOF2
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker == 0xD9:
            break
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise AssertionError("no SOF0/SOF2 segment found")


def test_entry_jpeg_gate():
    data = (HERE / "entry.jpg").read_bytes()
    assert 0 < len(data) <= MAX_BYTES
    assert _jpeg_dimensions(data) == (1024, 1024)


def test_main_writes_identical_bytes(tmp_path, monkeypatch):
    monkeypatch.setenv("MAKEFUN_OUTPUT_DIR", str(tmp_path))
    spec = importlib.util.spec_from_file_location("entry_main", HERE / "main.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()
    written = (tmp_path / "entry.png").read_bytes()
    assert written == (HERE / "entry.jpg").read_bytes()
    assert _jpeg_dimensions(written) == (1024, 1024)
