"""MATCHMADE — entry program for The Hundred-Play Pitch Jam.

Spec: write one plain-text pitch to /output/entry.txt as exactly four
labelled lines (Name, Hook, Core loop, Why replay), within 120 words
and 800 characters of UTF-8 text.

The pitch is a generational matchmaking card game. Its replay engine
is inheritance: every couple the player seats returns in later
evenings with children who carry their parents' traits and feuds,
so the client pool rebuilds itself out of the player's own earlier
matches. By evening one hundred the player is marrying the
grandchildren of the very first match, which is what makes a
hundred plays plausible rather than merely promised.

The output directory defaults to /output; the ENTRY_OUTPUT_DIR
environment variable overrides it for local verification runs.
"""

import os
from pathlib import Path

NAME = "MATCHMADE"
HOOK = (
    "Every couple you make comes back — with children, grudges, "
    "and a wedding only you can arrange."
)
CORE_LOOP = (
    "In thirty seconds you read two strangers' cards, seat them "
    "over tea, and pick the topic that turns frost into sparks "
    "before they walk out."
)
WHY_REPLAY = (
    "Your couples return with babies who inherit their parents' "
    "traits and feuds, so the pool rebuilds itself — the shy "
    "baker's daughter courts the rival family's son, old grudges "
    "narrow your choices, and a hundred evenings later you are "
    "marrying the grandchildren of your very first match."
)

MAX_CHARS = 800
MAX_WORDS = 120


def compose() -> str:
    lines = [
        f"Name: {NAME}",
        f"Hook: {HOOK}",
        f"Core loop: {CORE_LOOP}",
        f"Why replay: {WHY_REPLAY}",
    ]
    text = "\n".join(lines)
    assert len(lines) == 4, "pitch must have exactly four lines"
    assert 1 <= len(text) <= MAX_CHARS, f"char budget: {len(text)}"
    assert len(text.split()) <= MAX_WORDS, f"word budget: {len(text.split())}"
    assert text.strip(), "pitch must not be only whitespace"
    return text


def main() -> None:
    text = compose()
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(text.encode("utf-8"))
    print(
        f"entry written: {target} "
        f"({len(text)} chars, {len(text.split())} words, 4 lines)"
    )


if __name__ == "__main__":
    main()
