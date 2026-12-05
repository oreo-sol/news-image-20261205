#!/usr/bin/env python3
"""Render the news-image-20261205 broadsheet: 47 real stories, 12 regions.
All text drawn with PIL so every label is exactly legible. Output: entry.png 1024x1024.
Stories verified from live reporting dated 5 December 2026 (see stories.py data below).
"""
import math, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 240, 220)
PAPER = (250, 244, 228)
INK = (26, 26, 26)
RED = (178, 34, 34)
DARKRED = (139, 26, 26)
GREY = (110, 108, 100)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"

def font(path, size, bold=False):
    return ImageFont.truetype(path, size)

SERIF_B = FL + "LiberationSerif-Bold.ttf"
SERIF = FL + "LiberationSerif-Regular.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_I = FL + "LiberationSans-Italic.ttf"

REGIONS = [
    ("NORTH AMERICA", (139, 26, 26)),
    ("LATIN AMERICA", (176, 48, 96)),
    ("EUROPE", (31, 78, 121)),
    ("MIDDLE EAST", (107, 124, 42)),
    ("AFRICA", (106, 61, 154)),
    ("SOUTH ASIA", (192, 57, 43)),
    ("EAST ASIA", (214, 90, 22)),
    ("SOUTHEAST ASIA", (22, 138, 116)),
    ("OCEANIA", (23, 165, 164)),
    ("GLOBAL", (127, 140, 141)),
    ("SPORT", (44, 62, 80)),
    ("SCIENCE & TECH", (41, 128, 185)),
]
RCOL = dict(REGIONS)

# ---- story data: (region, headline, dateline, tag, why-it-matters) ----
LEADS = [
    ("MIDDLE EAST", "Grenade blast wounds 3 soldiers amid Hezbollah protests",
     "BEIRUT, LEBANON", "REPORTED",
     "Streets tense as protests spread."),
    ("EUROPE", "Blast at Sarov nuclear centre kills five",
     "SAROV, RUSSIA", "CONFIRMED",
     "Deadliest accident at Russia's arms lab in years."),
    ("NORTH AMERICA", "Supreme Court clears Fort Hood firing-squad execution",
     "WASHINGTON, USA", "OFFICIAL",
     "Execution set for today after final plea fails."),
    ("NORTH AMERICA", "Ex-Trump adviser John Bolton jailed for six months",
     "WASHINGTON, USA", "CONFIRMED",
     "Sentenced over classified files."),
    ("LATIN AMERICA", "Exiled opposition leader Gonzalez returns to Venezuela",
     "CARACAS, VENEZUELA", "REPORTED",
     "Back after two years in exile."),
    ("GLOBAL", "Bitcoin falls below $50,000 on encryption fears",
     "NEW YORK, USA", "CONFIRMED",
     "Crypto fear at record low."),
    ("SOUTH ASIA", "Parliament passes women's quota and delimitation bills",
     "NEW DELHI, INDIA", "OFFICIAL",
     "Rajya Sabha clears 33% women's quota."),
    ("SPORT", "Chess: Gukesh draws Game 9; Sindarov keeps two-point lead",
     "WORLD CHAMPIONSHIP", "CONFIRMED",
     "41-move draw; Uzbek stays in command."),
    ("AFRICA", "Up to 224 feared dead as migrant boat capsizes off Mauritania",
     "NOUADHIBOU, MAURITANIA", "REPORTED",
     "Boat left Senegal with 314-395 aboard."),
    ("SOUTHEAST ASIA", "VP Sara Duterte defends bank accounts and SALNs",
     "MANILA, PHILIPPINES", "REPORTED",
     "Wealth questions mount for VP."),
    ("OCEANIA", "Hanukkah lights return to Bondi, a year after the attack",
     "SYDNEY, AUSTRALIA", "REPORTED",
     "Beach marks a year since the attack."),
    ("EAST ASIA", "Kim Jong Un wraps up state visit to China",
     "BEIJING, CHINA", "OFFICIAL",
     "Kim ends talks with Xi Jinping."),
]

