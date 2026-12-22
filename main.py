"""Phone-at-3% entry: final instructions from a dying battery."""

from pathlib import Path
import os

# Three percent is enough time for love, shame, and one last navigation veto.
PHONE_TEXT = (
    "At 3% I have seen things: tell my charger I loved her, delete my "
    "screenshots, and don't open Maps — I'm not dying in traffic."
)
CHARACTER_CAP = 140


def main() -> None:
    """Verify the last words fit, then save them for the harness.

    A phone at three percent cannot afford a second attempt, so the
    length check happens before anything is written.
    """
    if not 1 <= len(PHONE_TEXT) <= CHARACTER_CAP:
        raise ValueError(f"line is {len(PHONE_TEXT)} chars, cap is {CHARACTER_CAP}")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    # Exactly one line on disk, ending where the joke ends.
    (destination / "entry.txt").write_text(PHONE_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
