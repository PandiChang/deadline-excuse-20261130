"""Deadline-excuse entry: copy entry.txt to the output directory.

Reads the single-line excuse in entry.txt (next to this file) and writes
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Before writing, the text is checked against the competition gate:
UTF-8, 1 to 120 characters, not only white space. After copying, the
output is re-read and verified byte-identical to the source, and the
gate is checked again on what was actually written. Any failure is a
hard error: a bad entry must never be shipped silently.
"""

import os
import sys
from pathlib import Path


def check_gate(text: str, where: str) -> None:
    """Raise ValueError unless text passes the entry gate."""
    if not 1 <= len(text) <= 120:
        raise ValueError(
            f"{where}: {len(text)} characters, gate requires 1-120"
        )
    if not text.strip():
        raise ValueError(f"{where}: text is only white space")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"

    try:
        data = source.read_bytes()
        text = data.decode("utf-8")
        check_gate(text, "source entry.txt")
        dest.write_bytes(data)
        written = dest.read_bytes()
        if written != data:
            print(
                f"error: output mismatch: wrote {len(written)} bytes, "
                f"source has {len(data)} bytes",
                file=sys.stderr,
            )
            return 1
        check_gate(written.decode("utf-8"), "written entry.txt")
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes ({len(text)} chars) to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
