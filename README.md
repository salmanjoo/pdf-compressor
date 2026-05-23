# PDF Compressor

A simple command-line tool to reduce PDF file size by deduplicating identical objects.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python compress.py input.pdf output.pdf
```

### Options

| Flag | Description |
|------|-------------|
| `--no-dedup` | Skip deduplication of identical objects |

### Example

```
$ python compress.py report.pdf report_small.pdf
Original:   4.2 MB
Compressed: 1.8 MB
Saved:      2.4 MB (57.1%)
```

## Running Tests

```bash
pytest tests/
```
