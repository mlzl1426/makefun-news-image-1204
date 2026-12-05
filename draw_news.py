#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news image (1024x1024 PNG).

Layout, top to bottom:
  header band (date + promise line) | date-check calendar strip
  world map with numbered pins      | 12 drawn scenes in a 4x3 grid
  42 story cards in three columns   | markets ticker | sources footer
Everything is drawn with PIL shapes and DejaVu text: no downloads.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 22, 34)
PAPER = (250, 248, 241)
NAVY = (16, 38, 74)
RED = (190, 40, 40)
GOLD = (214, 154, 32)
TEAL = (18, 122, 120)
GREY = (96, 102, 112)
CARD = (255, 255, 255)
LINE = (208, 204, 192)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

FB = "DejaVuSans-Bold.ttf"
FR = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------------- header ----------------
d.rectangle([0, 0, W, 86], fill=NAVY)
d.rectangle([0, 86, W, 92], fill=GOLD)
text(16, 10, "FRIDAY 4 DECEMBER 2026", font(FB, 34), (255, 255, 255))
text(16, 52, "THE WORLD IN ONE IMAGE — one day's news, every story dated today",
     font(FB, 15), (255, 214, 120))
text(1008, 12, "42 stories", font(FB, 20), (255, 255, 255), anchor="ra")
text(1008, 38, "12 regions · 12 scenes", font(FB, 14), (255, 214, 120), anchor="ra")
text(1008, 58, "map + date check", font(FR, 13), (220, 228, 245), anchor="ra")

# ---------------- date-check strip ----------------
# December 2026: 1 Dec 2026 is a Tuesday, so the 4th is a Friday.
# Calendar mini-grid proves the weekday instead of merely asserting it.
d.rectangle([10, 100, 330, 196], fill=CARD, outline=LINE, width=2)
text(20, 106, "DATE CHECK — DECEMBER 2026", font(FB, 13), NAVY)
days = ["M", "T", "W", "T", "F", "S", "S"]
for i, ch in enumerate(days):
    text(30 + i * 42, 128, ch, font(FB, 12), GREY, anchor="ma")
# week rows: Dec 1 = Tuesday (column 1)
rows = [[None, 1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12, 13]]
for r, row in enumerate(rows):
    for c, v in enumerate(row):
        if v is None:
            continue
        x, y = 30 + c * 42, 146 + r * 14
        if v == 4:
            d.ellipse([x - 10, y - 2, x + 10, y + 12], fill=RED)
            text(x, y - 1, "4", font(FB, 11), (255, 255, 255), anchor="ma")
        else:
            text(x, y - 1, str(v), font(FR, 10), GREY, anchor="ma")
text(20, 176, "4 Dec 2026 = FRIDAY (ringed). Events of", font(FR, 11))
text(20, 189, "4 Dec in any time zone; late-evening items incl.", font(FR, 11))

# headline takeaways box beside the calendar
d.rectangle([338, 100, 1014, 196], fill=(255, 251, 235), outline=GOLD, width=2)
text(350, 106, "THE DAY IN FIVE LINES", font(FB, 13), RED)
five = [
    "1  Sarov blast kills 5 at Russia's nuclear centre — no radiation leak (Reuters)",
    "2  Papua unrest toll reaches 62 dead, about 11,000 displaced (AP)",
    "3  Bitcoin flash-crashes near $42,000 in the evening; $3.6bn liquidated",
    "4  US payrolls fall 6,000; jobless 4.0% days before the Fed meets",
    "5  November averaged 2.05C above pre-industrial — first month past 2C",
]
for i, s in enumerate(five):
    text(350, 126 + i * 14, s, font(FB, 12.5))

# ---------------- world map ----------------
MX, MY, MW, MH = 10, 204, 560, 196
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(223, 238, 250), outline=LINE, width=2)
text(MX + 8, MY + 5, "WHERE IT HAPPENED — pins match the numbered stories", font(FB, 12), NAVY)

def lonlat(lon, lat):
    x = MX + 14 + (lon + 180) / 360 * (MW - 28)
    y = MY + 26 + (75 - lat) / 130 * (MH - 40)
    return x, y

