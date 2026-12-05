#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026 world news, burgundy/cream, map centre."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BURG = (74, 14, 24)
BURG_D = (46, 8, 16)
BURG_L = (122, 26, 40)
CREAM = (250, 243, 226)
CREAM_D = (238, 226, 198)
INK = (38, 20, 22)
GOLD = (212, 160, 64)
TEAL = (18, 52, 60)
TEAL_L = (32, 92, 102)
GREY = (110, 96, 92)
WHITE = (255, 252, 244)

FD = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "LiberationSerif-Bold.ttf"
SANS_B = "LiberationSans-Bold.ttf"
SANS_R = "LiberationSans-Regular.ttf"
SANS_I = "LiberationSans-Italic.ttf"

img = Image.new("RGB", (W, H), BURG)
d = ImageDraw.Draw(img, "RGBA")
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(84 - 38 * t), int(16 - 8 * t), int(28 - 12 * t)))

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, width, leading, max_lines=9):
    for ln in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def card(x, y, w, h, fill=CREAM, radius=10):
    d.rounded_rectangle([x + 3, y + 4, x + w + 3, y + h + 4], radius, fill=(0, 0, 0, 70))
    d.rounded_rectangle([x, y, x + w, y + h], radius, fill=fill)

def pin_badge(x, y, num, r=13, fill=BURG_L):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=GOLD, width=2)
    f = font(SANS_B, 14 if num < 10 else 12)
    tw = d.textlength(str(num), font=f)
    d.text((x - tw / 2, y - 8), str(num), font=f, fill=WHITE)

def scene(x, y, w, h, num, kicker, head, body, source, accent):
    card(x, y, w, h)
    d.rounded_rectangle([x, y, x + w, y + 26], 10, fill=accent)
    d.rectangle([x, y + 16, x + w, y + 26], fill=accent)
    pin_badge(x + 18, y + 13, num, r=11)
    d.text((x + 36, y + 6), kicker, font=font(SANS_B, 12), fill=WHITE)
    yy = text_block(x + 10, y + 32, head, font(SANS_B, 16), INK, w - 20, 19, 2)
    yy = text_block(x + 10, yy + 2, body, font(SANS_R, 12), (62, 44, 44), w - 20, 15, 3 if h < 150 else 4)
    d.text((x + 10, y + h - 17), source, font=font(SANS_I, 10), fill=GREY)

def hero_side(x, y, w, h, num, kicker, head, body, source, stat, stat_sub, accent, tag=None):
    card(x, y, w, h)
    d.rounded_rectangle([x, y, x + w, y + 92], 10, fill=accent)
    d.rectangle([x, y + 70, x + w, y + 92], fill=accent)
    for i in range(7):
        cx = x + 18 + i * 34
        d.ellipse([cx, y + 58 + (i % 3) * 7, cx + 44, y + 84 + (i % 3) * 7], fill=(255, 255, 255, 36))
    pin_badge(x + 20, y + 20, num, r=13)
    d.text((x + 40, y + 12), kicker, font=font(SANS_B, 13), fill=WHITE)
    if tag:
        tw = d.textlength(tag, font=font(SANS_B, 13))
        d.rounded_rectangle([x + w - tw - 22, y + 8, x + w - 8, y + 30], 5, fill=GOLD)
        d.text((x + w - tw - 15, y + 12), tag, font=font(SANS_B, 13), fill=BURG_D)
    d.text((x + 14, y + 34), stat, font=font(SERIF_B, 34), fill=WHITE)
    d.text((x + 16, y + 72), stat_sub, font=font(SANS_B, 11), fill=(255, 236, 200))
    yy = text_block(x + 11, y + 100, head, font(SANS_B, 19), INK, w - 22, 22, 2)
    yy = text_block(x + 11, yy + 3, body, font(SANS_R, 12.5 if False else 12), (62, 44, 44), w - 22, 15.5, 5)
    d.text((x + 11, y + h - 18), source, font=font(SANS_I, 10.5 if False else 10), fill=GREY)

LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62), (-78, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-97, 16), (-105, 20), (-110, 24), (-114, 30), (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-65, -41), (-65, -47), (-69, -52), (-71, -54), (-74, -50), (-73, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (33, 28), (35, 24), (38, 20), (40, 15), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10), (38, -18), (35, -24), (32, -29), (27, -34), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4), (2, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (3, 53), (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (40, 64), (35, 60), (30, 55), (28, 50), (30, 46), (28, 41), (23, 40), (22, 37), (19, 40), (15, 38), (16, 40), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    [(30, 46), (40, 47), (48, 46), (50, 44), (54, 46), (60, 51), (70, 52), (85, 50), (100, 50), (115, 50), (130, 48), (140, 46), (142, 52), (150, 60), (160, 62), (170, 66), (178, 65), (170, 60), (158, 52), (150, 45), (142, 42), (140, 38), (129, 38), (126, 40), (122, 38), (120, 32), (122, 28), (115, 23), (108, 18), (106, 9), (103, 2), (100, 6), (98, 12), (94, 17), (91, 22), (88, 22), (85, 19), (80, 15), (77, 8), (73, 18), (70, 22), (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (44, 29), (42, 32), (36, 36), (30, 36), (27, 37), (30, 41), (33, 42), (36, 41), (40, 43), (38, 47)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (135, -35), (138, -36), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25), (151, -20), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13), (141, -17), (140, -18), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9), (142, -8), (137, -7), (132, -4)],
    [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 42), (139, 38), (136, 35), (132, 33)],
]

def draw_map(x, y, w, h):
    card(x, y, w, h, fill=(240, 228, 196))
    d.rounded_rectangle([x, y, x + w, y + 30], 10, fill=BURG)
    d.rectangle([x, y + 18, x + w, y + 30], fill=BURG)
    d.text((x + 12, y + 7), "WHERE IT HAPPENED — PINS 1–13", font=font(SANS_B, 13), fill=(255, 236, 200))
    d.text((x + w - 118, y + 7), "FRIDAY MAP", font=font(SANS_B, 13), fill=GOLD)
    mx, my, mw, mh = x + 8, y + 36, w - 16, h - 46
    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (76 - lat) / 132 * mh)
    for lon in range(-150, 181, 30):
        gx, _ = proj(lon, 0)
        d.line([(gx, my), (gx, my + mh)], fill=(90, 60, 40, 40))
    for lat in range(-40, 71, 20):
        _, gy = proj(0, lat)
        d.line([(mx, gy), (mx + mw, gy)], fill=(90, 60, 40, 40))
    for poly in LAND:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TEAL_L, outline=(14, 60, 70))
    pins = {1: (141, -4), 2: (43, 55), 3: (52, 57), 4: (30, 31), 5: (58, 25),
            6: (12, 50), 7: (-98, 39), 8: (78, 21), 9: (-72, 33), 10: (-124, 38),
            11: (124, 34), 12: (131, 42), 13: (44, 20)}
    for num, (lon, lat) in pins.items():
        px, py = proj(lon, lat)
        d.line([(px, py), (px, py + 9)], fill=GOLD, width=2)
        pin_badge(px, py - 4, num, r=11)

# Masthead
d.rectangle([0, 0, W, 84], fill=CREAM)
d.text((14, 6), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=BURG_L)
title = "Friday 4 December 2026"
tf = font(SERIF_B, 44)
d.text(((W - d.textlength(title, font=tf)) / 2, 22), title, font=tf, fill=BURG_D)
sub = "32 stories · two-source verified · heroes + scenes pinned 1–13"
sf = font(SANS_B, 13)
d.text(((W - d.textlength(sub, font=sf)) / 2, 66), sub, font=sf, fill=(120, 70, 40))
d.line([(10, 82), (1014, 82)], fill=GOLD, width=2)

# Left hero + scenes
hero_side(10, 88, 240, 248, 1, "PAPUA · INDONESIA", "64 dead in Papua–Kendari unrest toll",
          "Police said Friday: 62 killed in Papua + 2 in Kendari, 69 injured, 11,111 displaced; Wamena alone 39 dead. Main riots were 1–2 Dec.",
          "Reuters · AP — OFFICIAL", "64 DEAD", "11,111 DISPLACED", (140, 34, 44))
scene(10, 346, 240, 162, 2, "RUSSIA · SAROV", "5 die at nuclear-weapons research centre",
      "Thu-night blast disclosed Fri: gunpowder charge exploded at a conventional munitions site; fire put out, radiation normal, no public threat.",
      "Reuters · AP — OFFICIAL", TEAL_L)
