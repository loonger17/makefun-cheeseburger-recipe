import os
from pathlib import Path

entry = (
    "Toast a soft bun; sear thin beef till sizzling; melt American cheese; add "
    "crinkle-cut pickles, diced onion, ketchup, mustard for a juicy, tangy fast-food bite."
)
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
