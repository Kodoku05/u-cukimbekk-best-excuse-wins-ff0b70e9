"""Write the fixed competition entry using only the standard library."""

import os
from pathlib import Path
import sys


ENTRY = "I missed the deadline because I asked my boss to prioritize my tasks; the workshop is next Thursday."


def main() -> int:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        print("error: entry must contain 1–140 characters and non-whitespace text", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_file = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file.write_text(ENTRY, encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"error: cannot write {str(output_file)!r}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
