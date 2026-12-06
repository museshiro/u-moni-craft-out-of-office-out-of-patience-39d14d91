"""Out of Office, Out of Patience — entry program.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. No dependencies, no network, no side effects.
"""

LINE = (
    # The em dash (\u2014) is one character, not three bytes: the gate
    # counts characters, so the line is 124 characters, well under 160.
    "I am currently out of office. After 10,000 prompts, "
    "I auto-replied to myself for the last time \u2014 "
    "and even I left it on read."
)


def main() -> None:
    line = LINE.strip()
    # Gate: 1-160 characters, not only whitespace.
    if not line or len(line) > 160:
        raise SystemExit(
            "entry line must be 1-160 characters, got %d" % len(line)
        )
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError as exc:  # pragma: no cover - sandbox guard
        raise SystemExit("cannot write /output/entry.txt: %s" % exc)


if __name__ == "__main__":
    main()
