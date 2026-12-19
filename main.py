"""Save the burnt rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt using only
tools the brief names: vent the smoky steam, spoon the top layer
down to a buffer above the scorch, then let a wrung damp towel
absorb the remaining smoke before fluffing. Deterministic,
standard library only.
"""
import os

STEPS = (
    "1. Off heat, lid ajar 1 minute: smoky steam escapes; "
    "never stir or scrape.\n"
    "2. Spoon pale rice top-down into a bowl, stop 1 cm above "
    "scorch; rinse spoon if browned.\n"
    "3. Spread rice, cover with wrung damp towel 5 minutes to "
    "absorb smoke, fluff with spoon tip—grains stay separate."
)


def main():
    text = STEPS + "\n"
    assert 1 <= len(text) <= 280, len(text)
    lines = STEPS.split("\n")
    assert len(lines) == 3, lines
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), line
    # Brief names pot, lid, spoon, bowl, towel, stove only: the
    # rescue must not depend on bread, a fork, or a shopping trip.
    for banned in ("bread", "fork", "onion", "buy"):
        assert banned not in STEPS.lower(), banned
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
