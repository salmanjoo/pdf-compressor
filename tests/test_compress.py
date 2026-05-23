"""Tests for compress.py"""

import os
import tempfile
import pytest
from pypdf import PdfWriter

from compress import compress_pdf, format_size


def make_pdf(path: str, pages: int = 2):
    """Write a minimal PDF with the given number of blank pages."""
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=612, height=792)
    with open(path, "wb") as f:
        writer.write(f)


def test_compress_produces_output():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "input.pdf")
        dst = os.path.join(tmp, "output.pdf")
        make_pdf(src)
        original, compressed = compress_pdf(src, dst)
        assert os.path.exists(dst)
        assert original > 0
        assert compressed > 0


def test_compress_missing_input_raises():
    with tempfile.TemporaryDirectory() as tmp:
        dst = os.path.join(tmp, "output.pdf")
        with pytest.raises(FileNotFoundError):
            compress_pdf("nonexistent.pdf", dst)


def test_format_size_bytes():
    assert format_size(500) == "500.0 B"


def test_format_size_kilobytes():
    assert format_size(2048) == "2.0 KB"


def test_format_size_megabytes():
    assert format_size(1024 * 1024) == "1.0 MB"
