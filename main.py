"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes one single-line popup to /output/entry.txt. Zero dependencies.
"""

import os

# The confession: the update is one you won't notice, it waited for
# the screen-share, and the freeze lands mid-sentence with the
# cursor on the bad number. 181 characters.
POPUP = (
    "Restart required for an update you won't notice — I waited until "
    "you screen-shared the one chart you can't explain; you'll freeze "
    "mid-sentence, mouth open, cursor on the bad number."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(POPUP) <= 199, "entry must be 1-199 characters"
    assert "\n" not in POPUP and POPUP.strip(), "entry must be one real line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POPUP)


if __name__ == "__main__":
    main()
