# One-line Monday review: the microwave's eleven-minute 00:00 performance.
from pathlib import Path
import os

LINE = "My Monday's highlight was the office microwave displaying 00:00 for eleven minutes, then beeping like it had completed the project."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry_file:
    entry_file.write(LINE)
