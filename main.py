#!/usr/bin/env python3
"""The bus's one-sentence excuse for driving right past your stop.

Voice: a sheepish veteran of the route. The bus saw the wave and
misread it as applause, because after nine years on this route,
nobody waves at it out of hope anymore.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I saw you waving and assumed it was applause — after "
    "nine years on this route, nobody waves at me out of hope anymore."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 280:
        raise ValueError("excuse must be 1-280 characters")
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        raise ValueError("excuse must be exactly one sentence")

    payload = EXCUSE + "\n"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
