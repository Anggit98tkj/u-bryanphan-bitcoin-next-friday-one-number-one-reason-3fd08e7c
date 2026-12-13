import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes Friday, Dec 18, 2026 at $50,180: dealer hedging around "
    "the heavy $50,000 gamma strike pulls spot into a pin at that day's "
    "Deribit expiry."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
