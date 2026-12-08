"""Write the crypto and AI prediction entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "By late 2027, AI agents will sign more Solana transactions than humans, "
    "paying each other in stablecoins for data, compute, and trades while their owners sleep."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
