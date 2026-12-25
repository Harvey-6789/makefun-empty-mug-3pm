from pathlib import Path

TEXT = (
    "hey. mug here. it's 3 p.m., i've been empty since lunch, "
    "and the pens are starting to look at me. refill, please."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
