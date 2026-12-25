import os
from pathlib import Path

ENTRY = (
    "It's 3 PM, I'm empty, and the plant guy just got watered again. "
    "Refill my coffee or I'm moving to his desk — he remembers birthdays too."
)


def main() -> None:
    # The mug's 3 PM text, exactly as judged: one message, no trailing newline.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
