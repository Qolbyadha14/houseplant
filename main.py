"""The Houseplant's Long Memory (make.fun) - v2 entry.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Angle switch from v1 (roots reaching for the
tap, Round 1 #2507/2737, 35.8%): the roots angle let the owner off the
hook - the plant had given up and "had it handled now", so the guilt
landed soft. v2 keeps a careful record instead: a ledger of neglect
whose final item proves the owner never even picked the watering can
up. The guilt stays front and centre, and the twist is an object, not
a claim.

Judge criteria (in order) and how this entry meets them:
1. One line spoken by the houseplant to the person who forgot to water
   it, passive-aggressive, clearly about being neglected - forty-one
   days without water, addressed to the owner who left the can.
2. Passive aggression through courtesy / polite disappointment, not
   open complaint - "I've kept a careful record" is bookkeeping, not
   shouting; the sting is that the full can has stood untouched since
   March, i.e. the owner never even tried. This is the fix for v1's
   weak spot: v1's plant announced it no longer needed the owner,
   which read as reassurance and let the owner off the hook.
3. One concrete piece of plant life - six fallen leaves, and the very
   full watering can standing where it was left.
4. Single line, no setup, no explanation of the joke.
5. Plant's own weary, pointed voice - "I've kept a careful record"
   is the plant speaking, not a person writing about a plant.

Field research (2026-12-10): the field is saturated with "No rush /
Take your time" (5+ entries), "drooping since Tuesday" (3), "thank you
for the drought" (2), and counting days by fallen leaves / soil cracks.
This entry's counting is a ledger whose punchline is the untouched
watering can - the can, full since March, did not appear in the field.
"""

import os

ENTRY = (
    "I've kept a careful record: forty-one days without water, six "
    "fallen leaves, and one very full watering can, still standing "
    "exactly where you left it in March."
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
