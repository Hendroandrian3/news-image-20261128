#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: a newspaper front page summing up
Saturday 28 November 2026 world news. Output: entry.png (1024x1024, <1 MiB).
All facts verified 29 Nov 2026 from AP, Reuters, AFP, USGS, CEC/CNA.
Run: python3 draw.py  (writes entry.png next to this file)"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (11, 31, 58)
GOLD = (232, 184, 75)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, fnt, color, leading=None):
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 14), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 76), "SATURDAY  28  NOVEMBER  2026", font=SANS_B(28), fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 124], fill=GOLD)

# ---------- lead story: Afghanistan school blast ----------
d.rectangle([24, 140, W - 24, 428], fill=CARD, outline=LINE, width=2)
# schoolhouse icon with flame (right side of lead card)
bx, by = 800, 170
d.polygon([(bx, by + 60), (bx + 75, by), (bx + 150, by + 60)], fill=NAVY)
d.rectangle([bx + 12, by + 60, bx + 138, by + 150], fill=(235, 230, 218), outline=NAVY, width=3)
d.rectangle([bx + 62, by + 105, bx + 88, by + 150], fill=NAVY)
d.rectangle([bx + 26, by + 78, bx + 48, by + 100], fill=(255, 255, 255), outline=NAVY, width=2)
d.rectangle([bx + 102, by + 78, bx + 124, by + 100], fill=(255, 255, 255), outline=NAVY, width=2)
# crack + flame above roof
d.line([(bx + 75, by - 2), (bx + 65, by - 22), (bx + 78, by - 34), (bx + 70, by - 52)], fill=RED, width=4)
d.polygon([(bx + 70, by - 58), (bx + 92, by - 26), (bx + 82, by - 6), (bx + 58, by - 6), (bx + 52, by - 26)], fill=(230, 90, 20))
d.polygon([(bx + 70, by - 34), (bx + 82, by - 14), (bx + 76, by - 4), (bx + 62, by - 4), (bx + 58, by - 14)], fill=(245, 200, 40))
d.text((bx + 75, 384), "KUNAR", font=SANS_B(24), fill=NAVY, anchor="ma")

x = 48
y = 158
d.text((x, y), "AFGHANISTAN  ·  KUNAR PROVINCE", font=SANS_B(22), fill=RED)
y = 192
y = text_block(x, y, wrap("Blast beside Afghan school kills at least 10 children", SERIF_B(38), 720), SERIF_B(38), INK)
y += 8
text_block(x, y, wrap("A mining explosives store blows up next to a school in Asadabad; about 110 people are wounded, most of them children.", SANS(23), 720), SANS(23), GREY)

# ---------- 2x2 grid ----------
cards = [
    ("ISRAEL", "Netanyahu offers rival Eisenkot first turn as PM",
     "A rotation unity deal to break the deadlock after October's hung election.", "ballot"),
    ("NEW YORK  ·  USA", "Macy's 100th parade marches — two days late",
     "First-ever weather postponement ends in a sunny Saturday do-over.", "balloon"),
    ("CALIFORNIA  ·  USA", "Magnitude 5.0 quake shakes Los Angeles",
     "LAX windows shatter; a Delta jet aborts its landing. No major damage.", "seismo"),
    ("TAIWAN", "Voters split the map in nine-in-one elections",
     "KMT 11, DPP 10; the DPP doubles its haul and flips Taichung.", "bars"),
]
gx, gy, cw, ch, gap = 24, 446, 478, 238, 20
for i, (kick, head, sub, icon) in enumerate(cards):
    cx = gx + (i % 2) * (cw + gap)
    cy = gy + (i // 2) * (ch + gap)
    d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=2)
    # icon box
    ix, iy, iw, ih = cx + 14, cy + 14, 92, 92
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(235, 230, 218), outline=LINE, width=1)
    if icon == "ballot":
        d.rectangle([ix + 18, iy + 40, ix + 74, iy + 82], fill=NAVY)
        d.rectangle([ix + 14, iy + 34, ix + 78, iy + 44], fill=GOLD)
        d.rectangle([ix + 38, iy + 12, ix + 54, iy + 38], fill=(255, 255, 255), outline=INK, width=2)
        d.text((ix + 46, iy + 56), "✓", font=SANS_B(26), fill=(255, 255, 255), anchor="ma")
    elif icon == "balloon":
        d.ellipse([ix + 22, iy + 8, ix + 70, iy + 62], fill=(178, 34, 34), outline=(120, 20, 20), width=2)
        d.ellipse([ix + 38, iy + 8, ix + 54, iy + 62], fill=(210, 60, 60))
        d.line([ix + 34, iy + 60, ix + 42, iy + 78], fill=(90, 60, 30), width=3)
        d.line([ix + 58, iy + 60, ix + 50, iy + 78], fill=(90, 60, 30), width=3)
        d.rectangle([ix + 42, iy + 78, ix + 50, iy + 86], fill=(120, 85, 50))
    elif icon == "seismo":
        pts = [(ix + 8, iy + 46), (ix + 22, iy + 46), (ix + 30, iy + 18), (ix + 38, iy + 74),
               (ix + 46, iy + 30), (ix + 54, iy + 62), (ix + 62, iy + 46), (ix + 84, iy + 46)]
        d.line(pts, fill=RED, width=4)
    elif icon == "bars":
        d.rectangle([ix + 16, iy + 52, ix + 34, iy + 80], fill=NAVY)
        d.rectangle([ix + 40, iy + 38, ix + 58, iy + 80], fill=NAVY)
        d.rectangle([ix + 64, iy + 22, ix + 82, iy + 80], fill=GOLD)
        d.text((ix + 46, iy + 2), "11–10", font=SANS_B(18), fill=RED, anchor="ma")
    tx = cx + 120
    d.text((tx, cy + 16), kick, font=SANS_B(19), fill=RED)
    text_block(tx, cy + 44, wrap(head, SERIF_B(27), cw - 134), SERIF_B(27), INK)
    # sub at bottom of card
    text_block(tx, cy + 168, wrap(sub, SANS(19), cw - 134), SANS(19), GREY)

# ---------- footer ----------
d.rectangle([0, 950, W, H], fill=NAVY)
d.text((W // 2, 962), "Black Friday online sales hit a record $13.1bn, up 11%  ·  Sources: AP · Reuters · AFP · USGS · CEC",
       font=SANS(19), fill=(220, 220, 220), anchor="ma")
d.text((W // 2, 990), "make.fun — one day's news in one image",
       font=SANS(17), fill=GOLD, anchor="ma")

img.save("entry.png", "PNG", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
