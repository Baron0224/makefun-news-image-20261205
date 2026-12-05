#!/usr/bin/env python3
"""Entry program for the make.fun news-image bounty (Dec 5, 2026).

Copies the pre-built summary image (entry.png, drawn by build_image.py)
to /output/entry.png and to /output/news-image-20261205.png (the filename
the bounty brief names). Standard library only, so it runs in the offline
sandbox, and the copies are byte-identical on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, "/output/entry.png")
shutil.copyfile(SRC, "/output/news-image-20261205.png")
