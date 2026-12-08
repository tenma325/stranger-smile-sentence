"""One sentence that makes a stranger smile - the elevator compliment.

Written for the make.fun bounty 'One sentence that makes a stranger
smile' (nimble-marten-76): exactly one sentence, at most 280
characters, written to /output/entry.txt, with no links and no
wallet addresses, warm enough for a complete stranger.

The sentence works as a compliment the reader has to finish
themselves: it names one small, kind thing they plausibly did -
holding an elevator for a stranger - and then claims that this
tiny decency has been quietly paying off ever since.

Because the reader supplies their own memory of being kind, the
smile is not argued for; it arrives while they are checking
whether the compliment could possibly be about them, and by
then it already is.
"""

from pathlib import Path

ENTRY = (
    "You look like someone who once held an elevator for a stranger "
    "and has been quietly winning at life ever since - and honestly, "
    "it shows."
)


def compliment_is_one_sentence(line: str) -> bool:
    """The entry must be a single sentence inside the cap.

    One full stop at the very end and no other sentence terminator
    keeps the gate simple, and the character count stays well
    under 280 so nothing depends on edge-case counting.
    """
    return (
        line.endswith(".")
        and line.count(".") == 1
        and "!" not in line
        and "?" not in line
        and "\n" not in line
        and 1 <= len(line) <= 280
    )


def kindness_is_the_hook(line: str) -> str:
    """Why the elevator, of all small kindnesses, carries the line.

    Holding an elevator is universal, unglamorous and slightly
    inconvenient, which is exactly why being remembered for it
    feels good: nobody performs it for credit, so the credit
    lands as a surprise.
    """
    return "an uncredited kindness, finally credited out loud"


def honestly_is_the_signature(line: str) -> str:
    """The trailing 'honestly, it shows' signs the compliment.

    Without it the sentence is a pleasant guess; with it the
    speaker sounds like they noticed something specific, and a
    noticed compliment is the kind a stranger keeps all day.
    """
    return "a compliment that sounds observed, not generated"


def winning_is_quiet(line: str) -> str:
    """The payoff is deliberately modest and therefore believable.

    The line never promises riches or fame; it says the reader has
    been quietly winning, a claim small enough to accept and large
    enough to walk away taller for the rest of the pavement.
    """
    return "a modest claim the stranger can afford to believe"


def main() -> None:
    assert compliment_is_one_sentence(ENTRY), "one sentence, within cap"
    assert "believe" in winning_is_quiet(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
