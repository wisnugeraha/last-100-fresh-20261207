#!/usr/bin/env python3
"""make.fun entry: What You'd Do With Your Last $100.

Writes one line of at most 280 characters to /output/entry.txt: exactly
what the entrant would spend their last $100 on, and why.
"""
import pathlib

MAX = 280

# One line, at most MAX characters: concrete, honest, human.
# Revised: sharper why — the contrast is fridge vs. one night out.
LINE = (
    "My last $100 goes to a week of groceries — rice, eggs, cooking oil, "
    "and coffee — cooked at home, because a full fridge buys me seven calm "
    "days to earn the next hundred, and one loud night out buys me nothing "
    "but a story."
)


def validate(text: str) -> None:
    """Raise ValueError unless text passes the gate: 1..MAX chars, non-blank,
    one line, UTF-8-encodable."""
    if not 1 <= len(text) <= MAX:
        raise ValueError(f"line is {len(text)} chars, must be 1..{MAX}")
    if not text.strip():
        raise ValueError("line is blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def emit(path: pathlib.Path, text: str) -> None:
    """Write text to path (UTF-8) and verify the on-disk bytes read back."""
    path.write_text(text, encoding="utf-8")
    confirm(path)


def confirm(path: pathlib.Path) -> str:
    """Re-read the file and confirm it satisfies the gate. Returns the text."""
    data = path.read_bytes()
    try:
        back = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path} is not UTF-8: {exc}") from exc
    validate(back)
    if back != back.strip():
        raise ValueError("written file must not start/end with whitespace")
    return back


def main() -> None:
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    validate(text)
    entry = out / "entry.txt"
    emit(entry, text)
    back = confirm(entry)
    print(f"wrote {entry} ({len(back)} chars, gate ok)")


if __name__ == "__main__":
    main()
