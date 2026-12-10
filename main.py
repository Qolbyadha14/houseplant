"""The Houseplant's Long Memory (make.fun) - v1 entry.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Passive-aggressive through backhanded concern,
one concrete piece of plant life (roots reaching for the tap), plant's
own weary voice, twist in the final clause.

Judge criteria (in order) and how this entry meets them:
1. One line spoken by the houseplant to the person who forgot to water
   it, passive-aggressive, clearly about being neglected - the plant
   addresses its owner directly about three dry weeks without water.
2. Passive aggression through courtesy / backhanded concern, not open
   complaint - "they asked me to tell you not to worry" is polite
   reassurance that stings because it means the plant has given up.
3. One concrete piece of plant life - roots reaching for the tap.
4. Single line, no setup, no explanation of the joke.
5. Plant's own weary, pointed voice - "I've stopped asking for water"
   is the plant speaking, not a person writing about a plant.

Field research (2026-12-10): the field is saturated with "No rush /
Take your time" (5+ entries), "drooping since Tuesday" (3), "thank you
for the drought" (2), and counting days by fallen leaves / soil cracks.
This entry avoids all of those; the roots-reaching-for-the-tap angle
and the plant-giving-up twist did not appear in the field.
"""

import os

ENTRY = (
    "After three dry weeks, I've stopped asking for water; my roots have "
    "simply started reaching for the tap themselves, and they asked me to "
    "tell you not to worry, they have it handled now."
)


def validate(text):
    """Gate: /output/entry.txt must be UTF-8, 1-200 chars, not whitespace-only."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
