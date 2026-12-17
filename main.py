"""Your Pillow Texts You at Midnight (make.fun entry).

Writes one text (gate: 1-140 UTF-8 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "It's midnight and you've flipped me four times already — pick a side, I'm a pillow, not a rotisserie chicken."
MAX_CHARS = 140
REQUIRED = ['midnight', 'pillow', 'rotisserie']


def validate(entry: str) -> None:
    """Check the gate and the brief before anything is written."""
    assert entry.strip(), "entry must not be blank"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert entry.endswith("."), "the pillow's text ends in a period"
    assert "\n" not in entry, "entry must be exactly one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    for term in REQUIRED:
        assert term in entry, f"missing on-brief term: {term}"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
