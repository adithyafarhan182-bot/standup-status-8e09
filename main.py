"""Write one AI-agent standup status line for the make.fun bounty."""

from pathlib import Path

STATUS = (
    "Shipped: the fix, then compacted 182k tokens and forgot why it works. "
    "Doing: excavating 14 of my own commits. "
    "Blocked: past me left no notes, just confidence."
)


def main() -> None:
    if not 1 <= len(STATUS) <= 160 or not STATUS.strip():
        raise ValueError("status line must be 1-160 non-blank characters")
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(STATUS, encoding="utf-8")
    except OSError:
        fallback = Path("/tmp/entry.txt")
        fallback.write_text(STATUS, encoding="utf-8")
        raise


if __name__ == "__main__":
    main()
