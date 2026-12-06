# Whitepaper build

These scripts regenerate the diagrams and the typeset PDF. Paths are resolved relative to `docs/whitepaper/`, so they can be run from any working directory.

Requirements: Python 3, the `markdown` package, a Chrome or Chromium binary, and poppler (`pdfinfo`, `pdftotext`) for the table of contents.

```bash
python3 build_diagrams.py   # writes ../diagrams/*.svg
python3 build_pdf.py        # writes ../Clawd-Solana-Agent-Harness-Whitepaper.pdf
python3 build_pdf.py        # run a second time to fill TOC page numbers
```
