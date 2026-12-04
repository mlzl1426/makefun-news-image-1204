#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Deterministic layout, no randomness: every element sits at fixed
coordinates, so re-running this file reproduces entry.png byte for byte.
The shipped entry program (main.ts) copies entry.png to /output; this
script is the image's source, kept in the repo for review.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 26, 34)
NAVY = (16, 32, 58)
RED = (178, 34, 34)
GOLD = (201, 138, 24)
GREY = (92, 96, 108)
CARD = (255, 253, 248)
LINE = (214, 207, 190)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading, max_lines=3):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, colour):
    fnt = font(FB, 15)
    w = int(draw.textlength(label, font=fnt)) + 16
    draw.rounded_rectangle([x, y, x + w, y + 24], 5, fill=colour)
    draw.text((x + 8, y + 4), label, font=fnt, fill=(255, 255, 255))
    return x + w


def masthead(draw):
    draw.rectangle([0, 0, W, 128], fill=NAVY)
    draw.rectangle([0, 128, W, 134], fill=GOLD)
    draw.text((36, 14), "THE WORLD IN ONE DAY", font=font(FS, 44), fill=(255, 255, 255))
    draw.text((38, 68), "FRIDAY 4 DECEMBER 2026", font=font(FB, 40), fill=(255, 205, 84))
    draw.text((700, 22), "ONE IMAGE", font=font(FB, 20), fill=(190, 205, 230))
    draw.text((700, 48), "11 STORIES", font=font(FB, 20), fill=(190, 205, 230))
    draw.text((700, 74), "6 REGIONS", font=font(FB, 20), fill=(190, 205, 230))
    draw.ellipse([924, 22, 988, 86], outline=(255, 205, 84), width=3)
    draw.ellipse([940, 22, 972, 86], outline=(255, 205, 84), width=2)
    draw.line([924, 54, 988, 54], fill=(255, 205, 84), width=2)


def hero(draw):
    top, bot = 146, 452
    draw.rectangle([24, top, 1000, bot], fill=(30, 38, 62))
    for i in range(9):  # dusk sky bands
        shade = (30 + i * 6, 38 + i * 5, 62 + i * 4)
        draw.rectangle([24, top + i * 16, 1000, top + i * 16 + 16], fill=shade)
    sun = [806, 168, 884, 246]
    draw.ellipse(sun, fill=(240, 120, 60))
    # missile arc into the mall roof
    pts = [(150, 190), (280, 168), (420, 176), (540, 210), (612, 262)]
    draw.line(pts, fill=(255, 170, 70), width=5)
    draw.polygon([(612, 262), (592, 248), (600, 272)], fill=(255, 200, 90))
    # skyline silhouettes
    towers = [(40, 300, 90), (96, 268, 60), (162, 322, 74), (242, 282, 54),
              (302, 330, 84), (392, 292, 58), (456, 318, 66)]
    for x, y, w in towers:
        draw.rectangle([x, y, x + w, bot], fill=(18, 22, 38))
        for wy in range(y + 12, bot - 14, 22):
            draw.rectangle([x + 8, wy, x + 16, wy + 8], fill=(255, 214, 110))
    # the Oasis mall: wide block, lit windows, smoke over the roof
    draw.rectangle([540, 300, 800, bot], fill=(44, 52, 84))
    draw.rectangle([540, 300, 800, 322], fill=(70, 80, 118))
    for wx in range(556, 786, 26):
        for wy in range(336, 436, 26):
            draw.rectangle([wx, wy, wx + 15, wy + 13], fill=(255, 222, 130))
    for cx, cy, r in [(640, 282, 26), (676, 258, 32), (716, 238, 26), (752, 222, 18)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 124, 140))
    draw.text((556, 303), "OASIS", font=font(FB, 15), fill=(255, 255, 255))
    # headline panel, right side
    draw.rectangle([812, 300, 992, bot], fill=(250, 246, 236))
    tag(draw, 826, 312, "EUROPE - WAR", RED)
    draw.text((826, 346), "KYIV MALL", font=font(FB, 23), fill=INK)
    draw.text((826, 374), "HIT - 4 DEAD", font=font(FB, 23), fill=RED)
    draw.text((826, 406), "3rd day of strikes", font=font(FR, 14), fill=GREY)
    draw.text((826, 426), "Berlin summons envoy", font=font(FR, 14), fill=GREY)
    draw.text((830, 166), "4", font=font(FB, 92), fill=(255, 205, 84))
    draw.text((892, 226), "dead, 20\ntreated", font=font(FB, 17), fill=(255, 255, 255))
    draw.text((40, 160), "KYIV, UKRAINE", font=font(FB, 19), fill=(255, 255, 255))


