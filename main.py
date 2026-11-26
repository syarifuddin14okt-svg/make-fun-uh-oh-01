#!/usr/bin/env python3
"""One word an agent says when it has no idea what to do: buffering."""
import os

WORD = "buffering"


def verify_output() -> None:
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == WORD, "output must match WORD exactly"
    assert 1 <= len(data) <= 99, "output must be 1-99 chars"
    print(f"verified {len(data)} chars, byte-identical")


def main() -> None:
    assert 1 <= len(WORD) <= 99, "word must be 1-99 chars"
    assert WORD.strip(), "word must not be whitespace-only"
    assert "\n" not in WORD and " " not in WORD, "one word only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"wrote {len(WORD)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
