"""One-sentence office joke entry for make.fun.

Writes a single office-life joke to /output/entry.txt.
The gate requires UTF-8 text of 1 to 199 characters.
"""

import os

JOKE = "Our stand-up finally got honest when the board listed 'pretending this sprint is fine' as the blocker."


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry text must be 1 to 199 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
