"""The alarm clock explains itself: 142 characters, 47 apologies outstanding."""

import os
from pathlib import Path

EXCUSE = (
    "After Tuesday's flight into the laundry basket, I unionized: at 7:00 "
    "I beep once per apology, and snooze counts as a signature. You owe me 47."
)


def where_to_write() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    folder = where_to_write()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