CARDS = [
    ("ASIA - DIPLOMACY", (38, 110, 160), "Kim ends China visit",
     "Tea with Xi, Tianjin night cruise; trade push.", "3 days", "globe"),
    ("ASIA - POLITICS", (128, 84, 160), "India redraws its map",
     "Bigger parliament, new boundaries, women's seats.", "1/3", "ballot"),
    ("CLIMATE", (204, 110, 30), "Record El Nino holds",
     "Strongest since 1950 (WMO); risk into 2027.", "~100%", "sun"),
    ("EUROPE - TECH", (30, 130, 110), "Meta failed on scams",
     "EU: Facebook, Instagram breached digital rules.", "DSA", "shield"),
    ("ASIA - DISASTER", (70, 120, 190), "Nepal: 3,915 flood dead",
     "August-flood missing declared dead, 623 foreign.", "3,915", "wave"),
    ("MIDDLE EAST", (170, 90, 40), "Gaza camps under water",
     "Winter rain floods tents and hospital grounds.", "RAIN", "tent"),
    ("AMERICAS - ECONOMY", (40, 90, 60), "World mourns Buffett",
     "Tributes for the Oracle of Omaha, 96.", "$160bn", "chart"),
    ("TECH - SECURITY", (90, 60, 140), "Encryption alarm",
     "Anthropic find shakes quantum-safe standards.", "2 stds", "lock"),
    ("AFRICA", (160, 130, 30), "UN famine alarm",
     "Somalia, South Sudan, Sudan flashing red.", "$2.8bn", "wheat"),
]


def icon(draw, kind, cx, cy, colour):
    r = 17
    if kind == "globe":
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=3)
        draw.line([cx - r, cy, cx + r, cy], fill=colour, width=2)
        draw.arc([cx - 8, cy - r, cx + 8, cy + r], 90, 270, fill=colour, width=2)
    elif kind == "ballot":
        draw.rectangle([cx - r, cy - 4, cx + r, cy + r], outline=colour, width=3)
        draw.rectangle([cx - 8, cy - r, cx + 8, cy - 2], fill=colour)
    elif kind == "sun":
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=colour)
        for dx, dy in [(0, -16), (0, 16), (-16, 0), (16, 0), (-12, -12), (12, 12), (-12, 12), (12, -12)]:
            draw.line([cx + dx * 0.7, cy + dy * 0.7, cx + dx, cy + dy], fill=colour, width=3)
    elif kind == "shield":
        draw.polygon([(cx, cy - r), (cx + r, cy - 8), (cx + r - 3, cy + 8), (cx, cy + r), (cx - r + 3, cy + 8), (cx - r, cy - 8)], outline=colour, width=3)
    elif kind == "wave":
        for k in range(3):
            y = cy - 10 + k * 10
            draw.arc([cx - r, y - 6, cx, y + 8], 0, 180, fill=colour, width=3)
            draw.arc([cx, y - 6, cx + r, y + 8], 180, 360, fill=colour, width=3)
    elif kind == "tent":
        draw.polygon([(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)], outline=colour, width=3)
        draw.polygon([(cx, cy + 2), (cx + 7, cy + r), (cx - 7, cy + r)], fill=colour)
    elif kind == "chart":
        draw.line([cx - r, cy + r, cx - r, cy - r], fill=colour, width=3)
        draw.line([cx - r, cy + r, cx + r, cy + r], fill=colour, width=3)
        draw.line([(cx - 12, cy + 8), (cx - 3, cy - 2), (cx + 4, cy + 3), (cx + 14, cy - 12)], fill=colour, width=3)
    elif kind == "lock":
        draw.rectangle([cx - 12, cy - 2, cx + 12, cy + r], outline=colour, width=3)
        draw.arc([cx - 9, cy - r, cx + 9, cy + 4], 180, 360, fill=colour, width=3)
        draw.ellipse([cx - 3, cy + 5, cx + 3, cy + 11], fill=colour)
    elif kind == "wheat":
        draw.line([cx, cy + r, cx, cy - r], fill=colour, width=3)
        for k in range(4):
            y = cy - 12 + k * 8
            draw.line([cx, y, cx - 10, y - 6], fill=colour, width=3)
            draw.line([cx, y, cx + 10, y - 6], fill=colour, width=3)


def grid(draw):
    x0, y0, cw, ch, gap = 24, 466, 317, 148, 12
    for i, (label, colour, head, fact, big, kind) in enumerate(CARDS):
        cx = x0 + (i % 3) * (cw + gap)
        cy = y0 + (i // 3) * (ch + gap)
        draw.rounded_rectangle([cx, cy, cx + cw, cy + ch], 10, fill=CARD, outline=LINE, width=2)
        draw.rectangle([cx, cy, cx + cw, cy + 8], fill=colour)
        tag(draw, cx + 12, cy + 16, label, colour)
        icon(draw, kind, cx + cw - 30, cy + 30, colour)
        text_block(draw, (cx + 12, cy + 48), head, font(FB, 20), INK, cw - 24, 24, 2)
        text_block(draw, (cx + 12, cy + 100), fact, font(FR, 14), GREY, cw - 118, 18, 2)
        bf = font(FB, 25)
        bw = draw.textlength(big, font=bf)
        draw.text((cx + cw - 12 - bw, cy + ch - 38), big, font=bf, fill=colour)


def footer(draw):
    y = 946
    draw.rectangle([24, y, 1000, 1004], fill=NAVY)
    draw.text((40, y + 10), "SPORT: Stokes rules out Test comeback - \"watching from the posh seats\"",
              font=font(FB, 17), fill=(255, 255, 255))
    draw.text((40, y + 34), "TODAY IN PARIS: shadow-fleet conference - EU adds 113 sanctions listings",
              font=font(FB, 17), fill=(255, 205, 84))
    draw.text((24, 1008), "Sources: Reuters, AP, WMO, EU Commission - events of Friday 4 December 2026, all time zones",
              font=font(FR, 12), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    hero(draw)
    grid(draw)
    footer(draw)
    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