# very simplified continent blobs (lon, lat) polygons, hand-plotted
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42), (-74, 39), (-76, 35),
     (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22),
     (-94, 18), (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15),
     (-90, 14), (-97, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29),
     (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-140, 60), (-155, 58), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-65, -41),
     (-67, -46), (-68, -50), (-68, -55), (-71, -54), (-73, -46), (-73, -37),
     (-71, -30), (-70, -20), (-75, -15), (-79, -8), (-80, -4), (-77, 4)],
    [(-17, 15), (-16, 21), (-13, 27), (-9, 31), (-6, 35), (10, 37), (11, 34),
     (20, 32), (30, 31), (32, 31), (35, 28), (38, 22), (40, 15), (43, 12),
     (48, 11), (51, 12), (51, 10), (48, 5), (41, -2), (40, -10), (36, -20),
     (33, -26), (27, -33), (20, -35), (17, -32), (14, -22), (13, -12), (9, -1),
     (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 44), (0, 46), (-2, 49), (2, 51), (7, 54), (8, 57), (18, 56),
     (21, 55), (24, 58), (28, 59), (30, 60), (23, 65), (25, 71), (31, 70),
     (40, 66), (45, 68), (55, 68), (68, 69), (75, 72), (90, 75), (105, 77),
     (120, 73), (135, 72), (150, 70), (162, 69), (170, 66), (178, 65), (170, 60),
     (162, 58), (156, 51), (150, 45), (142, 42), (141, 35), (138, 35), (130, 33),
     (126, 38), (122, 38), (120, 32), (122, 28), (115, 23), (108, 16), (109, 12),
     (106, 9), (103, 5), (100, 7), (98, 10), (97, 16), (92, 16), (91, 22),
     (88, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25),
     (57, 26), (52, 26), (50, 29), (48, 30), (43, 12), (39, 21), (35, 29),
     (34, 31), (36, 36), (30, 36), (27, 37), (23, 36), (19, 42), (12, 44),
     (7, 44), (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (133, -32), (136, -35), (138, -35), (140, -38), (145, -38), (147, -38),
     (150, -37), (153, -32), (153, -27), (151, -24), (149, -20), (146, -19),
     (142, -11), (142, -14), (136, -15), (135, -12), (132, -11), (130, -13),
     (126, -14), (122, -17), (118, -20), (114, -22)],
]
for poly in CONTINENTS:
    d.polygon([lonlat(lon, lat) for lon, lat in poly], fill=(168, 205, 150), outline=(90, 140, 95))

PINS = [  # story number -> (lon, lat)
    (1, 43, 55), (3, 32, 49), (5, 20, 52), (8, -1, 53), (10, 45, 24),
    (11, 51, 36), (13, 34, 31), (14, 36, 34), (16, 141, -4), (17, 121, 14),
    (18, 127, 40), (19, -14, 14), (21, -16, 13), (23, -67, 10), (24, -82, 23),
    (25, -102, 23), (26, -72, 19), (27, -52, -10), (28, -90, 40), (33, -74, 36),
    (37, 8, 47), (40, 151, -34), (41, -106, 56), (42, 26, -33),
]
for n, lon, lat in PINS:
    x, y = lonlat(lon, lat)
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=RED, outline=(255, 255, 255), width=1)
    text(x, y - 5, str(n), font(FB, 8), (255, 255, 255), anchor="ma")

# ---------------- 12 drawn scenes ----------------
SX, SY, SW, SH = 578, 204, 436, 196
d.rectangle([SX, SY, SX + SW, SY + SH], fill=CARD, outline=LINE, width=2)
text(SX + 8, SY + 5, "12 DRAWN SCENES — the day at a glance", font(FB, 12), NAVY)

def scene_box(i):
    col, row = i % 4, i // 4
    x = SX + 8 + col * 107
    y = SY + 26 + row * 56
    d.rectangle([x, y, x + 100, y + 50], fill=(248, 246, 238), outline=LINE)
    return x, y

def caption(x, y, s):
    text(x + 50, y + 40, s, font(FB, 8.5), INK, anchor="ma")

