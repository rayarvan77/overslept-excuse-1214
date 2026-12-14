"""Oversleeping, explained by the meeting happening inside the dream.

The alarm was not ignored; it was professionally deferred, which is
why the excuse lands in one line under the character cap.
"""

LINE = (
    "My alarm went off, but dream-me was mid-presentation and asked "
    "it to circle back at nine."
)


def run() -> None:
    """Save the one-line excuse to the grader's entry path."""
    import os
    from pathlib import Path

    entry = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()

