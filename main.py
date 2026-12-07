"""HEADLINER — four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt: exactly four labelled lines
(Name, Hook, Core loop, Why replay), plain UTF-8 text within the
800-character gate.

The pitch is a stand-up deck-builder whose replay engine is joke
expiry: a bit that kills tonight dies tomorrow, so the player must
keep writing new material, and every retired bit becomes ammunition
for the rival comic who opens with it. Retiring a joke is therefore
a dilemma rather than a cleanup step — the player's own past act
shapes the opposition in later gigs, which is what carries the game
past a hundred plays.
"""

from pathlib import Path

LINES = [
    "Name: HEADLINER",
    "Hook: You are a stand-up comic with five minutes, a hand of jokes, and a crowd that has already heard your best one.",
    "Core loop: In thirty seconds you read the room, play your opener, and turn the first heckle into a callback before the laugh meter dies.",
    "Why replay: A joke that kills tonight dies tomorrow, so every gig demands a new set — rooms turn rowdy, tired or corporate, hecklers improvise, and your rival steals the bits you retire and opens with them, so you climb from open mic to headliner by outwriting your own old act.",
]


def main() -> None:
    text = "\n".join(LINES)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(text)} chars, {len(text.split())} words, {len(LINES)} lines")


if __name__ == "__main__":
    main()
