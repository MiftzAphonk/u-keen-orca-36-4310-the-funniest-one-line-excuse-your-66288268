#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday."""

import os
import tempfile
from pathlib import Path

LINE = (
    "I'm not broken, it's Monday — my beans hit snooze, "
    "my steam called in sick, and I need coffee to make coffee."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1..160 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE != LINE.strip():
        raise ValueError("line must not have leading or trailing whitespace")

    if Path("/output").is_dir():
        output_dir = Path("/output")
    else:
        output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=str(output_dir), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output_path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise
    os.chmod(output_path, 0o644)
    print(len(LINE))


if __name__ == "__main__":
    main()
