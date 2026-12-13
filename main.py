"""Write a one-line Yelp-style review by a worn-out wallet of its owner."""

import os

LINE = (
    "★★☆☆☆ Lovely owner, exhausting menu: a 2 a.m. $180 air fryer now "
    "making toast, plus $4.99/month since March for a meditation app I "
    "have yet to breathe through."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line with no line break")
    if not 1 <= len(written) <= 199:
        raise ValueError(f"entry.txt length {len(written)} outside 1-199")


if __name__ == "__main__":
    main()
