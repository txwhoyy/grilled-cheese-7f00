#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese (make.fun entry).

Writes the single recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), creating the output directory if needed.
Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Spread 1 tsp mayo on each outside of two 12mm sourdough slices, "
    "dust with 10g grated Parmesan, fill with 60g sharp cheddar and "
    "40g mozzarella, cook covered on low 3 minutes a side, rest 60 seconds."
)


def validate(line: str) -> str:
    """Enforce the bounty gate: one UTF-8 line of 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> Path:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    main()
