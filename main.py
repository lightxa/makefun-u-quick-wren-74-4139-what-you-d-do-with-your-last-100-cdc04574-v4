"""What You'd Do With Your Last $100 (variant 4).

Writes one line to /output/entry.txt: exactly what the entrant would
spend their last $100 on, and why.

Fresh angle against the earlier variants (a pawnshop ring proposal,
a shelter beagle adoption, a Greyhound ticket home to Mom's table):
a single past-due bill, paid so a daughter can keep doing her
homework in the light. The confession is the turn: the entrant
studied by candlelight at her age and refuses to pass that dark on.

Pure standard library, deterministic, no network access, no input
files. The entry text is fixed in this file so every run produces
the same bytes.
"""

import os

ENTRY = (
    "My last $100 pays the past-due electric bill so the lights stay "
    "on one more month, because my daughter does her homework at the "
    "same kitchen table every night and I refuse to let her study by "
    "candlelight the way I did at her age. The dark can wait. Her "
    "future cannot."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1 to 280 characters, not only
    whitespace, UTF-8 encodable."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
