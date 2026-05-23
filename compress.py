"""PDF compression utility using pypdf."""

import argparse
import os
import sys
from pypdf import PdfReader, PdfWriter


def compress_pdf(input_path: str, output_path: str, remove_dupes: bool = True) -> tuple[int, int]:
    """Compress a PDF file and return (original_size, compressed_size) in bytes."""
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    reader = PdfReader(input_path)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    if remove_dupes:
        writer.compress_identical_objects(remove_identicals=True, remove_orphans=True)

    with open(output_path, "wb") as f:
        writer.write(f)

    original_size = os.path.getsize(input_path)
    compressed_size = os.path.getsize(output_path)
    return original_size, compressed_size


def format_size(bytes: int) -> str:
    """Format a byte count as a human-readable string."""
    for unit in ("B", "KB", "MB", "GB"):
        if bytes < 1024:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024
    return f"{bytes:.1f} TB"


def main():
    parser = argparse.ArgumentParser(description="Compress a PDF file.")
    parser.add_argument("input", help="Path to the input PDF")
    parser.add_argument("output", help="Path to write the compressed PDF")
    parser.add_argument(
        "--no-dedup",
        action="store_true",
        help="Skip deduplication of identical objects",
    )
    args = parser.parse_args()

    try:
        original, compressed = compress_pdf(args.input, args.output, remove_dupes=not args.no_dedup)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    saved = original - compressed
    pct = (saved / original * 100) if original else 0
    print(f"Original:   {format_size(original)}")
    print(f"Compressed: {format_size(compressed)}")
    print(f"Saved:      {format_size(saved)} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
