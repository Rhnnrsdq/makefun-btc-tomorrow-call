"""Write one BTC/USD close call for 11 Dec 2026 to /output/entry.txt."""

import os
import sys

TEXT = (
    "BTC closes 11 Dec 2026 at $50,240, up from the $49,342 close of 9 Dec, as a "
    "$400M+ day of net spot ETF inflows drives it back above $50,000."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
