#!/usr/bin/env python3
"""Renderer for news-image-20261205: one PNG front page for Saturday 5 Dec 2026.

Evening-edition layout: deep navy ground, cream type, amber and coral
accents. Pillow only, no network, no outside assets. Layout, copy and
every drawn mark are fixed in this file, so two runs write identical
bytes. Run from this folder:  python3 render.py  (writes entry.png)
"""

from PIL import Image, ImageDraw, ImageFont

S = 1024
BG = (13, 20, 36)
PANEL = (22, 32, 54)
PANEL2 = (27, 40, 66)
CREAM = (240, 234, 220)
MUTED = (154, 164, 184)
EDGE = (52, 68, 98)
AMBER = (232, 164, 65)
CORAL = (226, 84, 72)
TEAL = (64, 190, 178)
SKY = (110, 168, 232)
GREEN = (96, 196, 128)

FD = "/usr/share/fonts/truetype/noto/"
SERIF = FD + "NotoSerif-Black.ttf"
BLACK = FD + "NotoSans-Black.ttf"
XB = FD + "NotoSans-ExtraBold.ttf"
BOLD = FD + "NotoSans-Bold.ttf"
SEMI = FD + "NotoSans-SemiBold.ttf"
REG = FD + "NotoSans-Regular.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def tw(d, s, fnt):
    b = d.textbbox((0, 0), s, font=fnt)
    return b[2] - b[0]


