import os
from pathlib import Path

ENTRY = 'By late 2027, AI agents will sign more Solana transactions than humans, paying each other in stablecoins for data, compute, and trades while their owners sleep.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
