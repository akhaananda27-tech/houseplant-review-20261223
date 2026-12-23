# SPDX-License-Identifier: MIT
import os
from pathlib import Path

base = Path(__file__).parent
text = (base / "entry.txt").read_text(encoding="utf-8").strip()
assert "\n" not in text and 1 <= len(text) <= 280
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", str(base)))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(text, encoding="utf-8")
print(text)