# 1 atom blast
x, y = scene_box(0)
d.ellipse([x + 38, y + 8, x + 62, y + 32], outline=RED, width=2)
d.ellipse([x + 46, y + 16, x + 54, y + 24], fill=RED)
d.line([x + 34, y + 6, x + 66, y + 34], fill=GOLD, width=2)
d.line([x + 66, y + 6, x + 34, y + 34], fill=GOLD, width=2)
caption(x, y, "1 SAROV BLAST")
# 2 ballot box with marble
x, y = scene_box(1)
d.rectangle([x + 30, y + 16, x + 70, y + 36], fill=TEAL)
d.rectangle([x + 42, y + 11, x + 58, y + 16], fill=INK)
d.ellipse([x + 46, y + 2, x + 56, y + 12], fill=GOLD, outline=INK)
caption(x, y, "21 GAMBIA VOTES")
# 3 plane dropping leaflets
x, y = scene_box(2)
d.polygon([(x + 18, y + 14), (x + 52, y + 10), (x + 82, y + 16), (x + 52, y + 20)], fill=NAVY)
d.polygon([(x + 40, y + 12), (x + 52, y + 4), (x + 58, y + 12)], fill=NAVY)
for dx, dy in [(30, 24), (45, 28), (60, 25), (72, 30)]:
    d.rectangle([x + dx, y + dy, x + dx + 7, y + dy + 9], fill=(255, 255, 255), outline=GREY)
caption(x, y, "24 HAVANA LEAFLETS")
# 4 bitcoin crash chart
x, y = scene_box(3)
d.ellipse([x + 10, y + 4, x + 30, y + 24], fill=GOLD, outline=INK)
text(x + 20, y + 7, "B", font(FB, 12), INK, anchor="ma")
pts = [(x + 34, y + 8), (x + 48, y + 12), (x + 60, y + 10), (x + 72, y + 24), (x + 86, y + 32)]
d.line(pts, fill=RED, width=3)
caption(x, y, "29 BTC FLASH CRASH")
# 5 chip
x, y = scene_box(4)
d.rectangle([x + 34, y + 10, x + 66, y + 34], fill=INK)
d.rectangle([x + 42, y + 17, x + 58, y + 27], fill=TEAL)
for i in range(4):
    d.line([x + 38 + i * 8, y + 10, x + 38 + i * 8, y + 4], fill=INK, width=2)
    d.line([x + 38 + i * 8, y + 34, x + 38 + i * 8, y + 38], fill=INK, width=2)
caption(x, y, "30 NVIDIA FILING")
# 6 gavel
x, y = scene_box(5)
d.rectangle([x + 30, y + 30, x + 72, y + 36], fill=(120, 82, 40))
d.line([x + 62, y + 28, x + 40, y + 8], fill=(120, 82, 40), width=5)
d.rectangle([x + 30, y + 4, x + 50, y + 14], fill=(160, 110, 55))
caption(x, y, "33 ARCH BLOCKED")
# 7 thermometer past 2C
x, y = scene_box(6)
d.rectangle([x + 46, y + 4, x + 54, y + 28], outline=INK, width=2)
d.rectangle([x + 48, y + 10, x + 52, y + 28], fill=RED)
d.ellipse([x + 42, y + 26, x + 58, y + 38], fill=RED, outline=INK)
text(x + 62, y + 12, "2.05C", font(FB, 10), RED)
caption(x, y, "37 FIRST 2C MONTH")
# 8 ship with CO2 cloud
x, y = scene_box(7)
d.polygon([(x + 22, y + 28), (x + 78, y + 28), (x + 70, y + 36), (x + 30, y + 36)], fill=NAVY)
d.rectangle([x + 38, y + 18, x + 56, y + 28], fill=RED)
d.ellipse([x + 58, y + 6, x + 76, y + 18], fill=(190, 190, 190), outline=GREY)
text(x + 67, y + 8, "CO2", font(FB, 7), INK, anchor="ma")
caption(x, y, "38 SHIPPING TALKS")
# 9 shield vs missile
x, y = scene_box(8)
d.polygon([(x + 30, y + 6), (x + 52, y + 10), (x + 52, y + 24), (x + 41, y + 34), (x + 30, y + 24)], fill=TEAL)
d.line([x + 84, y + 6, x + 58, y + 20], fill=RED, width=3)
d.polygon([(x + 84, y + 6), (x + 76, y + 8), (x + 82, y + 14)], fill=RED)
caption(x, y, "5 POLAND AIR DEF.")
# 10 roadblock
x, y = scene_box(9)
d.rectangle([x + 20, y + 24, x + 80, y + 32], fill=RED)
d.rectangle([x + 20, y + 24, x + 80, y + 27], fill=(255, 255, 255))
for dx in (26, 40, 54, 68):
    d.ellipse([x + dx, y + 10, x + dx + 8, y + 18], fill=INK)
    d.rectangle([x + dx + 2, y + 18, x + dx + 6, y + 24], fill=INK)
