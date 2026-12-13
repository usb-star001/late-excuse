"""Writes one line to /output/entry.txt: the funniest excuse for being late."""

import os

LINE = "Sorry I'm late: my alarm went off at 7:00, we negotiated until 7:40, and settled on 8:15."


def check_gate(text: str) -> None:
    """Refuse to write anything the sealed gate would reject."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, out)  # atomic: the grader never sees a partial file


if __name__ == "__main__":
    main()
