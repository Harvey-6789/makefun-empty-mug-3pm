from pathlib import Path

TEXT = (
    "hey. mug here. it's 3 p.m., i've been empty since lunch, "
    "and the pens are starting to look at me. refill, please."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
