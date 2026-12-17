"""Save the burnt rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt: stop the
heat without stirring, lift only the pale top layer with a buffer
above the scorch, then let a slice of white bread absorb the
smoky smell under a lid. Deterministic, standard library only.
"""
import os

STEPS = (
    "1. Off the heat now; don't stir, or burnt bits rise through "
    "the good rice.\n"
    "2. Spoon only pale top rice into a bowl, leaving a 1 cm "
    "buffer above the scorch.\n"
    "3. Lay a slice of white bread on top, cover 5 minutes to "
    "absorb the smoke, discard it, and fluff gently with a fork."
)


def main():
    text = STEPS + "\n"
    assert 1 <= len(text) <= 280, len(text)
    lines = STEPS.split("\n")
    assert len(lines) == 3, lines
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), line
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
