"""Check that an SRT file has sequential cues and valid, forward timing."""
import argparse
from pathlib import Path
import re

TIMESTAMP = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
TIMING = re.compile(rf"{TIMESTAMP}\s+-->\s+{TIMESTAMP}")


def milliseconds(parts):
    hours, minutes, seconds, millis = map(int, parts)
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + millis


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subtitle", type=Path)
    args = parser.parse_args()
    try:
        text = args.subtitle.read_text(encoding="utf-8-sig").strip()
        if not text:
            raise ValueError("empty subtitle file")
        blocks = re.split(r"\n[ \t]*\n+", text)
        previous_start = -1
        for number, block in enumerate(blocks, 1):
            lines = block.splitlines()
            if len(lines) < 3 or lines[0].strip() != str(number) or not "".join(lines[2:]).strip():
                raise ValueError(f"invalid cue {number}")
            match = TIMING.fullmatch(lines[1].strip())
            if match is None:
                raise ValueError(f"invalid timing for cue {number}")
            start = milliseconds(match.groups()[:4])
            end = milliseconds(match.groups()[4:])
            if start < previous_start or end <= start:
                raise ValueError(f"non-forward timing for cue {number}")
            previous_start = start
        print(f"Validated {len(blocks)} cues")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

