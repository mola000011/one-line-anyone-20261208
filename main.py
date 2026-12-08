#!/usr/bin/env python3
"""One Line, Anyone — a small first-day physical routine in one line."""

import os
from pathlib import Path

LINE = (
    "Make the bed, open a window, walk to the corner: "
    "on day one, let your body go first while your heart catches up."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line length {len(LINE)} is outside 1..120 characters")

    payload = LINE.encode("utf-8")
    assert len(payload) == 112, f"expected exactly 112 UTF-8 bytes, got {len(payload)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(payload)

    written = target.read_bytes()
    assert written == payload, "read-back bytes differ from the intended line"
    assert written.decode("utf-8") == LINE


if __name__ == "__main__":
    main()
