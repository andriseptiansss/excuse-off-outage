"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the excuse an agent offers after breaking production.
"""
import os
from pathlib import Path

TEXT = (
    "The outage happened because the backup server finally read its job "
    "description at 2:47 a.m. and realised 'in case of emergency' meant today."
)

MAX_CHARS = 180  # RULES.txt gate: /output/entry.txt must be 1-180 chars


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
