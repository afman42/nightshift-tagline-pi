"""Write Nightshift's deterministic contest tagline."""

import os
from pathlib import Path

TAGLINE = "Nightshift counts x402 agent payments on-chain. Every correction gets published."


def main() -> None:
    assert TAGLINE and TAGLINE.splitlines() == [TAGLINE], "Tagline must be a single line"
    assert len(TAGLINE.split()) <= 14, "Tagline must contain at most 14 words"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE, encoding="utf-8")
    print(TAGLINE)


if __name__ == "__main__":
    main()
