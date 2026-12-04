#!/usr/bin/env python3
"""Draw the Friday 4 December 2026 world front page (1024x1024 PNG).

Dense edition: 32 sourced stories, 7 continents, every story dated Friday
4 December 2026. Deterministic: fixed layout, no randomness, no clock.
Run: python3 draw.py  -> writes entry.png beside this file.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (20, 24, 31)
MUTED = (92, 98, 108)
RULE = (20, 24, 31)
RED = (185, 28, 28)
NAVY = (29, 53, 87)
CARD_BG = (255, 253, 247)
CARD_LINE = (205, 198, 180)

REGION = {
    "EUROPE": (37, 99, 235),
    "ASIA": (217, 119, 6),
    "AFRICA": (21, 128, 61),
    "N. AMERICA": (124, 58, 237),
    "S. AMERICA": (219, 39, 119),
    "OCEANIA": (8, 145, 178),
    "ANTARCTICA": (100, 116, 139),
    "GLOBAL": (185, 28, 28),
    "SPORT": (234, 88, 12),
}

FD = "/usr/share/fonts/truetype/dejavu/"
FN = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    paths = {
        "serif_b": FD + "DejaVuSerif-Bold.ttf",
        "serif": FD + "DejaVuSerif.ttf",
        "sans": FD + "DejaVuSans.ttf",
        "sans_b": FD + "DejaVuSans-Bold.ttf",
        "black": FN + "NotoSans-Black.ttf",
        "sans_n": FN + "NotoSans-Bold.ttf",
    }
    return ImageFont.truetype(paths[name], size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put(draw, xy, text, fnt, fill=INK, anchor="la"):
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)


def block(draw, x, y, text, fnt, max_w, leading, fill=INK, max_lines=3):
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for i, line in enumerate(lines):
        put(draw, (x, y + i * leading), line, fnt, fill)
    return y + len(lines) * leading


def panel(draw, box, fill=CARD_BG, outline=CARD_LINE, width=1, radius=6):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def num_disc(draw, cx, cy, n, color, r=11):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    put(draw, (cx, cy), str(n), font("sans_b", 12 if n < 10 else 10), (255, 255, 255), "mm")


def tag(draw, x, y, region):
    f = font("sans_b", 9)
    w = draw.textlength(region, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=REGION[region])
    put(draw, (x + 5, y + 2), region, f, (255, 255, 255))
    return x + w


def icon(draw, kind, cx, cy, color, s=10):
    """Tiny geometric pictogram centred at (cx, cy); s is half-size."""
    if kind == "shield":
        draw.polygon([(cx, cy - s), (cx + s, cy - s + 3), (cx + s, cy + 2),
                      (cx, cy + s), (cx - s, cy + 2), (cx - s, cy - s + 3)],
                     outline=color, width=2)
    elif kind == "phone":
        draw.rounded_rectangle([cx - 5, cy - s, cx + 5, cy + s], radius=2, outline=color, width=2)
        draw.line([cx - 2, cy + s - 3, cx + 2, cy + s - 3], fill=color, width=2)
    elif kind == "ship":
        draw.polygon([(cx - s, cy + 3), (cx + s, cy + 3), (cx + s - 3, cy + s), (cx - s + 3, cy + s)], fill=color)
        draw.line([cx, cy + 3, cx, cy - s], fill=color, width=2)
        draw.polygon([(cx, cy - s), (cx + 7, cy), (cx, cy)], fill=color)
    elif kind == "alert":
        draw.polygon([(cx, cy - s), (cx + s, cy + s), (cx - s, cy + s)], outline=color, width=2)
        put(draw, (cx, cy + 2), "!", font("sans_b", 12), color, "mm")
    elif kind == "tyre":
        draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=3)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
    elif kind == "crash":
        draw.line([cx - s, cy - s, cx + s, cy + s], fill=color, width=2)
        draw.line([cx + s, cy - s, cx - s, cy + s], fill=color, width=2)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
    elif kind == "mall":
        draw.rectangle([cx - s, cy - 2, cx + s, cy + s], outline=color, width=2)
        draw.polygon([(cx - s - 1, cy - 2), (cx, cy - s), (cx + s + 1, cy - 2)], fill=color)
        draw.rectangle([cx - 3, cy + 3, cx + 3, cy + s], fill=color)
    elif kind == "ribbon":
        draw.polygon([(cx - 4, cy - s), (cx + 4, cy - s), (cx + 4, cy + s), (cx, cy + 4), (cx - 4, cy + s)], fill=color)
    elif kind == "lock":
        draw.rounded_rectangle([cx - 7, cy - 1, cx + 7, cy + s], radius=2, fill=color)
        draw.arc([cx - 5, cy - s, cx + 5, cy + 2], 180, 360, fill=color, width=2)
    elif kind == "church":
        draw.line([cx, cy - s, cx, cy + s], fill=color, width=2)
        draw.line([cx - 6, cy - 3, cx + 6, cy - 3], fill=color, width=2)
        draw.rectangle([cx - 7, cy + 2, cx + 7, cy + s], outline=color, width=2)
    elif kind == "scale":
        draw.line([cx, cy - s, cx, cy + s - 3], fill=color, width=2)
        draw.line([cx - s, cy - 6, cx + s, cy - 6], fill=color, width=2)
        for dx in (-s + 2, s - 2):
            draw.line([cx + dx, cy - 6, cx + dx - 3, cy + 1], fill=color, width=1)
            draw.line([cx + dx, cy - 6, cx + dx + 3, cy + 1], fill=color, width=1)
            draw.arc([cx + dx - 4, cy - 1, cx + dx + 4, cy + 5], 0, 180, fill=color, width=2)
        draw.line([cx - 5, cy + s, cx + 5, cy + s], fill=color, width=2)
    elif kind == "flame":
        draw.polygon([(cx, cy - s), (cx + 6, cy + 2), (cx + 3, cy + s), (cx - 3, cy + s), (cx - 6, cy + 2)], fill=color)
    elif kind == "ballot":
        draw.rectangle([cx - 8, cy, cx + 8, cy + s], outline=color, width=2)
        draw.rectangle([cx - 4, cy - s, cx + 4, cy], outline=color, width=2)
        draw.line([cx - 3, cy - 4, cx + 3, cy - 4], fill=color, width=2)
    elif kind == "bottle":
        draw.rectangle([cx - 3, cy - s, cx + 3, cy - 4], fill=color)
        draw.rounded_rectangle([cx - 6, cy - 4, cx + 6, cy + s], radius=3, outline=color, width=2)
        draw.line([cx - 6, cy + 3, cx + 6, cy + 3], fill=color, width=1)
    elif kind == "building":
        draw.rectangle([cx - 7, cy - s, cx + 7, cy + s], outline=color, width=2)
        for yy in (-5, 0, 5):
            for xx in (-4, 1):
                draw.rectangle([cx + xx, cy + yy, cx + xx + 3, cy + yy + 3], fill=color)
    elif kind == "tree":
        draw.polygon([(cx, cy - s), (cx + 7, cy + 2), (cx - 7, cy + 2)], fill=color)
        draw.rectangle([cx - 2, cy + 2, cx + 2, cy + s], fill=color)
    elif kind == "wave":
        for k in range(3):
            yy = cy - 5 + k * 5
            pts = [(cx - s + i * 4, yy + (2 if i % 2 else -2)) for i in range(6)]
            draw.line(pts, fill=color, width=2)
    elif kind == "tent":
        draw.polygon([(cx, cy - s), (cx + s, cy + s), (cx - s, cy + s)], outline=color, width=2)
        draw.polygon([(cx, cy + 1), (cx + 4, cy + s), (cx - 4, cy + s)], fill=color)
    elif kind == "wheat":
        draw.line([cx, cy + s, cx, cy - s], fill=color, width=2)
        for k in range(3):
            yy = cy - s + 3 + k * 5
            draw.line([cx, yy + 4, cx - 6, yy], fill=color, width=2)
            draw.line([cx, yy + 4, cx + 6, yy], fill=color, width=2)
    elif kind == "pick":
        draw.arc([cx - s, cy - s, cx + s, cy + s], 200, 340, fill=color, width=3)
        draw.line([cx, cy - 2, cx, cy + s], fill=color, width=2)
    elif kind == "chip":
        draw.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], outline=color, width=2)
        draw.rectangle([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)
        for d in (-6, 0, 6):
            draw.line([cx + d, cy - 6, cx + d, cy - s], fill=color, width=1)
            draw.line([cx + d, cy + 6, cx + d, cy + s], fill=color, width=1)
            draw.line([cx - 6, cy + d, cx - s, cy + d], fill=color, width=1)
            draw.line([cx + 6, cy + d, cx + s, cy + d], fill=color, width=1)
    elif kind == "robot":
        draw.rounded_rectangle([cx - 8, cy - 6, cx + 8, cy + 7], radius=3, outline=color, width=2)
        draw.line([cx, cy - 6, cx, cy - s], fill=color, width=2)
        draw.ellipse([cx - 2, cy - s - 2, cx + 2, cy - s + 2], fill=color)
        draw.ellipse([cx - 5, cy - 2, cx - 2, cy + 1], fill=color)
        draw.ellipse([cx + 2, cy - 2, cx + 5, cy + 1], fill=color)
        draw.line([cx - 4, cy + 4, cx + 4, cy + 4], fill=color, width=2)
    elif kind == "hands":
        draw.ellipse([cx - s, cy - 4, cx - 1, cy + 5], outline=color, width=2)
        draw.ellipse([cx + 1, cy - 4, cx + s, cy + 5], outline=color, width=2)
        draw.line([cx - 6, cy + 5, cx - 4, cy + s], fill=color, width=2)
        draw.line([cx + 6, cy + 5, cx + 4, cy + s], fill=color, width=2)
    elif kind == "plane":
        draw.polygon([(cx - s, cy + 4), (cx + s, cy - 4), (cx + 3, cy + 3), (cx - 2, cy + 3), (cx - 4, cy + s)], fill=color)
    elif kind == "sun":
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=color)
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
            draw.line([cx + dx * 7, cy + dy * 7, cx + dx * s, cy + dy * s], fill=color, width=2)
    elif kind == "drop":
        draw.polygon([(cx, cy - s), (cx + 6, cy + 3), (cx - 6, cy + 3)], fill=color)
        draw.ellipse([cx - 6, cy - 1, cx + 6, cy + s], fill=color)
    elif kind == "flag":
        draw.line([cx - 6, cy - s, cx - 6, cy + s], fill=color, width=2)
        draw.polygon([(cx - 6, cy - s), (cx + s, cy - s + 4), (cx - 6, cy - s + 8)], fill=color)
    elif kind == "snow":
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)]:
            draw.line([cx, cy, cx + dx * s, cy + dy * s], fill=color, width=2)
    elif kind == "ball":
        draw.ellipse([cx - s + 2, cy - s + 2, cx + s - 2, cy + s - 2], outline=color, width=2)
        draw.arc([cx - s, cy - 6, cx + s, cy + 6], 90, 270, fill=color, width=1)
        draw.arc([cx - s, cy - 6, cx + s, cy + 6], 270, 90, fill=color, width=1)
    else:
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)


def masthead(draw):
    put(draw, (W // 2, 8), "THE WORLD IN ONE PAGE  ·  ILLUSTRATED FRONT PAGE", font("sans_b", 13), MUTED, "ma")
    put(draw, (W // 2, 26), "FRIDAY 4 DECEMBER 2026", font("serif_b", 52), INK, "ma")
    sub = "32 SOURCED STORIES  ·  7 CONTINENTS  ·  EVERY STORY DATED FRIDAY 4 DEC"
    put(draw, (W // 2, 84), sub, font("sans_b", 15), RED, "ma")
    draw.line([16, 106, W - 16, 106], fill=RULE, width=3)
    draw.line([16, 111, W - 16, 111], fill=RULE, width=1)


def hero_kyiv(draw, x, y, w, h):
    """Story 1: Kyiv mourns after the Oasis mall strike."""
    panel(draw, [x, y, x + w, y + h], fill=(24, 28, 38), outline=INK, width=2)
    sx, sy, sw, sh = x + 8, y + 8, w - 16, 112
    # dawn sky bands
    for i, c in enumerate([(58, 74, 110), (92, 96, 128), (150, 118, 110), (196, 138, 104)]):
        draw.rectangle([sx, sy + i * 18, sx + sw, sy + 18 + i * 18], fill=c)
    draw.rectangle([sx, sy + 72, sx + sw, sy + sh], fill=(38, 40, 50))
    # distant skyline silhouettes
    base = sy + sh - 26
    blocks = [(0, 40, 28), (32, 54, 24), (60, 36, 30), (94, 60, 22), (452, 50, 28),
              (484, 38, 24), (512, 56, 28), (544, 42, 30), (578, 34, 26)]
    for bx, bh, bw in blocks:
        draw.rectangle([sx + bx, base - bh, sx + bx + bw, base], fill=(30, 33, 44))
    # domed tower (opera-house echo)
    tx = sx + 138
    draw.rectangle([tx, base - 56, tx + 30, base], fill=(30, 33, 44))
    draw.pieslice([tx - 3, base - 74, tx + 33, base - 48], 180, 360, fill=(30, 33, 44))
    draw.line([tx + 15, base - 74, tx + 15, base - 80], fill=(30, 33, 44), width=3)
    # the mall: wide lit block, broken roof, contained smoke
    mx, mw, mh = sx + 200, 220, 50
    draw.rectangle([mx, base - mh, mx + mw, base], fill=(96, 100, 116))
    draw.polygon([(mx, base - mh), (mx + 74, base - mh - 12), (mx + 126, base - mh - 3),
                  (mx + mw, base - mh - 10), (mx + mw, base - mh)], fill=(124, 128, 144))
    draw.polygon([(mx + 88, base - mh - 7), (mx + 134, base - mh - 7), (mx + 111, base - mh + 11)], fill=(16, 16, 20))
    for i in range(7):
        wx = mx + 12 + i * 29
        lit = (232, 196, 116) if i % 3 else (140, 148, 164)
        draw.rectangle([wx, base - 30, wx + 17, base - 12], fill=lit)
    for k, (px, py, pr) in enumerate([(104, -12, 9), (115, -19, 11), (128, -24, 12)]):
        draw.ellipse([mx + px - pr, base - mh + py - pr, mx + px + pr, base - mh + py + pr],
                     fill=(128 - k * 10, 126 - k * 10, 130 - k * 10))
    # searchlight beams
    draw.polygon([(sx + 66, base), (sx + 152, sy + 10), (sx + 163, sy + 10)], fill=(172, 176, 164))
    draw.polygon([(sx + 556, base), (sx + 484, sy + 12), (sx + 495, sy + 12)], fill=(172, 176, 164))
    # incoming drone silhouette
    dx, dy = sx + 468, sy + 22
    draw.polygon([(dx, dy), (dx + 40, dy + 7), (dx + 40, dy + 13), (dx, dy + 10)], fill=(14, 15, 20))
    draw.polygon([(dx + 14, dy), (dx + 23, dy - 9), (dx + 28, dy), (dx + 28, dy + 13), (dx + 14, dy + 13)], fill=(14, 15, 20))
    draw.line([dx - 70, dy + 16, dx, dy + 8], fill=(214, 204, 184), width=1)
    # ground, candles, mourning ribbon
    draw.rectangle([sx, base, sx + sw, sy + sh], fill=(20, 21, 28))
    for i in range(16):
        cx = sx + 24 + i * 36
        draw.rectangle([cx, sy + sh - 15, cx + 5, sy + sh - 6], fill=(232, 226, 208))
        draw.ellipse([cx + 1, sy + sh - 20, cx + 4, sy + sh - 15], fill=(250, 196, 84))
    rx = sx + sw - 50
    draw.polygon([(rx, sy + 5), (rx + 21, sy + 5), (rx + 21, sy + 40), (rx + 10, sy + 31), (rx, sy + 40)], fill=(10, 10, 12))
    # death-toll badge
    bx, by = sx + 10, sy + 8
    draw.rounded_rectangle([bx, by, bx + 116, by + 50], radius=6, fill=RED)
    put(draw, (bx + 58, by + 3), "4 DEAD", font("black", 24), (255, 255, 255), "ma")
    put(draw, (bx + 58, by + 33), "26 HURT AT MALL", font("sans_b", 10), (255, 255, 255), "ma")
    # headline + summary
    ty = y + 126
    num_disc(draw, x + 22, ty + 10, 1, REGION["EUROPE"], 12)
    tag(draw, x + 40, ty + 3, "EUROPE")
    put(draw, (x + w - 10, ty + 2), "KYIV, UKRAINE · AFP · Reuters", font("sans_b", 10.5), (190, 196, 210), "ra")
    put(draw, (x + 12, ty + 20), "KYIV MOURNS AFTER MALL STRIKE", font("serif_b", 25), (247, 243, 233))
    txt = ("Strike hits Oasis mall roof in Obolon before 9am: 4 dead, 26 hurt. Third straight day of "
           "strikes on the capital; Kyiv mourns Friday, 36 wounded.")
    block(draw, x + 12, ty + 50, txt, font("sans", 12.5), w - 24, 16, (220, 224, 234), 2)
    put(draw, (x + 12, y + h - 15), "Reported Friday 4 Dec — no air-raid warning before the strike", font("sans_b", 9.5), (160, 168, 184))


def feature_kim(draw, x, y, w, h):
    """Story 2: Kim Jong Un returns home from China."""
    panel(draw, [x, y, x + w, y + h], fill=(255, 250, 240))
    sx, sy, sw = x + 8, y + 8, w - 16
    draw.rectangle([sx, sy, sx + sw, sy + 46], fill=(214, 226, 240))
    draw.rectangle([sx, sy + 36, sx + sw, sy + 46], fill=(120, 128, 140))
    # armored train
    draw.rounded_rectangle([sx + 18, sy + 16, sx + 150, sy + 37], radius=5, fill=(44, 58, 44))
    draw.polygon([(sx + 150, sy + 20), (sx + 176, sy + 30), (sx + 150, sy + 37)], fill=(44, 58, 44))
    for i in range(5):
        draw.rectangle([sx + 26 + i * 24, sy + 22, sx + 40 + i * 24, sy + 30], fill=(226, 220, 180))
    for i in range(6):
        cx = sx + 30 + i * 26
        draw.ellipse([cx - 5, sy + 37, cx + 5, sy + 45], fill=(24, 24, 28))
    draw.line([sx, sy + 45, sx + sw, sy + 45], fill=(70, 70, 76), width=2)
    # two flags
    for fx, c1 in [(sx + sw - 78, (200, 40, 40)), (sx + sw - 46, (36, 84, 160))]:
        draw.line([fx, sy + 4, fx, sy + 38], fill=(60, 60, 66), width=2)
        draw.rectangle([fx, sy + 4, fx + 26, sy + 18], fill=c1)
    ty = y + 54
    num_disc(draw, x + 20, ty + 9, 2, REGION["ASIA"], 11)
    tag(draw, x + 36, ty + 2, "ASIA")
    put(draw, (x + w - 10, ty + 2), "Reuters · KCNA", font("sans_b", 9.5), MUTED, "ra")
    put(draw, (x + 10, ty + 17), "KIM RETURNS HOME FROM CHINA", font("serif_b", 16), INK)
    txt = "Armored train crosses at dawn; first state visit ends, ties at a “new stage” after tea with Xi."
    block(draw, x + 10, ty + 35, txt, font("sans", 10.5), w - 20, 12.5, INK, 2)


def feature_nino(draw, x, y, w, h):
    """Story 3: record El Nino."""
    panel(draw, [x, y, x + w, y + h], fill=(255, 246, 238))
    sx, sy, sw = x + 8, y + 8, w - 16
    # Pacific heat blob: concentric bands
    cx, cy = sx + 84, sy + 23
    for r, c in [(58, (66, 120, 190)), (46, (110, 170, 210)), (35, (240, 200, 90)),
                 (25, (240, 140, 60)), (15, (214, 60, 40))]:
        draw.ellipse([cx - r, cy - r * 0.42, cx + r, cy + r * 0.42], fill=c)
    draw.arc([cx - 58, cy - 24, cx + 58, cy + 24], 0, 360, fill=(30, 60, 100), width=2)
    put(draw, (cx, cy - 8), "+3.7°C", font("black", 16), (255, 255, 255), "ma")
    put(draw, (cx, cy + 9), "PACIFIC, DEC", font("sans_b", 8), (255, 255, 255), "ma")
    # thermometer
    tx = sx + sw - 34
    draw.rounded_rectangle([tx, sy + 0, tx + 10, sy + 36], radius=5, outline=RED, width=2)
    draw.rectangle([tx + 2, sy + 13, tx + 8, sy + 36], fill=RED)
    draw.ellipse([tx - 3, sy + 32, tx + 13, sy + 46], fill=RED)
    ty = y + 54
    num_disc(draw, x + 20, ty + 9, 3, REGION["GLOBAL"], 11)
    tag(draw, x + 36, ty + 2, "GLOBAL")
    put(draw, (x + w - 10, ty + 2), "WMO", font("sans_b", 9.5), MUTED, "ra")
    put(draw, (x + 10, ty + 17), "RECORD EL NIÑO “OFF THE CHARTS”", font("serif_b", 15), INK)
    txt = "Strongest since 1950; near-100% through March 2027. 2027 may be hotter than 2026."
    block(draw, x + 10, ty + 35, txt, font("sans", 10.5), w - 20, 12.5, INK, 2)


NUMBERS = [
    ("62", "PAPUA RIOT DEATH TOLL", "Reuters", REGION["ASIA"]),
    ("22,500", "GAZA TENTS FLOODED OR HIT", "UN · Al Jazeera", REGION["ASIA"]),
    ("$2.8bn", "HORN OF AFRICA AID SHORTFALL", "UN", REGION["AFRICA"]),
    ("$3,750", "GOLD /OZ · BRENT $93 FRI", "Market reports", REGION["GLOBAL"]),
]


def numbers_strip(draw, x, y, w, h):
    bw = (w - 18) // 4
    for i, (big, label, src, color) in enumerate(NUMBERS):
        bx = x + i * (bw + 6)
        panel(draw, [bx, y, bx + bw, y + h], fill=(255, 253, 247))
        draw.rectangle([bx, y, bx + bw, y + 5], fill=color)
        put(draw, (bx + bw // 2, y + 7), big, font("black", 23), INK, "ma")
        put(draw, (bx + bw // 2, y + 32), label, font("sans_b", 8.5), MUTED, "ma")
        put(draw, (bx + bw // 2, y + 42), src, font("sans", 8), MUTED, "ma")


# (number, region, icon, headline, detail, source)
STORIES = [
    (4, "EUROPE", "shield", "GERMANY SENDS MORE AIR DEFENCE",
     "More IRIS-T missiles; envoy summoned over embassy.", "Reuters"),
    (5, "EUROPE", "phone", "MOSCOW SUMMONS UK, FRENCH ENVOYS",
     "Leaked-call row: London, Paris call transcript “fake”.", "AFP"),
    (6, "EUROPE", "ship", "40 ALLIES TARGET SHADOW FLEET",
     "Paris talks push sanctions on fuel ships sailing into Russia.", "Reuters"),
    (7, "EUROPE", "alert", "EU: META BREACHED SCAM-AD RULES",
     "Millions of scam ads, billions of views; 6% fine risk.", "EU Commission"),
    (8, "EUROPE", "tyre", "EU DUTIES ON CHINA TYRES, PAPER",
     "Anti-subsidy duties of about 24% imposed Friday.", "Reuters"),
    (9, "EUROPE", "crash", "SHIPS COLLIDE OFF ROMANIA",
     "Maize ship Kirilovici breaches hull on tanker Stellar.", "Reuters"),
    (10, "EUROPE", "mall", "NORWAY FUND BUYS UK MALLS",
     "97% of three centres for £0.9bn ($1.2bn).", "Reuters"),
    (11, "EUROPE", "ribbon", "ANDREW LOSES LONDON HONOUR",
     "Freedom of the City removed from Mountbatten-Windsor.", "City of London"),
    (12, "EUROPE", "lock", "UK TO BAN RANSOM PAYMENTS",
     "Public bodies, critical infrastructure barred from paying gangs.", "BBC"),
    (13, "EUROPE", "church", "VATICAN PANEL FAULTS CHURCH",
     "Second report criticises help for abuse survivors.", "Reuters"),
    (14, "ASIA", "scale", "YOON SENTENCE CUT TO 23 YEARS",
     "Appeals court cuts term in N. Korea drone case.", "Reuters · Yonhap"),
    (15, "ASIA", "flame", "PAPUA RIOTS: 62 KILLED",
     "Police give toll for days of unrest in Papua.", "Reuters"),
    (16, "ASIA", "ballot", "INDIA CLEARS 33% WOMEN'S QUOTA",
     "Rajya Sabha 177–65; states, President next. Aim: 2029.", "Hindu BusinessLine"),
    (17, "ASIA", "bottle", "FAKE LIQUOR KILLS 15 IN ODISHA",
     "Officials confirm 15 dead; local media say 24.", "Reuters"),
    (18, "ASIA", "building", "ADANI SLUM PLAN CLEARS COURT",
     "Top court rejects challenge to Mumbai bid.", "Reuters"),
    (19, "ASIA", "tree", "INDONESIA FINES FOREST FIRMS $990M",
     "241 companies pay for forest-use violations.", "Reuters"),
    (20, "ASIA", "wave", "NEPAL RETURNS FLOOD REMAINS",
     "DNA matches to families; 3,915 declared dead, toll 5,366.", "AFP"),
    (21, "ASIA", "tent", "GAZA CAMPS FLOOD IN WINTER RAIN",
     "22,500 tents damaged; boy, 5, drowns. UN urges aid.", "UN · Al Jazeera"),
    (22, "AFRICA", "wheat", "FAMINE SIGNS “FLASHING RED”",
     "Sudan 19m hungry; Somalia 1.5m emergency; $2.8bn gap.", "UN · FAO/WFP"),
    (23, "AFRICA", "pick", "GOLD FIELDS RAISES $25.6BN BID",
     "S. Africa's miner lifts offer for Northern Star.", "BusinessDay briefs"),
    (24, "N. AMERICA", "chip", "TRUMP BREAKS GROUND AT TSMC",
     "Fifth Arizona phase of the $265bn campus.", "Reuters · AP"),
    (25, "N. AMERICA", "robot", "WHITE HOUSE MEETS AI GIANTS",
     "Accord talks with six AI giants incl. OpenAI, Nvidia.", "Reuters"),
    (26, "S. AMERICA", "hands", "MERCOSUR SUMMIT OPENS IN RIFT",
     "Milei–Lula tensions; bloc debates solo trade deals.", "Reuters"),
    (27, "S. AMERICA", "plane", "GONZÁLEZ RETURNS TO VENEZUELA",
     "Exile ends after 27 months; crowds chant “elections now”.", "AP"),
    (28, "OCEANIA", "sun", "SYDNEY SWELTERS AT 39°C",
     "44.9°C at Morawa; fire bans in greater Sydney.", "Reuters · Guardian"),
    (29, "OCEANIA", "drop", "PACIFIC DROUGHT AID FLOWS",
     "NZ sets aside NZ$20m+; 92 Fiji villages dry.", "RNZ Pacific"),
    (30, "OCEANIA", "flag", "BOUGAINVILLE SAYS NO TO OFFER",
     "Rejects Marape's 15-year plan; talks paused.", "PACNEWS"),
    (31, "ANTARCTICA", "snow", "18 NEW SPECIES IN ANTARCTIC SOIL",
     "Radiation-proof Deinococcus; ice loss hits 214 isopods.", "IJSEM · Biol. Letters"),
    (32, "SPORT", "ball", "STOKES: S. AFRICA “BEST IN WORLD”",
     "Ex-captain backs Root's England before 17 Dec opener.", "ESPNcricinfo"),
]


def story_card(draw, x, y, w, h, story):
    n, region, ic, head, detail, src = story
    color = REGION[region]
    panel(draw, [x, y, x + w, y + h])
    draw.rectangle([x, y + 5, x + 5, y + h - 5], fill=color)
    num_disc(draw, x + 17, y + 13, n, color, 10)
    tag(draw, x + 31, y + 6, region)
    icon(draw, ic, x + w - 16, y + 13, color, 9)
    block(draw, x + 10, y + 22, head, font("serif_b", 13), w - 20, 14, INK, 2)
    block(draw, x + 10, y + 51, detail, font("sans", 9.5), w - 20, 10.5, (52, 58, 68), 2)
    put(draw, (x + 10, y + h - 11), src, font("sans_b", 8.5), MUTED)
    put(draw, (x + w - 8, y + h - 11), "FRI 4 DEC", font("sans_b", 8), color, "ra")


def tally_card(draw, x, y, w, h):
    panel(draw, [x, y, x + w, y + h], fill=NAVY, outline=NAVY)
    put(draw, (x + 10, y + 5), "7 CONTINENTS · 32 STORIES", font("serif_b", 10.5), (247, 243, 233))
    put(draw, (x + 10, y + 19), "Sport counted with S. Africa", font("sans", 7.5), (170, 180, 198))
    rows = [("EUROPE", "11"), ("ASIA", "9"), ("OCEANIA", "3"), ("AFRICA", "3"),
            ("N. AMERICA", "2"), ("S. AMERICA", "2"), ("ANTARCTICA", "1"), ("GLOBAL", "1")]
    for i, (name, cnt) in enumerate(rows):
        col, row = i % 2, i // 2
        tx, ty = x + 10 + col * (w // 2), y + 32 + row * 11
        draw.ellipse([tx, ty + 2, tx + 7, ty + 9], fill=REGION[name])
        put(draw, (tx + 11, ty), f"{name} {cnt}", font("sans_b", 9), (230, 234, 242))


def ticker(draw, x, y, w):
    draw.rectangle([x, y, x + w, y + 34], fill=INK)
    put(draw, (x + 8, y + 3), "ALSO FRIDAY", font("sans_b", 10), (250, 196, 84))
    line = ("France drops Villepin Napoleon case (Reuters)  ·  FIBA U15 Oceania: Australia v NZ finals set, "
            "Auckland (FIBA)  ·  Stokes starts Big Bash stint with Adelaide Strikers (cricket.com.au)  ·  "
            "London names 32 groups sharing £30m youth-club pledge (Mayor of London)")
    block(draw, x + 8, y + 16, line, font("sans", 9.5), w - 16, 12, (235, 238, 244), 1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    # top row: hero + two features
    hero_kyiv(d, 16, 118, 624, 232)
    feature_kim(d, 648, 118, 360, 114)
    feature_nino(d, 648, 236, 360, 114)
    # numbers strip
    numbers_strip(d, 16, 356, 992, 54)
    # story grid: 5 cols x 6 rows, 29 stories + tally card
    gx, gy, gw, gh, gap = 16, 416, 992, 534, 5
    cols, rows = 5, 6
    cw = (gw - gap * (cols - 1)) // cols
    ch = (gh - gap * (rows - 1)) // rows
    for i, story in enumerate(STORIES):
        col, row = i % cols, i // cols
        story_card(d, gx + col * (cw + gap), gy + row * (ch + gap), cw, ch, story)
    col, row = len(STORIES) % cols, len(STORIES) // cols
    tally_card(d, gx + col * (cw + gap), gy + row * (ch + gap), cw, ch)
    # ticker + footer
    ticker(d, 16, 956, 992)
    foot = ("Every story above happened or was first reported on Friday 4 December 2026. "
            "Sources: Reuters · AP · AFP · UN · WMO · EU Commission · RNZ Pacific · PACNEWS · ESPNcricinfo.")
    put(d, (W // 2, 996), foot, font("sans", 9.5), MUTED, "ma")
    img.save("entry.png", format="PNG", optimize=False)


if __name__ == "__main__":
    main()
