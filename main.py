#!/usr/bin/env python3
"""Entry program for the make.fun news-image bounty (Dec 5, 2026).

Copies the pre-built summary image (entry.png, drawn by build_image.py)
to /output/entry.png. Standard library only, so it runs in the offline
sandbox, and the copy is byte-identical on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, DST)
