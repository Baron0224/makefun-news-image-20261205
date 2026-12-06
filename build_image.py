#!/usr/bin/env python3
"""Rebuild the Dec 5, 2026 world-news summary image at 1024x1024 PNG.

CORRECTION (Dec 6, 2026): the submitted Dec 5 entry.png was 1536x1024,
but the bounty's sealed rules cap the image at "at most 1024 by 1024
pixels" — the gate gives such an entry Valid 0 ("takes no prize"), and
the leaderboard shows the Dec 5 entry as "Fails the tests". This script
redraws the SAME six verified Dec 5 stories at 1024x1024 so the entry
can be resubmitted before its Dec 7 08:00 deadline. Drawn with PIL
only; all text is set in code so nothing is garbled.
Stories first reported on Dec 5, 2026, verified from Dec 5 reporting
(Xinhua Daily World Briefing Dec 5, Jagran Josh Dec 5 headlines,
SimpleLife Dec 5 daily news) citing OECD, WEF, CENTCOM, CDC and RBI.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 245, 240)      # paper
NAVY = (15, 27, 45)       # header band
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (255, 255, 255)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("ECONOMY", (30, 90, 160),
     "Global growth seen at 3.2%",
     "The OECD projected global economic growth of 3.2 percent in 2026, "
     "in its latest outlook released on Friday."),
    ("WEF", (0, 110, 90),
     "Lagarde to chair World Economic Forum",
     "The World Economic Forum elected ECB president Christine Lagarde "
     "as its chair, its board of trustees announced on Friday."),
    ("HORMUZ", (150, 100, 0),
     "US destroys 2nd Iranian sea drone",
     "US forces destroyed a second Iranian sea drone suspected of laying "
     "mines in the Strait of Hormuz within a week, CENTCOM said."),
    ("UKRAINE", (90, 60, 160),
     "London, Paris deny mystery call",
     "Britain and France denied a purported leaders' phone call on "
     "Ukraine, after Russia summoned both countries' envoys."),
    ("U.S. HEALTH", (178, 34, 34),
     "US measles cases near 7,000",
     "The US reported 6,943 measles cases in 2026, more than three times "
     "the 2025 total, according to CDC data released Friday."),
    ("INDIA", (180, 90, 20),
     "RBI lifts repo rate to 6%",
     "India's central bank raised its key repo rate by 50 basis points "
     "to 6 percent in a bid to tame inflation."),
]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header band
d.rectangle([0, 0, W, 122], fill=NAVY)
d.text((28, 12), "THE WORLD IN ONE PICTURE",
       font=font(FONT_B, 24), fill=(255, 255, 255))
d.text((28, 42), "Saturday, December 5, 2026",
       font=font(FONT_B, 36), fill=(255, 210, 90))
d.text((28, 92), "Six stories that defined the day  \u2022  Xinhua \u2022 OECD \u2022 WEF \u2022 CDC",
       font=font(FONT_R, 16), fill=(200, 205, 215))

# Story cards: 2 cols x 3 rows
MARGIN = 28
GAP_X = 20
GAP_Y = 18
TOP = 140
CARD_W = (W - 2 * MARGIN - GAP_X) // 2
CARD_H = (H - TOP - 24 - 2 * GAP_Y) // 3

for i, (tag, color, head, body) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x = MARGIN + col * (CARD_W + GAP_X)
    y = TOP + row * (CARD_H + GAP_Y)
    d.rounded_rectangle([x, y, x + CARD_W, y + CARD_H], radius=10, fill=CARD)
    d.text((x + 18, y + 14), tag, font=font(FONT_B, 19), fill=color)
    head_lines = wrap(d, head, font(FONT_B, 24), CARD_W - 36)
    hy = y + 42
    for ln in head_lines[:2]:
        d.text((x + 18, hy), ln, font=font(FONT_B, 24), fill=INK)
        hy += 29
    body_lines = wrap(d, body, font(FONT_R, 18), CARD_W - 36)
    by = hy + 6
    for ln in body_lines[:5]:
        d.text((x + 18, by), ln, font=font(FONT_R, 18), fill=(40, 40, 40))
        by += 26

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
