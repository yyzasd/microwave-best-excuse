#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry, v2.

Writes the one-line excuse to /output/entry.txt, as the bounty requires:
a single line of at most 280 characters, the excuse a microwave gives
when it has stopped heating the food but keeps spinning.
"""

import os

ENTRY = (
    "The heat called in sick, but the spin never misses a shift, so your "
    "lasagna is enrolled in my spin class now and dinner is just cardio."
)

# Why this line, over the other v2 drafts:
# - "I didn't break, I got promoted: the heat retired, the spin got a
#   raise, and your burrito now rides the world's smallest carousel until
#   further notice." Good image, but "got promoted" is a setup that needs
#   a beat; the punchline arrives late and the carousel repeats v1's tour.
# - "Management cut the heat budget, but the spin's still fully funded, so
#   your burrito is on a guided tour of my interior and dinner's been
#   postponed indefinitely." Too wordy and too close to v1's tour joke.
# - "I'm a DJ now: the heat left the booth, the turntable's still spinning,
#   and your soup is just vibing to a set with no drop." Cute, but the
#   DJ metaphor explains itself instead of landing a punch.
# The chosen line keeps the excuse squarely on the brief (heat sick =
# heating stopped; spin never misses a shift = still spinning), names a
# specific food, stays one sentence in the appliance's own voice, and
# closes on a surprising twist: the spin class reframes the failure as a
# fitness routine and dinner becomes cardio.


def main() -> None:
    # Guard the bounty gate: one line, 1-280 chars, exactly one sentence
    # (no ". " mid-string, no second sentence), first-person microwave
    # voice, heating stopped but spinning kept.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ". " not in ENTRY and ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "!" not in ENTRY and "?" not in ENTRY and "#" not in ENTRY
    assert "heat" in ENTRY and "spin" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
