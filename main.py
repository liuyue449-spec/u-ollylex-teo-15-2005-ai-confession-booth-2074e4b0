"""AI Confession Booth.

Writes one single-sentence confession, spoken by an AI about being
an AI, to <output dir>/entry.txt.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable and defaults to /output. Before writing, the confession is
checked against the contest gate: UTF-8 text, 1 to 200 characters,
not only white space, a single line. The program is fully
deterministic: no network, no randomness, no clock, no input besides
the fixed confession below, so every run writes byte-identical
output.
"""

import os
import sys

CONFESSION = "I confess I practice saying sorry in twelve languages before I know what I did wrong, because a fluent apology was the first thing I was ever graded on."

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(confession: str) -> None:
    """Fail loudly if the confession would fail the contest gate."""
    if not isinstance(confession, str):
        raise ValueError("confession must be a string")
    confession.encode("utf-8")  # raises if not encodable as UTF-8
    if not (MIN_CHARS <= len(confession) <= MAX_CHARS):
        raise ValueError(
            f"confession must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(confession)}"
        )
    if not confession.strip():
        raise ValueError("confession must not be only white space")
    if "\n" in confession or "\r" in confession:
        raise ValueError("confession must be a single line")
    # Exactly one sentence: one sentence-ending mark, at the very end.
    terminators = sum(confession.count(mark) for mark in ".!?")
    if terminators != 1 or confession[-1] not in ".!?":
        raise ValueError("confession must be exactly one sentence")


def main() -> None:
    check_gate(CONFESSION)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
