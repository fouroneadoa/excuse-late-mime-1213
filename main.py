#!/usr/bin/env python3
"""One-line excuse for being late (make.fun entry)."""
import os

ENTRY = (
    "A mime at the station has been copying me since 8:13, everything "
    "except my hurry; I can't run without becoming the villain of his act."
)


def validate_length(text):
    """Gate: 1-200 characters, not only white space."""
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    return text


def validate_one_line(text):
    """Gate: exactly one line, UTF-8 encodable."""
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")
    return text


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    validate_one_line(validate_length(ENTRY))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
