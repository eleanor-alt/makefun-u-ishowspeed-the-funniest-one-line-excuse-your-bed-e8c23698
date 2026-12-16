"""Writes one funny line: the bed's excuse for not letting you get up."""

import os

ENTRY = (
    "I'm not trapping you — your pillow flipped you to the cold side, "
    "the warm blanket locked us in, and Monday's outside calling it a "
    "wellness check, so five more minutes isn't laziness, it's self-defense."
)


def validate(text):
    assert isinstance(text, str), "entry must be text"
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == text, "entry must round-trip as UTF-8"
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not pad its line with spaces"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    lowered = text.lower()
    assert "http" not in lowered and "www." not in lowered, "entry must carry no links"
    assert text.startswith("I'm"), "the bed must speak in its own voice"


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