def wrap(d, s, fnt, max_w):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(d, t, fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, s, fnt, fill, max_w, leading):
    for ln in wrap(d, s, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def panel(d, box, fill=PANEL):
    d.rounded_rectangle(box, radius=10, fill=fill, outline=EDGE, width=1)


def kicker(d, x, y, s, color):
    d.text((x, y), s, font=f(SEMI, 15), fill=color)
    return y + 24


def headline(d, x, y, s, size, max_w, leading=None):
    return para(d, x, y, s, f(XB, size), CREAM, max_w, leading or size + 5)


def stat(d, x, y, big, small, color, big_size=38):
    d.text((x, y), big, font=f(BLACK, big_size), fill=color)
    d.text((x, y + big_size + 4), small, font=f(SEMI, 14), fill=MUTED)
    return y + big_size + 26


def masthead(d):
    d.text((36, 26), "THE WORLD IN ONE DAY", font=f(SERIF, 47), fill=CREAM)
    d.text((38, 84), "SATURDAY, 5 DECEMBER 2026  ·  EVENING EDITION",
           font=f(SEMI, 17), fill=AMBER)
    d.text((38, 108), "An AI selloff shakes Wall Street as strikes, courtrooms "
           "and a chess thriller fill the day.",
           font=f(REG, 16), fill=MUTED)
    d.line([(36, 136), (988, 136)], fill=AMBER, width=3)


def bar_chart(d, x, y, w):
    """Index drops as coral bars, scaled to the Nasdaq's 2.37%."""
    rows = [("NASDAQ", -2.37, "24,186.78"), ("S&P 500", -1.47, "7,297.07"),
            ("DOW", -0.77, "50,760.79"), ("PHLX SEMIS", -6.40, "9,362.48")]
    label_w, val_w = 108, 118
    bar_w = w - label_w - val_w
    for i, (name, pct, level) in enumerate(rows):
        yy = y + i * 31
        d.text((x, yy + 3), name, font=f(SEMI, 15), fill=MUTED)
        bx = x + label_w
        d.rectangle([bx, yy, bx + bar_w, yy + 20], fill=PANEL2)
        frac = min(1.0, abs(pct) / 6.40)
        d.rectangle([bx, yy, bx + int(bar_w * frac), yy + 20], fill=CORAL)
        d.text((bx + bar_w + 10, yy + 1), f"{pct:.2f}%",
               font=f(BOLD, 17), fill=CORAL)
        d.text((bx + bar_w + 10, yy + 21), level, font=f(REG, 11), fill=MUTED)
    return y + len(rows) * 31


def chip_icon(d, x, y):
    d.rounded_rectangle([x, y, x + 34, y + 34], radius=5, outline=AMBER, width=3)
    d.rectangle([x + 11, y + 11, x + 23, y + 23], fill=AMBER)
    for i in range(4):
        px = x + 5 + i * 8
        d.line([(px, y - 6), (px, y)], fill=AMBER, width=3)
        d.line([(px, y + 34), (px, y + 40)], fill=AMBER, width=3)
        py = y + 5 + i * 8
        d.line([(x - 6, py), (x, py)], fill=AMBER, width=3)
        d.line([(x + 34, py), (x + 40, py)], fill=AMBER, width=3)


def lead(d):
    box = (36, 150, 596, 490)
    panel(d, box)
    x, y = 56, 166
    chip_icon(d, x, y + 2)
    y = kicker(d, x + 52, y + 4, "MARKETS  ·  NEW YORK", AMBER)
    y = headline(d, x, y, "AI selloff deepens: Nvidia slides "
                 "as filing delay and OpenAI miss hit tech", 26, 520)
    y += 2
    y = para(d, x, y, "Nvidia fell 7.8% after a report it is delaying its "
             "quarterly filing, while OpenAI's revenue growth ran about "
             "20% below internal targets. A weak jobs report eased "
             "rate-hike fears.",
             f(REG, 15), MUTED, 520, 20)
    y += 6
    y = bar_chart(d, x, y, 520)
    d.text((x, y + 4), "NVDA -7.8%  ·  ORACLE -9.4%  ·  COREWEAVE -12.2%  ·  AMD -8.0%",
           font=f(BOLD, 16), fill=CORAL)


def shield_icon(d, x, y, color):
    d.polygon([(x, y), (x + 30, y), (x + 30, y + 18), (x + 15, y + 32),
               (x, y + 18)], outline=color, width=3)
    d.line([(x + 15, y + 6), (x + 15, y + 24)], fill=color, width=3)


def ukraine_card(d):
    box = (612, 150, 988, 258)
    panel(d, box)
    x, y = 630, 160
    shield_icon(d, x, y + 2, SKY)
    y = kicker(d, x + 42, y + 4, "WAR  ·  KYIV", SKY)
    y = headline(d, x, y, "Ukraine hit as Russia criticizes "
                 "UK and France", 18, 340, 20)
    para(d, x, y + 1, "Russian strikes struck Ukraine while Moscow "
         "criticized London and Paris, AFP reported.",
         f(REG, 13), MUTED, 340, 16)


def star_icon(d, x, y, color):
    cx, cy, r = x + 15, y + 15, 14
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def texas_card(d):
    box = (612, 266, 988, 374)
    panel(d, box)
    x, y = 630, 276
    star_icon(d, x, y, CORAL)
    y = kicker(d, x + 42, y + 4, "UNITED STATES  ·  TEXAS", CORAL)
    y = headline(d, x, y, "Four deputies wounded, suspect dead "
                 "in Houston-area standoff", 18, 340, 20)
    para(d, x, y + 1, "The armed standoff ended with the suspect "
         "dead and four deputies wounded.",
         f(REG, 13), MUTED, 340, 16)


def columns_icon(d, x, y, color):
    d.polygon([(x, y + 10), (x + 16, y), (x + 32, y + 10)], fill=color)
    for i in range(3):
        cx = x + 3 + i * 11
        d.rectangle([cx, y + 13, cx + 5, y + 28], fill=color)
    d.rectangle([x, y + 30, x + 32, y + 34], fill=color)


def kennedy_card(d):
    box = (612, 382, 988, 490)
    panel(d, box)
    x, y = 630, 392
    columns_icon(d, x, y, AMBER)
    y = kicker(d, x + 42, y + 4, "COURTS  ·  WASHINGTON", AMBER)
    y = headline(d, x, y, "Judge lets Trump close Kennedy Center, "
                 "but not demolish it yet", 18, 340, 20)
    para(d, x, y + 1, "The ruling allows closure of the arts venue "
         "while barring immediate demolition.",
         f(REG, 13), MUTED, 340, 16)


def plane_icon(d, x, y, color):
    d.polygon([(x, y + 16), (x + 30, y + 4), (x + 24, y + 16),
               (x + 30, y + 28)], fill=color)
    d.polygon([(x + 8, y + 16), (x + 2, y + 26), (x + 12, y + 20)], fill=color)


def hasina_card(d):
    box = (36, 502, 345, 664)
    panel(d, box)
    x, y = 54, 514
    plane_icon(d, x, y, TEAL)
    y = kicker(d, x + 42, y + 4, "ASIA  ·  DHAKA", TEAL)
    y = headline(d, x, y, "Hasina vows return as Bangladesh PM "
                 "warns of 'sinister force'", 18, 273, 21)
    para(d, x, y + 2, "Ex-PM Sheikh Hasina said she will return "
         "home in early December amid turmoil in Dhaka.",
         f(REG, 13), MUTED, 273, 16)


def scales_icon(d, x, y, color):
    d.line([(x + 16, y), (x + 16, y + 26)], fill=color, width=3)
    d.line([(x + 2, y + 6), (x + 30, y + 6)], fill=color, width=3)
    d.polygon([(x + 2, y + 6), (x - 3, y + 16), (x + 7, y + 16)], fill=color)
    d.polygon([(x + 30, y + 6), (x + 25, y + 16), (x + 35, y + 16)], fill=color)
    d.line([(x + 8, y + 32), (x + 24, y + 32)], fill=color, width=3)


def wong_card(d):
    box = (357, 502, 666, 664)
    panel(d, box)
    x, y = 375, 514
    scales_icon(d, x, y, SKY)
    y = kicker(d, x + 42, y + 4, "ASIA  ·  HONG KONG", SKY)
    y = headline(d, x, y, "Joshua Wong appeals 10-year "
                 "prison sentence", 18, 273, 21)
    para(d, x, y + 2, "The pro-democracy activist filed an appeal "
         "against his decade-long sentence in the closely "
         "watched case.", f(REG, 13), MUTED, 273, 16)


def rings_icon(d, x, y, color):
    d.ellipse([x, y + 4, x + 20, y + 24], outline=color, width=3)
    d.ellipse([x + 13, y + 4, x + 33, y + 24], outline=color, width=3)


def japan_card(d):
    box = (678, 502, 988, 664)
    panel(d, box)
    x, y = 696, 514
    rings_icon(d, x, y, GREEN)
    y = kicker(d, x + 42, y + 4, "ASIA  ·  TOKYO", GREEN)
    y = headline(d, x, y, "Japan court recognizes overseas "
                 "same-sex marriage", 18, 274, 21)
    para(d, x, y + 2, "The ruling marks a milestone for LGBTQ "
         "rights in Japan, where same-sex marriage is not "
         "legal nationwide.", f(REG, 13), MUTED, 274, 16)


def gavel_icon(d, x, y, color):
    d.rectangle([x + 4, y + 2, x + 26, y + 9], fill=color)
    d.line([(x + 15, y + 9), (x + 26, y + 24)], fill=color, width=4)
    d.line([(x + 2, y + 30), (x + 30, y + 30)], fill=color, width=3)


def abby_card(d):
    box = (36, 676, 345, 838)
    panel(d, box)
    x, y = 54, 688
    gavel_icon(d, x, y, CORAL)
    y = kicker(d, x + 42, y + 4, "COURTS  ·  HONG KONG", CORAL)
    y = headline(d, x, y, "Abby Choi's ex-husband and in-laws "
                 "guilty of her murder", 18, 273, 21)
    para(d, x, y + 2, "A Hong Kong court convicted the socialite's "
         "former husband and his parents in the 2023 killing "
         "that shocked the city.", f(REG, 13), MUTED, 273, 16)


def virus_icon(d, x, y, color):
    import math
    cx, cy = x + 16, y + 16
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color)
    for i in range(8):
        ang = i * math.pi / 4
        x2 = cx + 15 * math.cos(ang)
        y2 = cy + 15 * math.sin(ang)
        d.line([(cx, cy), (x2, y2)], fill=color, width=3)
        d.ellipse([x2 - 2, y2 - 2, x2 + 2, y2 + 2], fill=color)


