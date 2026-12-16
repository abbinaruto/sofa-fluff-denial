"""Draw 'Sofa Fluff Denial': a golden retriever sitting very
proudly in the exploded stuffing of a sofa cushion, wearing
one piece of fluff as a hat, insisting it has never seen
this sofa before. Rendered at 2x, downscaled to 1024."""
import math
import random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (247, 232, 205))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(42)

WALL = (247, 232, 205)
FLOOR = (196, 141, 95)
SOFA = (74, 116, 140)
SOFA_D = (54, 90, 112)
GOLD = (232, 170, 74)
GOLD_D = (198, 132, 46)
CREAM = (252, 240, 214)
FLUFF = (255, 252, 246)
INK = (52, 38, 28)


def box(x0, y0, x1, y1):
    return [x * S for x in (x0, y0, x1, y1)]


def ellipse(x, y, rx, ry, **kw):
    d.ellipse(box(x - rx, y - ry, x + rx, y + ry), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=r * S, **kw)


def line(points, fill, width):
    d.line([(x * S, y * S) for x, y in points], fill=fill,
           width=width * S, joint="curve")


def fluff_cloud(x, y, r):
    for dx, dy, rr in [(0, 0, r), (-r * .7, r * .25, r * .65),
                       (r * .7, r * .25, r * .65), (-r * .35, -r * .4, r * .6),
                       (r * .35, -r * .4, r * .6)]:
        ellipse(x + dx, y + dy, rr, rr * .8, fill=FLUFF,
                outline=(226, 214, 196), width=2 * S)


# room: floor, rug, picture frame (crooked, of course)
d.rectangle(box(0, 760, 1024, 1024), fill=FLOOR)
for i in range(6):
    line([(0, 800 + i * 40), (1024, 790 + i * 40)], (178, 124, 80), 3)
ellipse(512, 905, 430, 95, fill=(170, 74, 64))
ellipse(512, 905, 380, 78, fill=(188, 92, 78))
d.polygon([(x * S, y * S) for x, y in
           [(120, 90), (330, 70), (340, 240), (130, 262)]], fill=(255, 250, 238),
          outline=(120, 84, 50), width=8 * S)
ellipse(228, 155, 55, 42, fill=GOLD)          # portrait of the culprit
ellipse(205, 128, 16, 26, fill=GOLD_D)
ellipse(252, 128, 16, 26, fill=GOLD_D)
ellipse(228, 172, 22, 15, fill=CREAM)
ellipse(228, 164, 7, 5, fill=INK)

# sofa: back, arms, one intact cushion, one exploded cushion
rrect(150, 330, 874, 700, 46, fill=SOFA, outline=SOFA_D, width=6 * S)
rrect(118, 470, 232, 760, 40, fill=SOFA_D)
rrect(792, 470, 906, 760, 40, fill=SOFA_D)
rrect(245, 545, 500, 690, 30, fill=(88, 132, 156), outline=SOFA_D, width=4 * S)
rrect(524, 545, 779, 690, 30, fill=(88, 132, 156), outline=SOFA_D, width=4 * S)
# the crime scene: torn hole in the right cushion
d.polygon([(x * S, y * S) for x, y in
           [(600, 575), (665, 555), (720, 585), (700, 650),
            (630, 665), (585, 625)]], fill=(38, 58, 74))
for x, y, r in [(620, 600, 34), (680, 590, 30), (655, 635, 36), (705, 625, 24)]:
    fluff_cloud(x, y, r)
for x in (210, 814):
    d.rectangle(box(x - 14, 748, x + 14, 800), fill=(90, 60, 36))

# fluff everywhere: floor drifts and airborne bits
for x, y, r in [(180, 850, 55), (330, 895, 70), (700, 890, 75),
                (855, 845, 55), (512, 930, 85), (250, 790, 40),
                (790, 790, 42)]:
    fluff_cloud(x, y, r)
for _ in range(46):
    x, y = rng.uniform(90, 934), rng.uniform(300, 800)
    r = rng.uniform(7, 20)
    ellipse(x, y, r, r * .75, fill=FLUFF + (225,))

# the dog, sitting proudly in the middle of it all
cx = 512
line([(cx + 120, 830), (cx + 235, 790), (cx + 265, 720)], GOLD_D, 44)  # tail
ellipse(cx + 262, 712, 30, 24, fill=CREAM)
ellipse(cx, 745, 150, 140, fill=GOLD)                    # body
ellipse(cx, 790, 95, 95, fill=CREAM)                     # chest
for sx in (-1, 1):                                       # front legs
    rrect(cx + sx * 78 - 30, 790, cx + sx * 78 + 30, 905, 26, fill=GOLD)
    ellipse(cx + sx * 78, 908, 42, 20, fill=CREAM)
    for t in (-16, 0, 16):
        line([(cx + sx * 78 + t, 898), (cx + sx * 78 + t, 916)], GOLD_D, 4)
ellipse(cx - 150, 880, 62, 30, fill=GOLD_D)              # haunches
ellipse(cx + 150, 880, 62, 30, fill=GOLD_D)
ellipse(cx, 545, 128, 112, fill=GOLD)                    # head
for sx in (-1, 1):                                       # ears
    d.polygon([(x * S, y * S) for x, y in
               [(cx + sx * 88, 470), (cx + sx * 165, 520),
                (cx + sx * 140, 665), (cx + sx * 78, 620)]],
              fill=GOLD_D)
ellipse(cx, 600, 66, 48, fill=CREAM)                     # muzzle
ellipse(cx, 578, 20, 14, fill=INK)                       # nose
line([(cx, 592), (cx, 608)], INK, 5)
d.arc(box(cx - 42, 592, cx + 2, 632), 15, 95, fill=INK, width=5 * S)
d.arc(box(cx - 2, 592, cx + 42, 632), 85, 165, fill=INK, width=5 * S)
for sx in (-1, 1):                                       # eyes looking away
    ellipse(cx + sx * 52, 528, 17, 20, fill=(255, 255, 255))
    ellipse(cx + sx * 52 + 8, 524, 8, 10, fill=INK)
    ellipse(cx + sx * 52 + 11, 520, 3, 3, fill=(255, 255, 255))
    d.arc(box(cx + sx * 52 - 26, 486, cx + sx * 52 + 26, 522),
          200 if sx < 0 else 290, 330 if sx < 0 else 40,
          fill=GOLD_D, width=7 * S)                       # raised brows
ellipse(cx - 88, 585, 22, 13, fill=(244, 160, 140, 160))  # blush
ellipse(cx + 88, 585, 22, 13, fill=(244, 160, 140, 160))
fluff_cloud(cx - 30, 438, 40)                             # fluff hat
fluff_cloud(cx + 55, 452, 26)
ellipse(cx, 700, 60, 16, fill=(178, 52, 52))              # collar
ellipse(cx, 716, 13, 13, fill=(240, 196, 80), outline=(180, 140, 40), width=3 * S)

# caption
try:
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36 * S)
except OSError:
    font = ImageFont.load_default()
text = '"I have never seen this sofa before."'
tw = d.textlength(text, font=font) / S
rrect(512 - tw / 2 - 26, 28, 512 + tw / 2 + 26, 96, 30,
      fill=(255, 252, 244), outline=(210, 190, 160), width=3 * S)
d.text(((512 - tw / 2) * S, 40 * S), text, font=font, fill=INK)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written")
