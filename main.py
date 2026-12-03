#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry, v3.

The microwave's defense, in its own voice: it beeped, its light is on,
its plate is still turning, so as far as it is concerned dinner is
officially served. The cold soup is therefore not a microwave problem
but a thermodynamics problem. The program writes that one line to
/output/entry.txt, as the bounty requires.
"""

from pathlib import Path

ENTRY = (
    "The beep already happened, the light is on and the plate is still "
    "turning, so dinner is officially served and your soup being cold is "
    "a thermodynamics problem, not a microwave problem."
)

OUTPUT = Path("/output/entry.txt")


def check_entry(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    problems = []
    if not 1 <= len(text) <= 280:
        problems.append(f"length {len(text)} outside 1-280")
    if text.strip() != text or not text.strip():
        problems.append("blank or padded")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    if any(mark in text for mark in ("!", "?", "#", ":", ";")):
        problems.append("contains a forbidden mark")
    for word in ("beep", "plate", "turning", "cold"):
        if word not in text:
            problems.append(f"missing {word!r}")
    if problems:
        raise ValueError("entry rejected: " + "; ".join(problems))


def main() -> None:
    check_entry(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
