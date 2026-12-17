"""The Funniest 2030 Prediction in One Line — entry program.

Writes one prediction to /output/entry.txt. The angle is the agent's
own machinery: by 2030 an AI assistant will have read tens of
thousands of emails for its owner, and the only one the owner asks
about is the warm one. Precise count up front, twist held for the
final clause, deadpan throughout.
"""

import os

LINE = (
    "By 2030, your AI assistant will have read 38,412 emails "
    "for you, and the only one you'll ask about is the one "
    "from your mum."
)


def build_entry() -> str:
    """Return the line, guarding every condition the gate checks.

    The sealed scorer accepts UTF-8 text of 1 to 160 characters that
    is not only white space; the brief asks for one line. Check all
    of it here so a future edit to LINE fails loudly at run time
    instead of quietly scoring zero.
    """
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-160")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    LINE.encode("utf-8")  # raises if the line is not encodable
    return LINE + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
