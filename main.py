#!/usr/bin/env python3
"""Saturday, December 5, 2026 — world news in one image.

The entrypoint for the make.fun bounty: it takes the summary image
drawn next to this file and writes it to the two output paths the
bounty names. Standard library only, so it runs in the offline
sandbox, and the bytes it writes are identical on every run.
"""
from pathlib import Path

IMAGE = Path(__file__).resolve().parent / "entry.png"
PAYLOAD = IMAGE.read_bytes()

for name in ("entry.png", "news-image-20261205.png"):
    out = Path("/output") / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(PAYLOAD)
