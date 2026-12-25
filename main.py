#!/usr/bin/env python3
"""Flour on Her Whiskers - a cat secretly running a Christmas bakery.

Draws a single 1024x1024 illustration with Pillow and writes entry.png
next to this script (and into $MAKEFUN_OUTPUT_DIR when that is set).
No text is drawn in the image.
"""
import math
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw

W = H = 1024
rng = random.Random(91)

# palette
CREAM = (252, 238, 205)
WALL_TOP = (255, 243, 214)
WALL_BOT = (246, 205, 150)
WOOD = (146, 90, 48)
WOOD_DARK = (110, 64, 32)
WOOD_LIGHT = (196, 138, 82)
NIGHT = (24, 42, 92)
NIGHT_LIGHT = (58, 92, 158)
ORANGE = (243, 146, 45)
ORANGE_DARK = (205, 102, 24)
ORANGE_LIGHT = (255, 190, 110)
RED = (196, 42, 48)
GREEN = (38, 122, 66)
GREEN_DARK = (24, 92, 50)
WHITE = (255, 252, 246)
PINK = (244, 150, 160)
BROWN = (92, 52, 30)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rr(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.38
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def bulb(d, cx, cy, color, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.ellipse([cx - r * 0.45, cy - r * 0.55, cx - r * 0.05, cy - r * 0.1],
              fill=(255, 255, 255))


def cookie(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 154, 84),
              outline=(168, 108, 50), width=3)
    for _ in range(7):
        a = rng.uniform(0, math.tau)
        dist = rng.uniform(0, r * 0.68)
        x, y = cx + dist * math.cos(a), cy + dist * math.sin(a)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(84, 44, 24))


