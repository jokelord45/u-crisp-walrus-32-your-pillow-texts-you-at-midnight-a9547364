import os

TEXT = (
    "midnight, u up? it's your pillow, you've flipped me six times and drooled "
    "on my good side, so at least stop snoring in my ear."
)


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith(".")
    assert "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(len(TEXT), oct(os.stat(path).st_mode & 0o777), path)
    print(TEXT)


if __name__ == "__main__":
    main()