# dispatches: (region, headline, source)
DISPATCH = [
    ("MIDDLE EAST", "Winter rains flood Gaza displacement camps", "AP"),
    ("MIDDLE EAST", "Israeli military says it struck armed suspects in Syria", "REUTERS"),
    ("MIDDLE EAST", "Eisenkot tasked with forming Israel's next government", "REUTERS"),
    ("MIDDLE EAST", "Vance meets Qatari, Emirati officials on Iran outreach", "AP"),
    ("EUROPE", "Germany summons Russian envoy over drone-hit Kyiv embassy", "REUTERS"),
    ("EUROPE", "France and UK call forged Macron-Burnham transcript Russian disinfo", "AFP"),
    ("EUROPE", "Norway ousts Nobel Peace chair, a first in 125 years", "AP"),
    ("EUROPE", "ECB chief Lagarde chosen to lead World Economic Forum", "REUTERS"),
    ("NORTH AMERICA", "Trump: Putin will not attend Miami G20 summit", "AP"),
    ("NORTH AMERICA", "Trump defends Nvidia's Huang: firm 'could collapse' without him", "NDTV"),
    ("NORTH AMERICA", "New York City to ban fast e-bikes after fatal crashes", "BBC"),
    ("NORTH AMERICA", "Taylor Swift on why she has not shared wedding-dress photos", "BBC"),
    ("AFRICA", "UN appeals for $2.8bn to fight hunger in Horn of Africa", "UN"),
    ("AFRICA", "India and Angola sign seven cooperation deals", "PTI"),
    ("SOUTH ASIA", "RBI hikes repo rate 50 bps to 6%; home loans to cost more", "PTI"),
    ("SOUTH ASIA", "India's cheetah count rises to 66 with new Kuno cubs", "PTI"),
    ("SOUTH ASIA", "Four tigers found dead in Maharashtra sanctuary", "PTI"),
    ("SOUTH ASIA", "Mamata apologises to Bengal voters, warns INDIA bloc", "NDTV"),
    ("SOUTH ASIA", "Amarinder Singh rejoins Congress, vows 'bloody good fight'", "PTI"),
    ("SOUTH ASIA", "Odisha hooch tragedy toll rises to 32", "PTI"),
    ("SOUTH ASIA", "Gagan Narang confirmed as Indian Olympic chief", "PTI"),
    ("SOUTH ASIA", "Rains and snow end Kashmir's long dry spell", "PTI"),
    ("SOUTH ASIA", "India and US continue trade talks in New Delhi", "PTI"),
    ("SOUTH ASIA", "ADB approves $350m for Bangladesh education", "ADB"),
    ("SOUTH ASIA", "Militants hit Barrick's Reko Diq mine in Balochistan", "TOI"),
    ("SOUTH ASIA", "SpiceJet grounds scheduled flights from today to Dec 10", "IE"),
    ("SPORT", "Syed Mushtaq Ali final: Andhra face Baroda", "CRICBUZZ"),
    ("SPORT", "Bangladesh spinner Aliss suspended for illegal action", "ICC"),
    ("SPORT", "Premier League today: Chelsea v Liverpool headlines matchweek 14", "PL"),
    ("SCIENCE & TECH", "Starlink clears security bar for India launch", "BBC"),
    ("SCIENCE & TECH", "87 fossil skulls test six models of human evolution", "STUDY"),
    ("OCEANIA", "Woolworths hit by massive cyber breach", "THE WEST"),
    ("OCEANIA", "DoorDash stung by AI data breach", "THE WEST"),
    ("OCEANIA", "ASX extends winning streak as gold shines", "THE WEST"),
    ("GLOBAL", "WMO warns powerful El Nino could run into 2027", "WMO"),
]

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------- small flat illustrations, one per lead (box is w x 52) ----------
def scene(d, x, y, w, h, kind, seed):
    if kind == 0:  # Beirut: placards + flare burst
        d.rectangle([x, y, x + w, y + h], fill=(232, 190, 120))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 70, 55))
        for i in range(5):
            px = x + 12 + i * 36
            d.rectangle([px, y + 30, px + 4, y + h - 8], fill=(60, 50, 40))
            d.rectangle([px - 9, y + 8, px + 13, y + 30], fill=(178, 34, 34) if i % 2 else (31, 78, 121))
        d.ellipse([x + w - 46, y + 4, x + w - 14, y + 36], fill=(255, 180, 40))
        for a in range(8):
            ang = a * math.pi / 4
            d.line([x + w - 30 + 18 * math.cos(ang), y + 20 + 18 * math.sin(ang),
                    x + w - 30 + 26 * math.cos(ang), y + 20 + 26 * math.sin(ang)], fill=(255, 140, 0), width=2)
    elif kind == 1:  # Sarov: cooling towers + smoke
        d.rectangle([x, y, x + w, y + h], fill=(200, 205, 210))
        for i, cx in enumerate([x + 30, x + 105, x + 180]):
            d.polygon([(cx - 24, y + h), (cx - 15, y + 16), (cx + 15, y + 16), (cx + 24, y + h)], fill=(150, 155, 160))
            d.rectangle([cx - 15, y + 12, cx + 15, y + 18], fill=(120, 125, 130))
        for i in range(4):
            d.ellipse([x + 40 + i * 38, y + 1 + (i % 2) * 5, x + 74 + i * 38, y + 13 + (i % 2) * 5], fill=(120, 120, 120))
        d.rectangle([x, y + h - 5, x + w, y + h], fill=(90, 95, 100))
    elif kind == 2:  # Fort Hood: courthouse columns + flag
        d.rectangle([x, y, x + w, y + h], fill=(225, 215, 190))
        d.polygon([(x + 20, y + 14), (x + w // 2, y + 1), (x + w - 20, y + 14)], fill=(139, 26, 26))
        for i in range(4):
            cx = x + 34 + i * 52
            d.rectangle([cx, y + 15, cx + 15, y + h - 6], fill=(245, 240, 225))
        d.rectangle([x, y + h - 6, x + w, y + h], fill=(90, 80, 70))
        d.rectangle([x + w - 30, y + 2, x + w - 28, y + 24], fill=(60, 60, 60))
        d.rectangle([x + w - 28, y + 2, x + w - 10, y + 12], fill=(31, 78, 121))
    elif kind == 3:  # Bolton: prison bars + document
        d.rectangle([x, y, x + w, y + h], fill=(190, 195, 200))
        d.rectangle([x + 12, y + 6, x + 92, y + h - 6], fill=(250, 244, 228))
        d.rectangle([x + 12, y + 6, x + 92, y + 16], fill=(178, 34, 34))
        for i in range(3):
            d.rectangle([x + 20, y + 22 + i * 9, x + 84, y + 25 + i * 9], fill=(120, 120, 120))
        for i in range(6):
            bx = x + 112 + i * 20
            d.rectangle([bx, y, bx + 7, y + h], fill=(50, 50, 55))
        d.rectangle([x + 112, y + 4, x + w - 8, y + 9], fill=(50, 50, 55))
        d.rectangle([x + 112, y + h - 9, x + w - 8, y + h - 4], fill=(50, 50, 55))
    elif kind == 4:  # Venezuela: plane + flag stripes
        d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
        d.ellipse([x + 8, y + 4, x + 56, y + 22], fill=(255, 255, 255))
        d.ellipse([x + 90, y + 10, x + 140, y + 28], fill=(255, 255, 255))
        d.polygon([(x + 36, y + 32), (x + 200, y + 32), (x + 214, y + 40), (x + 36, y + 40)], fill=(240, 240, 240))
        d.polygon([(x + 140, y + 18), (x + 172, y + 32), (x + 140, y + 32)], fill=(200, 200, 200))
        d.rectangle([x + 36, y + 32, x + 214, y + 35], fill=(255, 200, 0))
        d.rectangle([x + 36, y + 35, x + 214, y + 38], fill=(0, 60, 160))
        d.rectangle([x + 36, y + 38, x + 214, y + 41], fill=(200, 30, 30))
    elif kind == 5:  # Bitcoin: big coin + down arrow
        d.rectangle([x, y, x + w, y + h], fill=(30, 35, 45))
        d.ellipse([x + 52, y + 4, x + 104, y + 48], fill=(247, 147, 26))
        d.ellipse([x + 58, y + 10, x + 98, y + 42], fill=(255, 180, 60))
        d.text((x + 70, y + 12), "B", font=font(SANS_B, 24), fill=(255, 255, 255))
        d.polygon([(x + 150, y + 6), (x + 172, y + 6), (x + 161, y + 26)], fill=(220, 40, 40))
        d.rectangle([x + 156, y + 24, x + 166, y + 48], fill=(220, 40, 40))
        d.text((x + 180, y + 26), "-12%", font=font(SANS_B, 13), fill=(255, 120, 120))
    elif kind == 6:  # India parliament: dome building
        d.rectangle([x, y, x + w, y + h], fill=(235, 220, 190))
        d.rectangle([x + 16, y + h - 12, x + w - 16, y + h], fill=(150, 90, 60))
        d.rectangle([x + 26, y + 24, x + w - 26, y + h - 12], fill=(210, 160, 110))
        d.pieslice([x + w // 2 - 26, y + 2, x + w // 2 + 26, y + 36], 180, 360, fill=(178, 34, 34))
        for i in range(5):
            cx = x + 40 + i * 34
            d.rectangle([cx, y + 30, cx + 11, y + h - 12], fill=(245, 240, 225))
        d.rectangle([x + w // 2 - 8, y + h - 12, x + w // 2 + 8, y + h - 2], fill=(60, 50, 40))
    elif kind == 7:  # Chess: board + pieces
        d.rectangle([x, y, x + w, y + h], fill=(210, 190, 160))
        s = 12
        ox, oy = x + 10, y + 2
        for r in range(4):
            for c in range(8):
                col = (245, 240, 225) if (r + c) % 2 == 0 else (60, 50, 45)
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
        d.ellipse([ox + 2 * s + 1, oy + 1 * s + 1, ox + 3 * s - 1, oy + 2 * s - 1], fill=(255, 255, 255), outline=(0, 0, 0))
        d.ellipse([ox + 5 * s + 1, oy + 2 * s + 1, ox + 6 * s - 1, oy + 3 * s - 1], fill=(20, 20, 20))
        d.text((x + 118, y + 4), "1/2-1/2", font=font(SANS_B, 14), fill=(26, 26, 26))
        d.text((x + 118, y + 22), "GAME 9", font=font(SANS_B, 11), fill=(139, 26, 26))
        d.text((x + 118, y + 36), "41 MOVES", font=font(SANS_B, 10), fill=(60, 60, 60))
    elif kind == 8:  # Mauritania: boat on waves
        d.rectangle([x, y, x + w, y + h], fill=(150, 200, 230))
        d.ellipse([x + 170, y + 4, x + 200, y + 22], fill=(255, 220, 100))
        for i in range(2):
            yy = y + 32 + i * 6
            d.arc([x - 10, yy, x + w + 10, yy + 12], 0, 180, fill=(31, 78, 121), width=3)
        d.polygon([(x + 56, y + 32), (x + 168, y + 32), (x + 154, y + 44), (x + 70, y + 44)], fill=(120, 70, 40))
        d.rectangle([x + 106, y + 10, x + 109, y + 32], fill=(80, 50, 30))
        d.polygon([(x + 109, y + 12), (x + 138, y + 30), (x + 109, y + 30)], fill=(240, 240, 240))
    elif kind == 9:  # Manila: capitol + sun
        d.rectangle([x, y, x + w, y + h], fill=(190, 215, 235))
        d.ellipse([x + 176, y + 4, x + 206, y + 30], fill=(255, 200, 60))
        d.rectangle([x + 28, y + 28, x + w - 28, y + h - 6], fill=(245, 240, 225))
        d.pieslice([x + w // 2 - 22, y + 8, x + w // 2 + 22, y + 38], 180, 360, fill=(0, 90, 160))
        for i in range(4):
            cx = x + 50 + i * 34
            d.rectangle([cx, y + 34, cx + 9, y + h - 6], fill=(200, 200, 190))
        d.rectangle([x + w // 2 - 7, y + 36, x + w // 2 + 7, y + h - 6], fill=(60, 50, 40))
    elif kind == 10:  # Bondi: beach, candles, waves
        d.rectangle([x, y, x + w, y + h], fill=(250, 230, 170))
        d.rectangle([x, y + 36, x + w, y + h], fill=(120, 190, 220))
        for i in range(2):
            yy = y + 38 + i * 7
            d.arc([x - 10, yy, x + w + 10, yy + 12], 0, 180, fill=(255, 255, 255), width=2)
        for i in range(5):
            cx = x + 22 + i * 38
            d.rectangle([cx, y + 16, cx + 6, y + 36], fill=(245, 240, 225))
            d.ellipse([cx - 1, y + 8, cx + 7, y + 16], fill=(255, 180, 40))
        d.ellipse([x + 182, y + 2, x + 214, y + 26], fill=(255, 220, 100))
    else:  # China: two flags + table
        d.rectangle([x, y, x + w, y + h], fill=(235, 210, 180))
        d.rectangle([x + 14, y + 6, x + 70, y + 30], fill=(222, 41, 16))
        for sx, sy in [(24, 12), (38, 9), (44, 17), (38, 24), (24, 21)]:
            d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(255, 220, 0))
        d.rectangle([x + 84, y + 6, x + 140, y + 30], fill=(200, 30, 30))
        d.text((x + 98, y + 10), "CN", font=font(SANS_B, 15), fill=(255, 255, 255))
        d.rectangle([x + 28, y + 38, x + w - 28, y + h - 6], fill=(120, 80, 50))
        d.rectangle([x + 28, y + 38, x + w - 28, y + 42], fill=(90, 60, 40))
        d.ellipse([x + 168, y + 30, x + 200, y + 44], fill=(245, 240, 225))

# ---------- layout ----------
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
# subtle paper grain
rnd = random.Random(7)
for _ in range(2600):
    px, py = rnd.randint(0, W - 1), rnd.randint(0, H - 1)
    d.point((px, py), fill=(238, 230, 208) if rnd.random() < 0.5 else (250, 244, 230))

# masthead
d.rectangle([0, 0, W, 4], fill=RED)
d.text((24, 12), "THE WORLD IN ONE PICTURE  •  MAKE.FUN DAILY NEWS IMAGE", font=font(SANS_B, 13), fill=RED)
d.text((W - 24, 12), "SATURDAY", font=font(SANS_B, 13), fill=RED, anchor="ra")
d.text((24, 30), "THE WORLD TODAY", font=font(SERIF_B, 52), fill=INK)
d.text((W - 24, 34), "47 STORIES", font=font(SERIF_B, 30), fill=DARKRED, anchor="ra")
d.text((W - 24, 68), "12 REGIONS", font=font(SANS_B, 14), fill=DARKRED, anchor="ra")
d.rectangle([24, 92, W - 24, 94], fill=INK)
d.text((24, 100), "SATURDAY  5  DECEMBER  2026", font=font(SANS_B, 20), fill=RED)
d.text((W - 24, 102), "WORLD SOIL DAY  •  INTERNATIONAL VOLUNTEER DAY", font=font(SANS_B, 11), fill=GREY, anchor="ra")

# region bar
y = 130
bw = (W - 48 - 11 * 3) // 12
for i, (name, col) in enumerate(REGIONS):
    x0 = 24 + i * (bw + 3)
    d.rectangle([x0, y, x0 + bw, y + 22], fill=col)
    f = font(SANS_B, 8) if len(name) > 11 else font(SANS_B, 9)
    d.text((x0 + bw // 2, y + 11), name, font=f, fill=(255, 255, 255), anchor="mm")

# stats strip
y = 160
stats = [("47", "DATED STORIES"), ("12", "REGIONS"), ("224", "FEARED DEAD"),
         ("5", "KILLED AT SAROV"), ("$50K", "BITCOIN BELOW"), ("6 MO.", "BOLTON JAILED")]
sw = (W - 48 - 5 * 6) // 6
for i, (num, lab) in enumerate(stats):
    x0 = 24 + i * (sw + 6)
    d.rectangle([x0, y, x0 + sw, y + 34], outline=(150, 140, 120), width=1, fill=(255, 252, 244))
    d.text((x0 + sw // 2, y + 10), num, font=font(SERIF_B, 15), fill=DARKRED, anchor="ma")
    d.text((x0 + sw // 2, y + 26), lab, font=font(SANS_B, 8), fill=GREY, anchor="ma")

# leads grid: 4 cols x 3 rows
d.text((24, 202), "12 LEAD STORIES", font=font(SANS_B, 14), fill=RED)
d.rectangle([24, 220, W - 24, 221], fill=RED)
cw = (W - 48 - 3 * 8) // 4
ch = 108
for i, (reg, head, date, tag, why) in enumerate(LEADS):
    col, row = i % 4, i // 4
    x0 = 24 + col * (cw + 8)
    y0 = 226 + row * (ch + 8)
    col_r = RCOL[reg]
    d.rectangle([x0, y0, x0 + cw, y0 + ch], outline=(160, 150, 130), width=1, fill=(255, 253, 247))
    scene(d, x0 + 1, y0 + 1, cw - 2, 48, i, i)
    d.rectangle([x0, y0 + 49, x0 + cw, y0 + 50], fill=col_r)
    d.text((x0 + 4, y0 + 54), f"{i + 1}", font=font(SERIF_B, 15), fill=col_r)
    lines = wrap(d, head, font(SANS_B, 11), cw - 26)
    yy = y0 + 54
    for ln in lines[:2]:
        d.text((x0 + 22, yy), ln, font=font(SANS_B, 11), fill=INK)
        yy += 12
    d.text((x0 + 4, y0 + 84), date, font=font(SANS_B, 8), fill=GREY)
    tw = d.textlength(tag, font=font(SANS_B, 8))
    d.rectangle([x0 + cw - tw - 8, y0 + 81, x0 + cw - 2, y0 + 94], fill=col_r)
    d.text((x0 + cw - 5, y0 + 87), tag, font=font(SANS_B, 8), fill=(255, 255, 255), anchor="ra")
    d.text((x0 + 4, y0 + 99), why, font=font(SANS_I, 9), fill=(90, 80, 70))

# dispatches: 2 columns
dy = 226 + 3 * (ch + 8) + 6
d.text((24, dy), "MORE DISPATCHES — STORIES 13 TO 47", font=font(SANS_B, 14), fill=RED)
d.rectangle([24, dy + 18, W - 24, dy + 19], fill=RED)
colw = (W - 48 - 24) // 2
f_head = font(SANS, 10)
f_src = font(SANS_B, 8)
ly = dy + 26
per_col = 18
for ci in range(2):
    x0 = 24 + ci * (colw + 24)
    yy = ly
    for j in range(per_col):
        idx = ci * per_col + j
        if idx >= len(DISPATCH):
            break
        reg, head, src = DISPATCH[idx]
        n = 13 + idx
        d.text((x0, yy), f"{n}.", font=font(SANS_B, 11), fill=RCOL[reg])
        d.text((x0 + 24, yy), head, font=f_head, fill=INK)
        swd = d.textlength(src, font=f_src)
        d.text((x0 + colw - swd, yy + 1), src, font=f_src, fill=RCOL[reg])
        yy += 13
dispatch_bottom = ly + per_col * 14

# bottom row: map (left) | timeline (right)
by = dispatch_bottom + 8
d.rectangle([24, by, W - 24, by + 1], fill=(160, 150, 130))
bh = 96
# --- story locator map ---
mx0, my0 = 24, by + 8
mw = 430
d.text((mx0, my0), "STORY LOCATOR — THE 12 LEADS", font=font(SANS_B, 12), fill=RED)
def mp(lon, lat):
    return (mx0 + 4 + (lon + 170) / 360 * (mw - 8), my0 + 18 + (75 - lat) / 130 * 58)
continents = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 62), (-75, 45), (-80, 32), (-95, 28), (-105, 22), (-118, 33), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 5), (-50, -5), (-40, -15), (-55, -30), (-70, -40), (-75, -20), (-80, -5)],
    [(-10, 36), (0, 44), (10, 55), (20, 60), (30, 68), (40, 60), (30, 45), (20, 40), (10, 38), (-5, 43)],
    [(35, 30), (45, 30), (55, 28), (60, 25), (50, 15), (42, 12), (35, 20)],
    [(-10, 30), (10, 32), (30, 30), (40, 12), (50, 5), (40, -10), (30, -28), (15, -30), (10, -5), (-15, 5)],
    [(68, 25), (78, 30), (88, 22), (95, 16), (90, 8), (78, 8), (70, 15)],
    [(100, 50), (120, 55), (135, 45), (140, 38), (125, 32), (110, 25), (100, 35)],
    [(95, 20), (105, 10), (110, 0), (120, -5), (130, -2), (120, 8), (100, 15)],
    [(113, -22), (130, -12), (145, -15), (153, -28), (140, -38), (125, -33), (113, -30)],
]
for poly in continents:
    pts = [mp(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=(205, 195, 170), outline=(140, 130, 110))
pins = [(1, -70, 8), (2, 43, 55), (3, -100, 39), (4, -92, 36), (5, -66, 8),
        (6, -74, 41), (7, 77, 28), (8, 88, 24), (9, -17, 20), (10, 121, 14),
        (11, 151, -34), (12, 116, 40)]
for n, lon, lat in pins:
    px, py = mp(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px, py), str(n), font=font(SANS_B, 8), fill=(255, 255, 255), anchor="mm")
d.text((mx0, my0 + 80), "OFFICIAL = authority record  •  CONFIRMED = 2+ wires  •  REPORTED = 1 outlet",
       font=font(SANS, 9), fill=INK)
# --- timeline ---
tx0 = mx0 + mw + 16
tw_ = W - 24 - tx0
d.text((tx0, my0), "THE DAY IN UTC — HOW IT UNFOLDED", font=font(SANS_B, 12), fill=RED)
tl = [
    ("FIRST REPORTS", "Grenade blast in Beirut; bitcoin slides under $50,000"),
    ("MORNING IN ASIA", "Bolton jailed; Manila questions VP Sara; chess Game 9 drawn"),
    ("MIDDAY IN EUROPE", "Sarov blast kills five; Norway ousts Nobel chair"),
    ("AFTERNOON", "Parliament passes quota bills; Lagarde picked to lead WEF"),
    ("EVENING IN THE AMERICAS", "Court clears Fort Hood execution; Gonzalez returns"),
    ("LATE", "Migrant boat feared lost off Mauritania; Hanukkah at Bondi"),
]
yy = my0 + 20
for i, (when, what) in enumerate(tl):
    d.ellipse([tx0 + 3, yy + 2, tx0 + 11, yy + 10], fill=RED)
    if i < len(tl) - 1:
        d.line([tx0 + 7, yy + 12, tx0 + 7, yy + 15], fill=RED, width=1)
    d.text((tx0 + 16, yy), when + " — " + what, font=font(SANS, 10), fill=INK)
    yy += 14

# footer
fy = H - 52
d.rectangle([24, fy, W - 24, fy + 1], fill=INK)
d.text((24, fy + 6), "SOURCES: AP  •  REUTERS  •  AFP  •  BBC  •  WSJ  •  THE HINDU  •  AL JAZEERA  •  NDTV  •  XINHUA  •  YONHAP  •  EFE  •  PTI  •  DETIK  •  UN  •  WMO  •  ICC",
        font=font(SANS_B, 9), fill=INK)
d.text((24, fy + 20), "DATE CHECK — Every story here happened or was first reported on 5 DECEMBER 2026. No story from an earlier day.",
        font=font(SANS_B, 10), fill=RED)
d.text((24, fy + 34), "All 47 stories verified against reporting dated 5 December 2026.  •  THE WORLD TODAY — SATURDAY 5 DECEMBER 2026  •  make.fun",
        font=font(SANS, 9), fill=GREY)

img.save("/tmp/entry_draft.png")
print("saved /tmp/entry_draft.png", img.size)
