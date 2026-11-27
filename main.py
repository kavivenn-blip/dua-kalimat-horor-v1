"""Two-Sentence Horror — entry program.

Writes one original two-sentence horror story (169 code points) to
/output/entry.txt, UTF-8, no BOM, no trailing newline. No network, no
dependencies beyond the Python standard library. Deterministic: the same
bytes on every run.
"""

import os

STORY = (
    "The dentist found a tooth in my mouth that isn't mine. "
    "It has my name engraved on it, in handwriting I stopped using "
    "when I was nine, and it has been growing since then."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
