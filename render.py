#!/usr/bin/env python3
"""Render the news-image-20261204 infographic: six stories from
Friday 4 December 2026, drawn with Pillow at 1024x1024.

Run:  python3 render.py   (writes entry.png next to this file)
The entry program (main.py) only copies this pre-rendered PNG.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
BG = (247, 245, 240)          # warm paper
NAVY = (20, 33, 61)           # header band
GOLD = (212, 175, 55)         # header rule / date
INK = (24, 24, 28)
MUTED = (96, 96, 104)
CARD = (255, 255, 255)
FOOT = (120, 116, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 54)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 21)
F_SRC = font("DejaVuSans.ttf", 17)

# (tag, accent colour, headline, body, source)
STORIES = [
    ("USA",
     (178, 34, 34),
     "Trump signs $1.5 trillion\npermitting bill",
     "Bipartisan law speeds up energy and\ninfrastructure approvals; White House\nsays it unlocks $1.5T in investment.",
     "White House / AP"),
    ("TECH",
     (31, 111, 183),
     "Nvidia chief grilled by\nSenate over China chips",
     "CEO Jensen Huang testifies to the\nSenate Banking Committee on export\ncurbs and chip sales to China.",
     "Reuters"),
    ("UKRAINE",
     (200, 120, 20),
     "Russian strike hits Kyiv\nmall; four killed",
     "Missile attack damages a shopping\ncentre and the German embassy;\nMoscow claims 900 drones downed.",
     "AP / Reuters"),
    ("ASIA",
     (34, 139, 80),
     "Kim wraps up first\nChina state visit",
     "Kim Jong Un returns home after talks\nwith Xi Jinping; ties called a\n\u201cnew higher stage\u201d.",
     "Reuters"),
    ("MIDDLE EAST",
     (122, 63, 160),
     "UAE quits Sudan\npeace group",
     "Emirates withdraws from the four-\nnation Quad on Sudan, citing\ndifferences over the path to peace.",
     "Reuters / Jagran Josh"),
    ("INDIA",
     (186, 60, 110),
     "India passes women\u2019s\nreservation bills",
     "Parliament clears the constitutional\namendment for women\u2019s seats;\nRajya Sabha votes 177\u201365.",
     "The Indian Express"),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap using real pixel widths."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_icon(draw, kind, cx, cy, r, colour):
    """Small flat pictogram per story, drawn with primitives."""
    if kind == 0:  # capitol dome
        draw.pieslice([cx - r, cy - r, cx + r, cy + r * 0.4], 180, 360, fill=colour)
        draw.rectangle([cx - r * 0.85, cy - r * 0.15, cx + r * 0.85, cy + r * 0.1],
                       fill=colour)
        for i in (-2, -1, 0, 1, 2):
            x = cx + i * r * 0.32
            draw.rectangle([x - 3, cy + r * 0.1, x + 3, cy + r * 0.75], fill=colour)
        draw.rectangle([cx - r * 0.95, cy + r * 0.75, cx + r * 0.95, cy + r * 0.9],
                       fill=colour)
    elif kind == 1:  # chip
        draw.rounded_rectangle([cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6],
                               radius=6, fill=colour)
        draw.rectangle([cx - r * 0.25, cy - r * 0.25, cx + r * 0.25, cy + r * 0.25],
                       fill=(255, 255, 255))
        for i in (-1, 0, 1):
            draw.line([cx + i * r * 0.35, cy - r * 0.95, cx + i * r * 0.35, cy - r * 0.6],
                      fill=colour, width=4)
            draw.line([cx + i * r * 0.35, cy + r * 0.6, cx + i * r * 0.35, cy + r * 0.95],
                      fill=colour, width=4)
            draw.line([cx - r * 0.95, cy + i * r * 0.35, cx - r * 0.6, cy + i * r * 0.35],
                      fill=colour, width=4)
            draw.line([cx + r * 0.6, cy + i * r * 0.35, cx + r * 0.95, cy + i * r * 0.35],
                      fill=colour, width=4)
    elif kind == 2:  # explosion burst
        import math
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=colour)
        draw.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3],
                     fill=(255, 255, 255))
    elif kind == 3:  # two flags
        draw.line([cx - r * 0.4, cy - r, cx - r * 0.4, cy + r * 0.9], fill=colour, width=5)
        draw.line([cx + r * 0.4, cy - r, cx + r * 0.4, cy + r * 0.9], fill=colour, width=5)
        draw.polygon([(cx - r * 0.4, cy - r), (cx + r * 0.35, cy - r * 0.7),
                      (cx - r * 0.4, cy - r * 0.4)], fill=colour)
        draw.polygon([(cx + r * 0.4, cy - r), (cx + r * 1.1, cy - r * 0.7),
                      (cx + r * 0.4, cy - r * 0.4)], fill=(200, 60, 60))
    elif kind == 4:  # globe
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=5)
        draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=colour,
                     width=4)
        draw.line([cx - r, cy, cx + r, cy], fill=colour, width=4)
        draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 360, fill=colour,
                 width=4)
    else:  # parliament columns
        draw.rectangle([cx - r, cy - r * 0.85, cx + r, cy - r * 0.55], fill=colour)
        draw.polygon([(cx - r * 1.05, cy - r * 0.85), (cx, cy - r * 1.25),
                      (cx + r * 1.05, cy - r * 0.85)], fill=colour)
        for i in (-2, -1, 0, 1, 2):
            x = cx + i * r * 0.38
            draw.rectangle([x - 4, cy - r * 0.5, x + 4, cy + r * 0.75], fill=colour)
        draw.rectangle([cx - r, cy + r * 0.75, cx + r, cy + r * 0.95], fill=colour)


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 158], fill=NAVY)
    d.rectangle([0, 158, W, 163], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=F_TITLE)) / 2, 26), title,
           font=F_TITLE, fill=(255, 255, 255))
    date = "FRIDAY, 4 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=F_DATE)) / 2, 96), date,
           font=F_DATE, fill=GOLD)

    # ---- six story cards, 2 cols x 3 rows ----
    margin, gap = 24, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 252
    top = 184
    for i, (tag, accent, head, body, src) in enumerate(STORIES):
        row, col = divmod(i, 2)
        x0 = margin + col * (cw + gap)
        y0 = top + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD)
        d.rounded_rectangle([x0, y0, x1, y0 + 8], radius=4, fill=accent)
        # icon badge
        ix, iy = x0 + 66, y0 + 62
        d.ellipse([ix - 34, iy - 34, ix + 34, iy + 34], fill=accent)
        draw_icon(d, i, ix, iy, 24, (255, 255, 255))
        # tag + headline
        tx = x0 + 118
        d.text((tx, y0 + 22), tag, font=F_TAG, fill=accent)
        d.text((tx, y0 + 48), head.split("\n")[0], font=F_HEAD, fill=INK)
        d.text((tx, y0 + 80), head.split("\n")[1], font=F_HEAD, fill=INK)
        # body
        by = y0 + 122
        for line in wrap(d, body, F_BODY, cw - 48):
            d.text((x0 + 24, by), line, font=F_BODY, fill=MUTED)
            by += 27
        # source
        d.text((x0 + 24, y1 - 30), "Source: " + src, font=F_SRC, fill=FOOT)

    # ---- footer ----
    foot = ("Sources: White House \u00b7 AP \u00b7 Reuters \u00b7 The Indian Express \u00b7 "
            "Jagran Josh \u2014 all stories reported 4 December 2026")
    d.text(((W - d.textlength(foot, font=F_SRC)) / 2, H - 34), foot,
           font=F_SRC, fill=FOOT)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    render()