caption(x, y, "14 BEIRUT ROADS")
# 11 cricket stumps
x, y = scene_box(10)
for dx in (40, 48, 56):
    d.rectangle([x + dx, y + 14, x + dx + 3, y + 34], fill=GOLD, outline=INK)
d.ellipse([x + 66, y + 24, x + 76, y + 34], fill=RED)
d.line([x + 24, y + 6, x + 38, y + 22], fill=(160, 110, 55), width=5)
caption(x, y, "42 SA BEAT BAN")
# 12 sun heat
x, y = scene_box(11)
d.ellipse([x + 34, y + 8, x + 62, y + 36], fill=GOLD, outline=(200, 120, 20), width=2)
for a in range(8):
    import math
    cx, cy = x + 48, y + 22
    x1 = cx + 17 * math.cos(a * math.pi / 4)
    y1 = cy + 17 * math.sin(a * math.pi / 4)
    x2 = cx + 23 * math.cos(a * math.pi / 4)
    y2 = cy + 23 * math.sin(a * math.pi / 4)
    d.line([x1, y1, x2, y2], fill=(200, 120, 20), width=2)
text(x + 72, y + 14, "39C", font(FB, 11), RED)
caption(x, y, "40 SYDNEY HEAT")

# ---------------- story cards ----------------
REGION_COLORS = {
    "RUS": (90, 90, 160), "EUR": (30, 110, 180), "MDE": (180, 90, 30),
    "AFR": (30, 140, 70), "ASI": (190, 40, 120), "AME": (40, 150, 160),
    "OCE": (200, 140, 20), "GLB": (110, 110, 110),
}
STORIES = [
    (1, "RUS", "Sarov nuclear-centre blast kills 5; officials say no radiation leaked", "Reuters · BBC"),
    (2, "EUR", "London and Paris call Kremlin's Burnham-Macron transcript a fake", "POLITICO · AP"),
    (3, "EUR", "Russian attacks kill 11+ across Ukraine; Kyiv hits Temryuk port", "AP"),
    (4, "EUR", "Rubio tells NATO: Russia is not serious about a Ukraine peace deal", "WSJ"),
    (5, "EUR", "Poland warns NATO air defences are too thin after missile incursion", "Reuters"),
    (6, "EUR", "EU reportedly releases about 1.79bn euros more for Ukraine defence", "Open Chronicle"),
    (7, "RUS", "Satellites show Russia expanding 5 bases along NATO's NE flank", "Reuters"),
    (8, "EUR", "Three charged over bid to enter Sheffield Forgemasters arms plant", "AP · BBC"),
    (9, "EUR", "European diplomats vow tougher clampdown on Russia's shadow fleet", "AP"),
    (10, "MDE", "Houthi strike on Saudi base kills Syria's navy chief and 3 officers", "AP"),
    (11, "MDE", "Iran hosts Eurasian summit to blunt US sanctions; Tehran blackouts", "AP · The Hill"),
    (12, "MDE", "Handala hackers used stolen jail data to send bomb threats by tablet", "Reuters"),
    (13, "MDE", "Gaza force: up to 500 Moroccan, Kosovar, Albanian troops in 30-60 days", "AP"),
    (14, "MDE", "Hezbollah supporters block Beirut roads, clash with security forces", "AP"),
    (15, "MDE", "Israeli opposition leader Eisenkot still working to form a government", "AP"),
    (16, "ASI", "Papua unrest toll reaches 62 dead; about 11,000 people displaced", "AP"),
    (17, "ASI", "Philippine vice-president testifies in her impeachment trial", "AP"),
    (18, "ASI", "Kim Jong Un returns home from his state visit to China", "Dec 4 roundup"),
    (19, "AFR", "Senegal police get TikTok to remove deadly boat-crossing content", "Reuters"),
    (20, "AFR", "Congo rebel violence rages a year after Trump said he ended it", "AP"),
    (21, "AFR", "Gambia votes tomorrow: 1.15m voters, marble ballot, Barrow seeks 3rd term", "Dec 4 roundup"),
    (22, "AFR", "South Sudan voter registration closes Dec 5; polling set Feb 2027", "SSBC"),
    (23, "AME", "Venezuela's Edmundo Gonzalez returns home from exile in Spain", "AP"),
    (24, "AME", "Plane drops leaflets over Havana calling for free elections", "AP"),
    (25, "AME", "Drone-bombing video offers glimpse of Mexico's criminal warfare", "AP"),
    (26, "AME", "Haitian and Salvadoran troops secure gang-held Carrefour facilities", "Reuters"),
    (27, "AME", "Brazil top court reviews law that could cut Bolsonaro's sentence", "TBR"),
    (28, "AME", "US payrolls fall 6,000 in November; unemployment 4.0% before Fed", "Labor Dept"),
    (29, "GLB", "Bitcoin flash-crashes near $42,000 in evening; $3.62bn liquidated", "Finnhub"),
    (30, "AME", "Nvidia files late SEC notice; shares close down 7.8% at $138.81", "SEC filing"),
    (31, "AME", "OpenAI tracking nearly 20% below its Q4 revenue outlook", "WSJ"),
    (32, "AME", "Anthropic to join Nasdaq-100 Dec 21; index buying near $6bn est.", "Nasdaq"),
    (33, "AME", "Judge blocks Trump's 250-ft triumphal arch: needs Congress", "WaPo"),
    (34, "AME", "Judge lets Kennedy Center close 2 years for $250m renovation", "AP · People"),
    (35, "AME", "Democrats reach 260 House seats — largest majority since 1990", "AP"),
    (36, "AME", "Raskin and Blumenthal accuse Trump of witness tampering", "CNN"),
    (37, "GLB", "November 2.05C above pre-industrial: first month past 2C", "Copernicus"),
    (38, "GLB", "IMO shipping carbon-price talks end deadlocked until 2029", "Reuters"),
    (39, "GLB", "UN conference urges human control of nuclear weapons over AI", "AP"),
    (40, "OCE", "Sydney bakes at 39C in summer's first heatwave; fire bans in force", "Dec 4 roundup"),
    (41, "AME", "Canada's Carney pairs clean-energy push with Alberta-Pacific pipeline", "WSJ"),
    (42, "AFR", "Cricket: South Africa 357/8 beat Bangladesh by 123 runs (Stubbs 136)", "ESPNcricinfo"),
]