def cupcake(d, cx, cy, frosting):
    d.polygon([(cx - 42, cy), (cx + 42, cy), (cx + 30, cy + 62),
               (cx - 30, cy + 62)], fill=(214, 84, 92))
    for i in range(-2, 3):
        d.line([cx + i * 15, cy + 4, cx + i * 11, cy + 58],
               fill=(170, 52, 66), width=4)
    d.ellipse([cx - 48, cy - 34, cx + 48, cy + 12], fill=frosting)
    d.ellipse([cx - 34, cy - 58, cx + 34, cy - 16], fill=frosting)
    d.ellipse([cx - 10, cy - 78, cx + 12, cy - 56], fill=RED)
    d.ellipse([cx - 6, cy - 74, cx + 1, cy - 66], fill=(255, 190, 190))
    for _ in range(10):
        x = cx + rng.uniform(-36, 36)
        y = cy + rng.uniform(-48, -6)
        d.line([x, y, x + 8, y + 3],
               fill=rng.choice([RED, GREEN, (70, 130, 220), (250, 190, 40)]),
               width=4)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- warm bakery wall ----
    for y in range(780):
        d.line([0, y, W, y], fill=lerp(WALL_TOP, WALL_BOT, y / 780))
    # subtle wallpaper dots
    for x in range(36, W, 72):
        for y in range(30, 740, 72):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(238, 205, 160, 90))

    # ---- window: blue Christmas night with snow (left) ----
    rr(d, [52, 92, 376, 462], 26, WOOD_DARK)
    for y in range(112, 442):
        t = (y - 112) / 330
        d.line([72, y, 356, y], fill=lerp(NIGHT_LIGHT, NIGHT, t))
    d.ellipse([268, 132, 332, 196], fill=(252, 240, 190))          # moon
    d.ellipse([252, 124, 308, 188], fill=lerp(NIGHT_LIGHT, NIGHT, 0.12))
    for _ in range(46):                                              # stars
        star(d, rng.uniform(86, 344), rng.uniform(124, 300),
             rng.uniform(4, 8), (255, 246, 200))
    for tx in (96, 150, 300):                                        # pines
        for i, tw in enumerate((58, 44, 30)):
            ty = 442 - i * 44
            d.polygon([(tx - tw, ty), (tx + tw, ty), (tx, ty - 66)],
                      fill=(18, 64, 62))
    d.rectangle([72, 414, 356, 442], fill=(240, 246, 255))           # snowfield
    for _ in range(240):                                             # snowfall
        x, y = rng.uniform(76, 352), rng.uniform(116, 438)
        r = rng.uniform(2, 5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 235))
    d.rectangle([206, 112, 222, 442], fill=WOOD_DARK)                # mullions
    d.rectangle([72, 266, 356, 282], fill=WOOD_DARK)
    rr(d, [40, 448, 388, 480], 12, WOOD)                             # sill
    for x in range(66, 380, 44):                                     # snow on sill
        d.ellipse([x - 30, 436, x + 30, 464], fill=WHITE)
    cupcake(d, 128, 404, (255, 214, 224))                            # treat on sill

    # ---- wreath (right) ----
    d.ellipse([742, 128, 962, 348], outline=GREEN_DARK, width=44)
    d.ellipse([742, 128, 962, 348], outline=GREEN, width=26)
    for i in range(26):
        a = math.tau * i / 26
        x, y = 852 + 99 * math.cos(a), 238 + 99 * math.sin(a)
        d.ellipse([x - 10, y - 10, x + 10, y + 10],
                  fill=RED if i % 2 else (250, 196, 60))
    d.polygon([(852, 352), (806, 322), (812, 382)], fill=RED)        # bow
    d.polygon([(852, 352), (898, 322), (892, 382)], fill=RED)
    d.ellipse([838, 338, 866, 366], fill=(160, 28, 36))

    # ---- shelf with jars (right) ----
    rr(d, [712, 486, 986, 512], 8, WOOD)
    for jx, fill in ((748, (250, 220, 150)), (824, (244, 170, 170)),
                     (900, (196, 226, 190))):
        rr(d, [jx, 404, jx + 58, 488], 12, (238, 248, 250, 190),
           outline=(170, 190, 196), width=3)
        d.ellipse([jx + 8, 436, jx + 50, 482], fill=fill)
        rr(d, [jx + 4, 390, jx + 54, 408], 6, RED)

    # ---- garland with lights across the top ----
    for x in range(0, W + 1, 16):
        y = 34 + 34 * abs(math.sin(x / W * math.pi * 2.5))
        d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=GREEN_DARK)
        d.ellipse([x - 12, y - 14, x + 12, y + 10], fill=GREEN)
    bulb_colors = [RED, (250, 196, 60), (80, 160, 240), (250, 130, 180)]
    for i, x in enumerate(range(40, W, 64)):
        y = 52 + 34 * abs(math.sin(x / W * math.pi * 2.5))
        d.line([x, y, x, y + 22], fill=GREEN_DARK, width=4)
        bulb(d, x, y + 34, bulb_colors[i % 4])

    # ---- hanging lamps with warm glow ----
    for lx in (428, 648):
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for r, alpha in ((190, 26), (140, 34), (92, 46)):
            gd.ellipse([lx - r, 210 - r, lx + r, 210 + r],
                       fill=(255, 196, 90, alpha))
        img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"),
                  (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.line([lx, 0, lx, 150], fill=BROWN, width=6)
        d.polygon([(lx - 62, 208), (lx + 62, 208), (lx + 30, 148),
                   (lx - 30, 148)], fill=(178, 52, 52))
        d.ellipse([lx - 62, 196, lx + 62, 220], fill=(250, 214, 130))
        bulb(d, lx, 216, (255, 226, 150), r=17)

    # ---- the cat: tail, body, head ----
    # tail curling up on her left (viewer right)
    d.arc([612, 470, 872, 820], start=300, end=95, fill=ORANGE, width=58)
    d.arc([612, 470, 872, 820], start=300, end=95, fill=ORANGE_LIGHT, width=20)
    for a_deg in (330, 0, 32, 64):
        a = math.radians(a_deg)
        x, y = 742 + 130 * math.cos(a), 645 + 175 * math.sin(a)
        d.line([x - 16, y - 22, x + 16, y + 22], fill=ORANGE_DARK, width=13)
    d.ellipse([700, 452, 776, 528], fill=ORANGE)                     # tail tip
    d.ellipse([716, 468, 760, 512], fill=WHITE)

    d.ellipse([330, 528, 694, 916], fill=ORANGE)                     # body
    d.ellipse([330, 528, 694, 916], outline=ORANGE_DARK, width=5)

    # ears (slightly back, caught!)
    d.polygon([(378, 330), (352, 196), (470, 268)], fill=ORANGE)
    d.polygon([(646, 330), (672, 196), (554, 268)], fill=ORANGE)
    d.polygon([(392, 306), (378, 232), (442, 272)], fill=PINK)
    d.polygon([(632, 306), (646, 232), (582, 272)], fill=PINK)

    d.ellipse([334, 252, 690, 592], fill=ORANGE)                     # head
    d.ellipse([334, 252, 690, 592], outline=ORANGE_DARK, width=5)
    for sx in (452, 512, 572):                                       # forehead stripes
        d.line([sx, 268, sx + (sx - 512) // 6, 322], fill=ORANGE_DARK, width=15)
    for sy in (408, 452):                                            # cheek stripes
        d.line([344, sy, 398, sy + 8], fill=ORANGE_DARK, width=12)
        d.line([680, sy, 626, sy + 8], fill=ORANGE_DARK, width=12)
    d.ellipse([404, 440, 620, 580], fill=(255, 226, 188))            # muzzle

    # flour dusted over forehead and cheeks
    for (fx, fy, fr) in ((452, 300, 40), (566, 292, 30), (392, 470, 34),
                         (634, 462, 38), (512, 540, 30)):
        d.ellipse([fx - fr, fy - fr * 0.62, fx + fr, fy + fr * 0.62],
                   fill=(255, 255, 255, 205))

    # wide caught-in-the-act eyes, glancing sideways
    for ex in (452, 572):
        d.ellipse([ex - 42, 366, ex + 42, 458], fill=WHITE,
                  outline=BROWN, width=5)
        d.ellipse([ex + 2, 386, ex + 38, 442], fill=(40, 28, 20))
        d.ellipse([ex + 12, 392, ex + 26, 408], fill=WHITE)
    d.arc([402, 322, 502, 382], start=195, end=335, fill=BROWN, width=10)
    d.arc([522, 322, 622, 382], start=205, end=345, fill=BROWN, width=10)

    # nose and small "o" mouth
    d.polygon([(490, 478), (534, 478), (512, 504)], fill=(226, 96, 116))
    d.ellipse([496, 514, 528, 550], fill=(120, 44, 44), outline=BROWN, width=4)
    d.ellipse([504, 534, 520, 546], fill=PINK)

    # whiskers, white with flour clumps stuck to them
    for side in (-1, 1):
        for i, dy in enumerate((-26, 0, 26)):
            x0 = 512 + side * 62
            x1 = 512 + side * 238
            y0, y1 = 492 + dy // 2, 486 + dy
            d.line([x0, y0 + 3, x1, y1 + 3], fill=(120, 84, 54), width=7)
            d.line([x0, y0, x1, y1], fill=WHITE, width=6)
            for t in (0.42, 0.68, 0.92):
                fx = x0 + (x1 - x0) * t
                fy = y0 + (y1 - y0) * t
                r = 13 - i * 2
                d.ellipse([fx - r, fy - r * 0.75, fx + r, fy + r * 0.75],
                          fill=WHITE)

    # extra flour puffs drifting off her whiskers, plus gold sparkles
    for (fx, fy, fr) in ((252, 452, 22), (292, 528, 17), (238, 500, 14),
                         (772, 452, 22), (732, 528, 17), (786, 500, 14),
                         (512, 606, 19)):
        d.ellipse([fx - fr, fy - fr * 0.7, fx + fr, fy + fr * 0.7],
                  fill=(255, 255, 255, 225))
        d.ellipse([fx - fr * 0.55, fy - fr * 0.95, fx + fr * 0.55,
                   fy - fr * 0.1], fill=(255, 255, 255, 200))
    for (sx, sy, sr) in ((330, 392, 15), (694, 392, 15), (382, 196, 12),
                         (642, 196, 12), (512, 96, 14)):
        star(d, sx, sy, sr, (255, 214, 90))

    # ---- chef hat ----
    for (hx, hy, hr) in ((428, 196, 74), (512, 158, 88), (596, 196, 74),
                         (470, 222, 66), (554, 222, 66)):
        d.ellipse([hx - hr, hy - hr * 0.82, hx + hr, hy + hr * 0.82],
                  fill=WHITE, outline=(206, 216, 228), width=4)
    rr(d, [402, 228, 622, 302], 20, WHITE, outline=(206, 216, 228), width=4)
    d.line([402, 284, 622, 284], fill=(206, 216, 228), width=6)
    for hx in (452, 512, 572):
        d.arc([hx - 26, 118, hx + 26, 196], start=300, end=120,
              fill=(216, 226, 238), width=6)
    star(d, 512, 262, 17, (250, 196, 60))                            # hat pin

    # ---- apron ----
    d.line([452, 576, 420, 646], fill=RED, width=13)                 # neck straps
    d.line([572, 576, 604, 646], fill=RED, width=13)
    d.polygon([(414, 636), (610, 636), (656, 884), (368, 884)],
               fill=(255, 248, 232), outline=(214, 196, 168))
    d.line([414, 636, 610, 636], fill=RED, width=10)
    d.line([386, 724, 638, 724], fill=RED, width=9)                  # waist tie
    d.polygon([(640, 724), (700, 692), (704, 752)], fill=RED)        # bow
    d.polygon([(640, 724), (692, 762), (646, 786)], fill=(170, 32, 40))
    rr(d, [462, 742, 562, 828], 14, (252, 240, 214),
       outline=(214, 196, 168), width=4)                            # pocket
    cookie(d, 512, 748, 30)                                          # cookie peeking out
    for (fx, fy) in ((448, 690), (584, 676), (512, 700)):            # flour on apron
        d.ellipse([fx - 26, fy - 15, fx + 26, fy + 15],
                   fill=(255, 255, 255, 190))

    # raised paw: "it wasn't me!"
    d.line([636, 656, 748, 552], fill=ORANGE, width=64)
    d.line([636, 656, 748, 552], fill=ORANGE_LIGHT, width=24)
    d.ellipse([706, 492, 800, 586], fill=ORANGE, outline=ORANGE_DARK, width=5)
    for tx in (728, 754, 780):
        d.line([tx, 500, tx, 534], fill=ORANGE_DARK, width=7)
    d.ellipse([730, 528, 776, 572], fill=PINK)
    d.ellipse([714, 500, 748, 532], fill=(255, 255, 255, 210))       # floury paw

    # ---- wooden table ----
    d.polygon([(0, 796), (96, 734), (928, 734), (1024, 796)], fill=WOOD_LIGHT)
    d.rectangle([0, 796, W, H], fill=WOOD)
    for y in range(832, H, 48):
        d.line([0, y, W, y], fill=WOOD_DARK, width=5)
    for x in range(70, W, 150):
        d.line([x, 796, x - 26, H], fill=(128, 76, 40), width=4)
    for _ in range(90):                                              # wood grain
        x, y = rng.uniform(0, W), rng.uniform(748, 1010)
        d.arc([x, y, x + rng.uniform(40, 130), y + 16], start=180, end=360,
              fill=(120, 70, 36, 120), width=3)
    d.line([0, 796, W, 796], fill=WOOD_DARK, width=7)

    # scattered flour and paw prints on the table
    for _ in range(26):
        x, y = rng.uniform(30, 994), rng.uniform(752, 986)
        r = rng.uniform(14, 46)
        d.ellipse([x - r, y - r * 0.32, x + r, y + r * 0.32],
                   fill=(255, 255, 255, 120))
    for (px, py) in ((206, 916), (262, 956), (700, 930)):
        d.ellipse([px - 17, py - 13, px + 17, py + 13],
                   fill=(255, 255, 255, 200))
        for dx in (-20, -7, 7, 20):
            d.ellipse([px + dx - 6, py - 30, px + dx + 6, py - 16],
                      fill=(255, 255, 255, 200))

    # ---- gingerbread house (left) ----
    d.rectangle([96, 640, 282, 800], fill=(166, 102, 54),
                outline=(122, 70, 34), width=5)
    d.polygon([(74, 648), (304, 648), (189, 540)], fill=(140, 82, 42),
              outline=(122, 70, 34))
    for i in range(9):                                               # roof icing
        x = 84 + i * 26
        y = 640 - abs(i - 4) * -2
        d.ellipse([x - 17, 626, x + 17, 656], fill=WHITE)
    d.polygon([(96, 648), (189, 556), (282, 648)], outline=WHITE, width=9)
    rr(d, [160, 706, 218, 800], 26, (104, 58, 30))                   # door
    d.ellipse([198, 748, 210, 760], fill=(250, 196, 60))
    for wx in (116, 232):                                            # lit windows
        rr(d, [wx, 676, wx + 34, 716], 8, (255, 214, 110),
           outline=WHITE, width=5)
        d.line([wx + 17, 676, wx + 17, 716], fill=WHITE, width=4)
    for i, cx in enumerate(range(104, 282, 30)):                     # candy row
        bulb(d, cx, 792, bulb_colors[i % 4], r=10)
    rr(d, [238, 566, 270, 624], 6, (140, 82, 42))                    # chimney
    d.ellipse([232, 548, 276, 574], fill=WHITE)

    # ---- Christmas cake on a stand (right) ----
    d.ellipse([726, 796, 962, 838], fill=(226, 234, 240),
              outline=(170, 186, 198), width=4)
    d.polygon([(826, 824), (862, 824), (876, 884), (812, 884)],
              fill=(200, 214, 224))
    d.ellipse([786, 876, 902, 902], fill=(226, 234, 240))
    rr(d, [748, 712, 940, 806], 18, (250, 236, 210),
       outline=(214, 190, 150), width=4)
    rr(d, [748, 756, 940, 786], 12, (244, 150, 170))                 # jam layer
    for i in range(7):                                               # icing drips
        x = 766 + i * 27
        d.ellipse([x - 15, 700, x + 15, 742], fill=WHITE)
    d.ellipse([748, 688, 940, 730], fill=WHITE)
    for i in range(6):                                               # cherries
        x = 782 + i * 26
        d.ellipse([x - 12, 682, x + 12, 706], fill=RED)
        d.ellipse([x - 6, 686, x + 1, 694], fill=(255, 190, 190))
    d.polygon([(844, 690), (818, 640), (870, 640)], fill=GREEN)      # mini tree
    d.polygon([(844, 656), (826, 618), (862, 618)], fill=GREEN_DARK)
    star(d, 844, 606, 14, (250, 196, 60))

    # ---- bowl of dough (centre, in front of the cat) ----
    d.ellipse([428, 722, 612, 786], fill=(252, 244, 224))            # dough
    for (dx, dy) in ((478, 740), (530, 730), (566, 750)):
        d.ellipse([dx - 30, dy - 18, dx + 30, dy + 18], fill=(255, 250, 236))
    d.pieslice([414, 716, 626, 852], start=0, end=180, fill=(84, 140, 190))
    d.ellipse([414, 716, 626, 772], outline=(58, 104, 148), width=6)
    d.arc([414, 716, 626, 852], start=0, end=180, fill=(58, 104, 148), width=6)
    for i in range(5):
        star(d, 462 + i * 30, 800, 9, (255, 246, 200))

    # ---- plate of cookies (front centre) ----
    d.ellipse([352, 884, 668, 986], fill=(238, 244, 248),
              outline=(180, 196, 206), width=5)
    d.ellipse([386, 898, 634, 970], outline=(200, 214, 224), width=4)
    for (cx, cy) in ((448, 924), (528, 910), (596, 930), (492, 950),
                     (566, 956)):
        cookie(d, cx, cy, 34)

    cupcake(d, 150, 884, (196, 226, 255))
    cupcake(d, 884, 916, (255, 214, 224))

    # ---- flour sack (front right) ----
    d.polygon([(790, 1002), (806, 892), (930, 892), (952, 1002)],
              fill=(232, 214, 182), outline=(196, 172, 134))
    d.ellipse([806, 866, 930, 912], fill=WHITE)                      # heaped flour
    d.line([868, 916, 868, 982], fill=(196, 150, 70), width=6)       # wheat stalk
    for i in range(4):
        wy = 930 + i * 14
        d.line([868, wy, 846, wy - 14], fill=(214, 168, 84), width=6)
        d.line([868, wy, 890, wy - 14], fill=(214, 168, 84), width=6)

    # ---- candy-cane jar (front left) ----
    rr(d, [238, 884, 326, 1004], 16, (238, 248, 250, 170),
       outline=(170, 190, 196), width=4)
    for i, cx in enumerate((262, 288, 310)):
        d.line([cx, 990, cx + 6, 902], fill=WHITE, width=15)
        for t in range(5):
            y = 972 - t * 17
            d.line([cx - 7 + t, y, cx + 8 + t, y - 8], fill=RED, width=7)
        d.arc([cx - 4, 872, cx + 34, 916], start=270, end=90,
              fill=WHITE, width=13)

    # ---- rolling pin, gripped by her other paw ----
    pin = Image.new("RGBA", (560, 150), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pin)
    rr(pd, [96, 42, 464, 108], 32, (222, 176, 116),
       outline=(178, 128, 72), width=5)
    rr(pd, [18, 60, 104, 90], 15, (150, 96, 52))
    rr(pd, [456, 60, 542, 90], 15, (150, 96, 52))
    for _ in range(14):                                              # flour streaks
        x = rng.uniform(120, 430)
        pd.ellipse([x - 26, rng.uniform(50, 84), x + 26, rng.uniform(76, 102)],
                   fill=(255, 255, 255, 170))
    pin = pin.rotate(16, expand=True, resample=Image.BICUBIC)
    img.paste(pin, (238, 756), pin)
    d = ImageDraw.Draw(img, "RGBA")
    # arm coming down to the pin handle
    d.line([392, 700, 330, 824], fill=ORANGE, width=62)
    d.line([392, 700, 330, 824], fill=ORANGE_LIGHT, width=22)
    d.ellipse([284, 792, 376, 878], fill=ORANGE, outline=ORANGE_DARK, width=5)
    for tx in (306, 330, 354):
        d.line([tx, 872, tx, 842], fill=ORANGE_DARK, width=7)
    d.ellipse([292, 798, 340, 836], fill=(255, 255, 255, 215))       # floury paw

    # ---- sparkles and gentle grain ----
    for _ in range(36):
        star(d, rng.uniform(30, 994), rng.uniform(90, 700),
             rng.uniform(5, 11), (255, 230, 150, 200))
    grain = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grain)
    for _ in range(14000):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        tone = rng.choice([(255, 255, 255, 16), (90, 50, 20, 14),
                           (255, 210, 140, 16)])
        gd.point((x, y), fill=tone)
        gd.point((x + 1, y), fill=tone)
    img = Image.alpha_composite(img.convert("RGBA"), grain).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    rr(d, [6, 6, W - 6, H - 6], 28, None, outline=(120, 70, 36), width=10)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG")
    cwd_out = Path.cwd() / "entry.png"
    if cwd_out.resolve() != out.resolve():
        img.save(cwd_out, "PNG")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        target = Path(env_dir) / "entry.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        img.save(target, "PNG")
        print(f"also wrote {target} ({target.stat().st_size} bytes)")
    print(f"wrote {out} ({out.stat().st_size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
