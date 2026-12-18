"""Explaining data analysis at the kitchen table.

No dashboards, no jargon: just shop receipts, a boss, and
the cakes quietly covering the rent. Running this module
writes that one sentence to entry.txt and verifies both
the word count and the bytes that actually landed.
"""

import os
from pathlib import Path

# Address Grandma first, name the job plainly, then translate
# it into bakery bookkeeping she can picture immediately.
GREETING = "Grandma, I'm a data analyst: "
RECEIPTS = "I read the shop's receipts all day "
RENT = "and tell the boss which cakes are secretly paying the rent."

EXPLANATION = GREETING + RECEIPTS + RENT

# Brief: one sentence, at most 25 words; gate allows
# 1 to 200 characters of UTF-8 text.
WORD_LIMIT = 25
EXPECTED_WORDS = 23
MAX_CHARS = 200


def collection_folder() -> Path:
    """Folder holding entry.txt, honouring the grader override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def sanity_check(sentence: str) -> None:
    """Keep the sentence inside the brief and the gate."""
    words = sentence.split()
    if len(words) != EXPECTED_WORDS:
        raise ValueError(f"counted {len(words)} words, expected {EXPECTED_WORDS}")
    if len(words) > WORD_LIMIT:
        raise ValueError("explanation exceeds the 25-word brief")
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError("explanation falls outside the character gate")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("explanation must be exactly one sentence")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("explanation must stay on one line")


def main() -> None:
    sanity_check(EXPLANATION)
    folder = collection_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    data = EXPLANATION.encode("utf-8")
    destination.write_bytes(data)
    if destination.read_bytes() != data:
        raise ValueError("entry.txt on disk differs from the explanation")
    print(f"explanation written to {destination} ({len(EXPLANATION.split())} words)")


if __name__ == "__main__":
    main()