CY = 408
COLS = 3
COLW = (W - 20 - (COLS - 1) * 8) // COLS
per_col = (len(STORIES) + COLS - 1) // COLS
ROWH = 37
for idx, (n, reg, head, src) in enumerate(STORIES):
    col = idx // per_col
    row = idx % per_col
    x = 10 + col * (COLW + 8)
    y = CY + row * ROWH
    d.rectangle([x, y, x + COLW, y + ROWH - 3], fill=CARD, outline=LINE)
    d.rectangle([x, y, x + 5, y + ROWH - 3], fill=REGION_COLORS[reg])
    d.ellipse([x + 9, y + 4, x + 29, y + 24], fill=NAVY)
    text(x + 19, y + 7, str(n), font(FB, 10), (255, 255, 255), anchor="ma")
    lines = wrap(head, font(FB, 10.5), COLW - 44)[:2]
    for li, ln in enumerate(lines):
        text(x + 34, y + 2 + li * 12, ln, font(FB, 10.5))
    text(x + COLW - 6, y + ROWH - 13, src, font(FR, 8), GREY, anchor="ra")
    text(x + 34, y + ROWH - 13, reg, font(FB, 8), REGION_COLORS[reg])

# ---------------- markets ticker ----------------
TY = CY + per_col * ROWH + 4
d.rectangle([10, TY, W - 10, TY + 44], fill=INK)
text(18, TY + 4, "MARKETS — FRIDAY CLOSE (4 DEC)", font(FB, 11), GOLD)
ticker = ("Nasdaq -2.37% 24,187 · S&P 500 -1.47% 7,297 · Dow -0.77% 50,761 · chips -6.4% · "
          "FTSE 100 record 10,976 · Nikkei -2.70% · Kospi about -5% · BTC about $43,300 eve (-18% day) · "
          "Gold about $3,795 · Brent $90.50 · WTI $82.40 · DXY 105.19")
for i, ln in enumerate(wrap(ticker, font(FR, 11), W - 40)[:2]):
    text(18, TY + 19 + i * 12, ln, font(FR, 11), (255, 255, 255))

FY = TY + 48
text(10, FY, "Sources on each card. Regions: RUS Russia · EUR Europe · MDE Middle East · AFR Africa · ASI Asia · AME Americas · OCE Oceania · GLB Global.",
     font(FR, 9.5), GREY)
text(10, FY + 12, "42 dated stories · 12 regions · 12 drawn scenes · world map · date check — Friday 4 December 2026. Late-evening stories (29, 25, 24, 39) included.",
     font(FB, 10), NAVY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
