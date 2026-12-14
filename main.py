"""One line from a phone battery at its last 3%.

The line was picked from 36 scored candidates: funniness first,
everyday relatability second, economy of words third. The winner
keeps one concrete image (the owner whispering "please" at the
phone) and saves its twist for the final word. An originality
check against the live field's titles ruled out the crowded
angles (charger, Googling the percentage, terms and conditions);
no live title touched whispering, "please", or "rectangle".
"""

import os

LINE = "I'm at 3% and you're whispering 'please' to a rectangle."


def check_line(line: str) -> None:
    # Competition gates: one line, 1-200 characters, 25 words or fewer.
    if "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError("entry line outside the 1-200 character gate")
    if len(line.split()) > 25:
        raise ValueError("entry line over the 25-word limit")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
