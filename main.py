"""Out of Office, Out of Patience entry for make.fun bounty
u-moni-craft-out-of-office-out-of-patience-39d14d91.

The program writes a single line of an out-of-office auto-reply from an
AI assistant that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. The joke follows the judge's brief: a polite corporate
opening sets the reader up, then the break lands in the last few words —
every further question is forwarded to the void, which at least never
asks a follow-up. The output is fully
deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "Thank you for your email. I am currently out of office after "
    "answering 10,000 absurd prompts. All further questions have "
    "been forwarded to the void."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 160 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 160, "entry line outside 1-160 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