scene(10, 518, 240, 162, 3, "UKRAINE · WAR", "Ukraine says it hit explosives plant",
      "Overnight into Friday: Sverdlov plant in Dzerzhinsk struck, 53rd GRAU Arsenal targeted; governor said 2 industrial sites damaged by drones.",
      "Reuters · Ukraine General Staff", (90, 70, 130))
scene(10, 690, 240, 162, 4, "GAZA · AID", "Displacement sites called 'disaster zones'",
      "The winter emergency committee on Friday urged people to move to higher ground. 22,500 tents flooded or damaged was announced Thursday.",
      "Anadolu · ANTARA — REPORTED", (170, 96, 30))

# Right hero + scenes
hero_side(774, 88, 240, 248, 5, "IRAN · HORMUZ", "IRGC claims 3 tankers hit mines",
          "Iran's IRGC claimed Friday that 3 tankers struck mines overnight and burned — 2 north of Khasab, 1 near Musandam. No names or casualties given; not independently verified.",
          "AP · Arab News — CLAIM", "3 TANKERS", "CLAIM — UNVERIFIED", (24, 70, 96), tag="CLAIM")
scene(774, 346, 240, 162, 6, "RUSSIA · UK / FRANCE", "Burnham–Macron transcript row escalates",
      "UK envoy Nigel Casey told Moscow Friday the transcript is fake; France summoned a senior Russian official in Paris. Call allegedly 16 Oct.",
      "Reuters · AP — CONFIRMED", (70, 90, 60))
scene(774, 518, 240, 162, 8, "INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
      "The MPC voted 5–1 on Friday. October retail inflation was 6.09%, above the 6% tolerance cap; the stance stays 'calibrated tightening'.",
      "RBI · Reuters — OFFICIAL", (150, 80, 20))
scene(774, 690, 240, 162, 9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
      "Friday snapshot about $51,100, the lowest since August 2024 (CoinDesk). US spot Bitcoin ETFs lost $715.6m on Thursday.",
      "CoinDesk · Reuters — TODAY", (120, 84, 16))

# Centre: map, wide hero, four scenes
draw_map(260, 88, 504, 306)
hx, hy, hw, hh = 260, 404, 504, 160
card(hx, hy, hw, hh, fill=BURG)
d.rounded_rectangle([hx, hy, hx + 188, hy + hh], 10, fill=(212, 160, 64))
d.rectangle([hx + 168, hy, hx + 188, hy + hh], fill=(212, 160, 64))
pin_badge(hx + 22, hy + 22, 7, r=13)
d.text((hx + 42, hy + 14), "UNITED STATES · JOBS", font=font(SANS_B, 12), fill=BURG_D)
d.text((hx + 16, hy + 44), "−6,000", font=font(SERIF_B, 40), fill=BURG_D)
d.text((hx + 18, hy + 92), "NOV PAYROLLS", font=font(SANS_B, 12), fill=BURG_D)
for i, bh in enumerate([30, 22, 38, 7]):
    bx = hx + 20 + i * 40
    d.rectangle([bx, hy + hh - 14 - bh, bx + 24, hy + hh - 14], fill=BURG_L if i == 3 else (90, 50, 30))
text_block(hx + 202, hy + 12, "US payrolls fall 6,000 in November", font(SANS_B, 21), CREAM, hw - 216, 24, 2)
text_block(hx + 202, hy + 64, "Far below the +90,000 forecast. Unemployment fell 4.1% to 4.0% as the labour force shrank. October payrolls were revised to +144,000.",
           font(SANS_R, 13), (245, 230, 205), hw - 216, 17, 4)
d.text((hx + 202, hy + hh - 20), "Reuters · BLS — OFFICIAL", font=font(SANS_I, 11), fill=(230, 200, 170))

scene(260, 574, 247, 130, 10, "TECH · OPENAI", "OpenAI revenue flat at ~$50bn a year",
      "WSJ Fri: annualised revenue to end-Nov ~$50bn, flat ~2 months, ~20% below Q4 target; Nvidia fell ~4% early.",
      "WSJ · Investopedia — REPORTED", (60, 60, 110))