def flu_card(d):
    box = (357, 676, 666, 838)
    panel(d, box)
    x, y = 375, 688
    virus_icon(d, x, y, AMBER)
    y = kicker(d, x + 42, y + 4, "HEALTH  ·  UNITED STATES", AMBER)
    y = headline(d, x, y, "Flu surges across the US, fueled by "
                 "shopping and holiday gatherings", 18, 273, 21)
    para(d, x, y + 2, "Health officials warn infections are climbing "
         "fast as Americans travel, shop and gather for the "
         "holidays.", f(REG, 13), MUTED, 273, 16)


def doc_icon(d, x, y, color):
    d.rectangle([x + 4, y, x + 28, y + 32], outline=color, width=3)
    for i in range(3):
        yy = y + 8 + i * 7
        d.line([(x + 9, yy), (x + 23, yy)], fill=color, width=2)


def senate_card(d):
    box = (678, 676, 988, 838)
    panel(d, box)
    x, y = 696, 688
    doc_icon(d, x, y, SKY)
    y = kicker(d, x + 42, y + 4, "POLITICS  ·  WASHINGTON", SKY)
    y = headline(d, x, y, "Senate passes bill letting states and "
                 "victims sue for Epstein files", 18, 274, 21)
    para(d, x, y + 2, "The measure now heads to President Trump, "
         "keeping pressure on the long-running disclosure "
         "fight.", f(REG, 13), MUTED, 274, 16)


def ticker(d):
    box = (36, 846, 988, 988)
    panel(d, box, fill=PANEL2)
    x, y = 56, 860
    d.text((x, y), "THE DAY IN NUMBERS", font=f(SEMI, 15), fill=AMBER)
    cols = [
        ("5.5 - 3.5", "CHESS: SINDAROV LEADS", TEAL),
        ("6.00%", "INDIA RBI +50BP", SKY),
        ("704K", "FORD RECALL: CO RISK", CORAL),
        ("-2.37%", "NASDAQ CLOSE", AMBER),
    ]
    cx = x
    for big, small, color in cols:
        stat(d, cx, y + 30, big, small, color, 32)
        cx += 236
    d.text((x, y + 112), "Game 9 in Geneva ended in a thriller draw; "
           "Gukesh has five games to save his crown.",
           font=f(REG, 13), fill=MUTED)


def main():
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(d)
    ukraine_card(d)
    texas_card(d)
    kennedy_card(d)
    hasina_card(d)
    wong_card(d)
    japan_card(d)
    abby_card(d)
    flu_card(d)
    senate_card(d)
    ticker(d)
    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
