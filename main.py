"""Write the reusable cold-email subject-line formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Formula: {Name}, {Company}'s {noticed detail} → {desired result} without {pain avoided}\n"
    "Example: Maya, Fernway's sign-up wall blocks checkout → more paid orders without needing discount codes"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
