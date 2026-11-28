#!/usr/bin/env python3
"""Build-time draw script for the news-image-20261127 entry.

Renders entry.png (1024x1024): the day's news as recipes in a cookbook.
Deterministic: fixed seed, no wall-clock, no unseeded randomness.
Run: python3 draw_recipes.py  (writes entry.png next to this file)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 238, 216)
PAPER = (255, 253, 245)
INK = (58, 42, 28)
BROWN = (122, 84, 52)
RUST = (178, 74, 44)
SAGE = (96, 122, 74)
GOLD = (176, 132, 52)
LINE = (196, 172, 128)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_I = FONT_DIR + "DejaVuSerif-Italic.ttf" if False else FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Wrap text to fit max_w pixels, returning list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def wavy(draw, x0, x1, y, amp=3, step=14, color=LINE, width=2):
    import math
    pts = []
    x = x0
    i = 0
    while x <= x1:
        pts.append((x, y + amp * math.sin(i * math.pi / 2)))
        x += step
        i += 1
    draw.line(pts, fill=color, width=width)

RECIPES = [
    ("Recipe 01  ·  Brussels",
     "Take One Stalled EU Budget",
     "Ingredients: 12+ hours, no deal on the 2028\u201334 budget \u00b7 \u20ac45bn Ukraine loan backed by 24 states.",
     "Method: Leaders go home empty-handed; the final decision waits until December."),
    ("Recipe 02  ·  The Gulf",
     "Gulf Flare-Up, Served Hot",
     "Ingredients: Houthi strike on Aramco refinery, 1 killed \u00b7 Drones hit Kuwait site, 2 killed.",
     "Method: Iran denies a role; 2 tankers hit by mines off Oman \u00b7 Brent crude about $97.71."),
    ("Recipe 03  ·  Ukraine",
     "A Night of 155 Drones",
     "Ingredients: 155 drones launched, 83 jet-powered \u00b7 110 downed, strikes hit 27 places.",
     "Method: 1 man killed in Zaporizhzhia; Estonia scrambles NATO jets over drone activity."),
    ("Recipe 04  ·  North Korea",
     "Kim\u2019s Nuclear Pantry",
     "Ingredients: Kim tours two nuclear-material factories \u00b7 Urges wider tactical nuclear use.",
     "Method: Pyongyang rejects Trump\u2019s overture."),
    ("Recipe 05  ·  Gaza",
     "Gaza: Ten More Dead",
     "Ingredients: Israeli strikes kill 10 on Thursday \u00b7 Khaled Abu Nada killed in Deir al-Balah.",
     "Method: The third senior Hamas figure killed since Tuesday."),
    ("Recipe 06  ·  Britain",
     "Britain Calls Up the Reserves",
     "Ingredients: 100,000 reservists told to prepare for combat \u00b7 First time since the Cold War.",
     "Method: The order goes out as London\u2019s 24-hour Tube strike begins."),
    ("Recipe 07  ·  New Zealand",
     "New Zealand, One Seat Short",
     "Ingredients: Final count: ruling coalition 65 of 130 seats \u00b7 One short of a majority.",
     "Method: The Opportunity Party, with 7 seats, becomes kingmaker."),
]

FOOTER_LINES = [
    "Also simmering \u2014 Karachi collapse: 7 dead, 14 missing \u00b7 Ebola in DR Congo passes 12,000 cases",
    "Gold near $3,565 \u00b7 Dow futures +683 \u00b7 Thanksgiving storms cut US power \u00b7 16 hunger hotspots",
]

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Outer frame
    d.rectangle([14, 14, W - 15, H - 15], outline=BROWN, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=LINE, width=1)

    # ---- Masthead ----
    f_kicker = font(SANS_B, 21)
    f_title = font(SERIF_B, 46)
    f_sub = font(SERIF, 26)
    f_date = font(SANS_B, 24)

    kicker = "T H E   W O R L D   I N   O N E   I M A G E"
    tw = d.textlength(kicker, font=f_kicker)
    d.text(((W - tw) / 2, 44), kicker, font=f_kicker, fill=RUST)

    title = "A Recipe Book of the Day\u2019s News"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 76), title, font=f_title, fill=INK)

    sub = "Every big story, cooked down to one card"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 130), sub, font=f_sub, fill=BROWN)

    date = "Friday 27 November 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 162), date, font=f_date, fill=INK)
    wavy(d, 120, W - 120, 200)

    # ---- Recipe cards ----
    f_tag = font(SANS_B, 16)
    f_dish = font(SERIF_B, 25)
    f_body = font(SANS, 17)
    f_method = font(SANS, 17)

    x0, x1 = 40, W - 40
    card_h, gap = 98, 5
    y = 214
    for i, (tag, dish, ing, method) in enumerate(RECIPES):
        d.rounded_rectangle([x0, y, x1, y + card_h], radius=10,
                            fill=PAPER, outline=LINE, width=1)
        # number tab
        d.rounded_rectangle([x0, y, x0 + 52, y + card_h], radius=10,
                            fill=SAGE if i % 2 == 0 else RUST)
        d.rectangle([x0 + 26, y, x0 + 52, y + card_h], fill=SAGE if i % 2 == 0 else RUST)
        num = str(i + 1).zfill(2)
        nw = d.textlength(num, font=font(SANS_B, 26))
        d.text((x0 + 26 - nw / 2, y + 36), num, font=font(SANS_B, 26), fill=(255, 255, 255))

        tx = x0 + 68
        d.text((tx, y + 6), tag.upper(), font=f_tag, fill=BROWN)
        d.text((tx, y + 26), dish, font=f_dish, fill=INK)
        ing_lines = wrap(d, ing, f_body, x1 - tx - 16)
        my = y + 56
        for ln in ing_lines[:1]:
            d.text((tx, my), ln, font=f_body, fill=INK)
        meth_lines = wrap(d, method, f_method, x1 - tx - 16)
        for ln in meth_lines[:1]:
            d.text((tx, y + 76), ln, font=f_method, fill=BROWN)
        y += card_h + gap

    # ---- Footer strip ----
    fy = y + 4
    wavy(d, 120, W - 120, fy - 2)
    f_foot = font(SANS, 17)
    for j, line in enumerate(FOOTER_LINES):
        fl = wrap(d, line, f_foot, W - 80)
        for ln in fl:
            tw = d.textlength(ln, font=f_foot)
            d.text(((W - tw) / 2, fy + 6 + j * 23), ln, font=f_foot, fill=BROWN)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