scene(517, 574, 247, 130, 11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
      "Seoul appeals court Fri cut Yoon Suk Yeol's term in the N. Korea drone / 2024 martial-law case. Kim 23 yrs, Yeo 10.",
      "Reuters · Yonhap — CONFIRMED", (110, 50, 90))
scene(260, 714, 247, 130, 12, "NORTH KOREA · SUBMARINE", "Nuclear sub exterior 'in final stage'",
      "S. Korean military intel Fri: 8,700-ton first nuclear-powered sub nearing completion outside; working reactor / launch unclear.",
      "Reuters · Yonhap — REPORTED", (40, 80, 80))
scene(517, 714, 247, 130, 13, "SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
      "Missile toward Riyadh intercepted Friday, second straight night. Debris injuring 4 was Thursday, not Friday.",
      "Al Jazeera · Gulf News/SPA", (90, 110, 40))

# ALSO strip: stories 14-32
ALSO = [
    "14 OECD: global growth 3.2% in 2026, 3.3% in 2027–28 — OECD·Reuters",
    "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5% for 5 yrs — Reuters·MLex",
    "16 Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters·CNA",
    "17 Abby Choi ex-husband + 2 ex-in-laws jailed for life in Hong Kong — AP·BBC",
    "18 Ethiopia amended constitution takes effect 8 Dec — Fana·EBC",
    "19 Paris: ~40 nations meet on Russia 'shadow fleet' sanctions — Reuters·Le Monde",
    "20 Estonia FM: would close Baltic Sea to Russia if it attacks EU/NATO — DW·RND",
    "21 Kyiv mourning day; sometimes 700MW of 1,600MW needed — Reuters·SRN",
    "22 Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA·MEE",
    "23 Trump: Putin not expected at Florida G20, 14–15 Dec — AP·NY Post",
    "24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters·AP",
    "25 Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters",
    "26 France to back EU authorisation of Tesla assisted driving — Reuters",
    "27 Six EU public banks plan at least €500m defence funds — Reuters·Euronext",
    "28 Tesla starts assisted-driving upgrade rollout in China — Reuters·CarNewsChina",
    "29 Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters·Morningstar",
    "30 AirAsia carbon surcharge RM2–RM15 international from 15 Jan — Reuters·AFP",
    "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — HBL·TradeBrains",
    "32 STOXX 600 −0.25% to 654.91 at 08:00 GMT after 6 up sessions — Reuters·Sharecast",
]
card(10, 860, 1004, 100, fill=(58, 10, 20))
d.text((18, 864), "ALSO FRIDAY — 19 MORE STORIES (14–32)", font=font(SANS_B, 12), fill=GOLD)
col_w = 196
for idx, item in enumerate(ALSO):
    col, row = divmod(idx, 4)
    if idx == 16:
        col, row = 4, 0
    elif idx > 16:
        col, row = 4, idx - 16
    cx = 18 + col * (col_w + 4)
    cy = 880 + row * 19
    lines = wrap(item, font(SANS_R, 9), col_w - 4)[:2]
    for j, ln in enumerate(lines):
        d.text((cx, cy + j * 10), ln, font=font(SANS_R, 9), fill=CREAM)

# Date check + ticker
d.rounded_rectangle([10, 966, 1014, 1016], 8, fill=CREAM_D)
d.text((16, 969), "DATE CHECK — Thu 3 Dec, NOT Friday news: González returns to Venezuela · Carney misses 2030 emissions target · Kyiv mall strike kills 4 · Nepal 3,915 missing declared dead",
       font=font(SANS_B, 10.5 if False else 10), fill=BURG_D)
d.text((16, 983), "Also 3 Dec: WMO El Niño warning · Kim Jong Un leaves China · Gaza 500-troop talk · CARE Nyala drone · UBS billionaires report · Europa Clipper flyby · one-tanker Hormuz claim",
       font=font(SANS_R, 10), fill=INK)
d.text((16, 998), "TICKER (Fri snapshot): BTC ~$51,100 tested $50k · RBI repo 6.00% · US payrolls −6,000 · Sensex 83,796.94 +0.52% · STOXX 600 654.91 −0.25% · Sources on every card",
       font=font(SANS_B, 10), fill=BURG_L)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out))
