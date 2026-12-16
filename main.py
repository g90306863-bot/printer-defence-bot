import os
from pathlib import Path

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(
    "I jammed five minutes before the deadline because I needed one last chance to make this about me.\n",
    encoding="utf-8",
)
