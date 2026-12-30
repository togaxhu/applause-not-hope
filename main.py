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


def validate(excuse: str) -> None:
    if not 1 <= len(excuse) <= 280:
        raise ValueError("excuse must be 1-280 characters")
    if excuse != excuse.strip() or "\n" in excuse:
        raise ValueError("excuse must be one trimmed line")
    terminators = sum(excuse.count(mark) for mark in ".!?")
    if terminators != 1 or not excuse.endswith("."):
        raise ValueError("excuse must be exactly one sentence")


def write_atomic(path: Path, payload: str) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(payload, encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    validate(EXCUSE)
    payload = EXCUSE + "\n"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        write_atomic(output_dir / "entry.txt", payload)
    except OSError:
        write_atomic(Path("entry.txt"), payload)


if __name__ == "__main__":
    main()
