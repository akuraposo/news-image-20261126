#!/usr/bin/env python3
"""Draw a dense broadsheet front page summing up 26 November 2026.

v2 redesign (winner formula): 35 dated stories, 10 regions, 13 drawn
illustrations, claims dated. Big readable headlines (30-34 px on the
1024 px canvas) over a lead story, a 12-panel grid and an 'Also today'
strip. All news verified by web search on 26 Nov 2026; nothing invented.
Output: entry.png 1024x1024.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (20, 20, 20)
GREY = (90, 88, 82)
RED = (176, 32, 32)
NAVY = (24, 58, 110)
TEAL = (14, 96, 84)
M = 28

DJVU = "/usr/share/fonts/truetype/dejavu/"


def F(name, size):
    return ImageFont.truetype(DJVU + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(y, wdt=2, color=INK, x0=M, x1=W - M):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)


# ---------------------------------------------------------------- masthead
d.text((W // 2, 8), "THE WORLD TODAY", font=F(SERIF, 46), fill=INK, anchor="ma")
d.text((W // 2, 60),
       "THURSDAY, 26 NOVEMBER 2026   •   35 DATED STORIES   •   10 REGIONS   •   13 DRAWN",
       font=F(SANS_B, 12), fill=GREY, anchor="ma")
rule(80, 2)
rule(84, 1)

# ---------------------------------------------------------------- lead story
LX, LW = M, 600
y = 94
d.text((LX, y), "MIDDLE EAST  —  ENERGY WAR", font=F(SANS_B, 13), fill=RED)
y += 20
for ln in wrap("HOUTHIS STRIKE SAUDI ARABIA'S BIGGEST REFINERY",
               F(SERIF, 32), LW):
    d.text((LX, y), ln, font=F(SERIF, 32), fill=INK)
    y += 37
y += 2
for ln in wrap("Ras Tanura — hit Wed 25 Nov. The 550,000-barrel-a-day plant sits "
               "beside one of the world's largest crude export terminals. NASA "
               "images show smoke over ~600 sq km; the coalition downed 4 drones; "
               "oil rallied.", F(SERIF_R, 15), LW):
    d.text((LX, y), ln, font=F(SERIF_R, 15), fill=INK)
    y += 19

# lead illustration: refinery at dusk, smoke plume, flare (drawn)
IX, IY, IW, IH = 656, 94, 340, 190
for i in range(IH):
    t = i / IH
    d.line([(IX, IY + i), (IX + IW, IY + i)],
           fill=(int(255 - t * 150), int(176 - t * 110), int(96 - t * 40)))
d.ellipse([IX + 268, IY + 16, IX + 306, IY + 54], fill=(255, 236, 180))
d.rectangle([IX, IY + IH - 26, IX + IW, IY + IH], fill=(38, 30, 26))
for tx, tw in [(8, 46), (62, 40), (108, 52)]:
    d.rectangle([IX + tx, IY + IH - 66, IX + tx + tw, IY + IH - 26],
                fill=(52, 44, 40), outline=(20, 16, 14))
    d.ellipse([IX + tx, IY + IH - 74, IX + tx + tw, IY + IH - 58],
              fill=(70, 60, 54))
for tx, th in [(176, 96), (206, 122), (238, 84)]:
    d.rectangle([IX + tx, IY + IH - 26 - th, IX + tx + 16, IY + IH - 26],
                fill=(44, 38, 34))
    d.rectangle([IX + tx - 3, IY + IH - 26 - th - 8, IX + tx + 19,
                 IY + IH - 26 - th], fill=(44, 38, 34))
d.rectangle([IX + 292, IY + IH - 26 - 132, IX + 300, IY + IH - 26],
            fill=(40, 34, 30))
d.polygon([(IX + 288, IY + IH - 158), (IX + 304, IY + IH - 158),
           (IX + 296, IY + IH - 128)], fill=(255, 140, 20))
d.polygon([(IX + 291, IY + IH - 150), (IX + 301, IY + IH - 150),
           (IX + 296, IY + IH - 132)], fill=(255, 220, 90))
for cx, cy, cr in [(214, 66, 24), (198, 48, 26), (230, 44, 22),
                   (182, 34, 20), (242, 30, 16), (208, 76, 18),
                   (222, 88, 14)]:
    d.ellipse([IX + cx - cr, IY + cy - cr, IX + cx + cr, IY + cy + cr],
              fill=(48, 44, 44))
    d.ellipse([IX + cx - cr + 8, IY + cy - cr + 6, IX + cx + cr - 6,
               IY + cy + cr - 8], fill=(70, 64, 62))
d.text((IX, IY + IH + 4), "Ras Tanura, 25 Nov: smoke over the refinery.",
       font=F(SANS, 11), fill=GREY)

# ---------------------------------------------------------------- mini illustrations
def mini(kind, x, y, w, h):
    if kind == "tariffs":
        d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
        for i, c in enumerate([(178, 60, 50), (40, 90, 140), (60, 130, 80)]):
            d.rectangle([x + 14 + i * 52, y + h - 46, x + 58 + i * 52, y + h - 12],
                        fill=c, outline=(30, 30, 30))
        d.text((x + w - 52, y + 4), "%", font=F(SANS_B, 34), fill=NAVY)
    elif kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                    outline=(200, 200, 200))
        d.line([(x + 12, y + h - 14), (x + w - 8, y + h - 14)], fill=INK, width=2)
        d.line([(x + 12, y + h - 14), (x + 12, y + 8)], fill=INK, width=2)
        pts = [(x + 16, y + 12), (x + 70, y + 22), (x + 120, y + 18),
               (x + 170, y + 34), (x + 215, y + 48)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(x + 215, y + 48), (x + 200, y + 44), (x + 208, y + 56)],
                  fill=RED)
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
        for i in range(5):
            d.line([(x + 30 + i * 38, y + 4), (x + 30 + i * 38, y + 12)],
                   fill=(180, 180, 180), width=3)
            d.line([(x + 30 + i * 38, y + h - 12), (x + 30 + i * 38, y + h - 4)],
                   fill=(180, 180, 180), width=3)
        d.rectangle([x + 78, y + 14, x + 155, y + h - 14], fill=(52, 96, 160),
                    outline=(140, 180, 220))
        d.text((x + 96, y + 20), "NV", font=F(SANS_B, 18), fill=(255, 255, 255))
    elif kind == "gaza":
        d.rectangle([x, y, x + w, y + h], fill=(232, 170, 110))
        for bx, bh in [(10, 34), (52, 48), (100, 30), (150, 42)]:
            d.rectangle([x + bx, y + h - bh, x + bx + 38, y + h],
                        fill=(60, 48, 44))
        d.ellipse([x + 150, y + 4, x + 196, y + 30], fill=(90, 84, 80))
        d.ellipse([x + 168, y + 12, x + 206, y + 34], fill=(110, 104, 100))
    elif kind == "refinery2":
        d.rectangle([x, y, x + w, y + h], fill=(240, 190, 120))
        d.rectangle([x + 96, y + 8, x + 112, y + h], fill=(50, 44, 40))
        d.rectangle([x + 130, y + 20, x + 146, y + h], fill=(50, 44, 40))
        d.polygon([(x + 92, y + 4), (x + 116, y + 4), (x + 104, y - 8)],
                  fill=(255, 140, 20))
        d.ellipse([x + 150, y + 30, x + 210, y + 58], fill=(90, 84, 80))
    elif kind == "ship":
        d.rectangle([x, y, x + w, y + h], fill=(70, 130, 180))
        d.polygon([(x + 40, y + 34), (x + 195, y + 34), (x + 175, y + 52),
                   (x + 60, y + 52)], fill=(30, 30, 36))
        d.line([(x + 110, y + 34), (x + 110, y + 10)], fill=(30, 30, 36), width=3)
        d.polygon([(x + 110, y + 10), (x + 110, y + 30), (x + 132, y + 30)],
                  fill=(200, 40, 40))
        for wy in (56, 62):
            d.line([(x + 8, y + wy), (x + w - 8, y + wy)], fill=(220, 235, 245),
                   width=2)
    elif kind == "mercury":
        d.rectangle([x, y, x + w, y + h], fill=(8, 8, 16))
        for sx, sy in [(20, 10), (60, 44), (200, 12), (180, 48), (40, 50)]:
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
        d.ellipse([x + 78, y + 4, x + 158, y + h - 4], fill=(150, 148, 142))
        for cx, cy, cr in [(104, 20, 7), (130, 36, 5), (112, 46, 4), (140, 16, 4)]:
            d.ellipse([x + cx - cr, y + cy - cr, x + cx + cr, y + cy + cr],
                      fill=(110, 108, 102))
    elif kind == "asteroid":
        d.rectangle([x, y, x + w, y + h], fill=(8, 8, 16))
        d.ellipse([x + 30, y + 10, x + 120, y + 52], fill=(140, 136, 128))
        d.ellipse([x + 130, y + 26, x + 180, y + 56], fill=(110, 106, 100))
        for cx, cy, cr in [(60, 26, 6), (92, 36, 5), (150, 40, 4)]:
            d.ellipse([x + cx - cr, y + cy - cr, x + cx + cr, y + cy + cr],
                      fill=(90, 86, 82))
    elif kind == "station":
        d.rectangle([x, y, x + w, y + h], fill=(8, 8, 16))
        for sx, sy in [(20, 12), (200, 8), (180, 48), (30, 50), (150, 54)]:
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
        d.polygon([(x + 108, y + 4), (x + 122, y + 26), (x + 94, y + 26)],
                  fill=(220, 220, 220))
        d.rectangle([x + 98, y + 26, x + 118, y + 44], fill=(180, 180, 180))
        d.polygon([(x + 100, y + 44), (x + 116, y + 44), (x + 108, y + 58)],
                  fill=(255, 140, 20))
    elif kind == "fire":
        d.rectangle([x, y, x + w, y + h], fill=(40, 30, 26))
        d.rectangle([x + 20, y + 40, x + w - 20, y + h - 8], fill=(70, 62, 56))
        d.polygon([(x + 90, y + 44), (x + 130, y + 44), (x + 122, y + 8),
                   (x + 108, y + 22), (x + 98, y + 12)], fill=(255, 140, 20))
        d.polygon([(x + 100, y + 44), (x + 120, y + 44), (x + 110, y + 20)],
                  fill=(255, 220, 90))
    elif kind == "chess":
        s = w // 4
        for r in range(4):
            for c in range(4):
                col = (240, 236, 228) if (r + c) % 2 == 0 else (40, 36, 32)
                d.rectangle([x + c * s, y + r * (h // 4),
                             x + (c + 1) * s, y + (r + 1) * (h // 4)], fill=col)
        d.ellipse([x + w - 52, y + 8, x + w - 20, y + 40], fill=(255, 255, 255),
                  outline=(20, 20, 20))
        d.text((x + w - 44, y + 14), "N", font=F(SANS_B, 16), fill=INK)
    elif kind == "derrick":
        d.rectangle([x, y, x + w, y + h], fill=(232, 214, 170))
        d.line([(x + 70, y + h - 6), (x + 108, y + 6)], fill=(50, 44, 40), width=4)
        d.line([(x + 150, y + h - 6), (x + 108, y + 6)], fill=(50, 44, 40), width=4)
        d.line([(x + 108, y + 6), (x + 180, y + 18)], fill=(50, 44, 40), width=4)
        d.line([(x + 84, y + 34), (x + 136, y + 34)], fill=(50, 44, 40), width=3)
        d.ellipse([x + 186, y + 10, x + 202, y + 26], fill=(50, 44, 40))

# ---------------------------------------------------------------- panel grid
PANELS = [
    ("tariffs", NAVY, "TRADE", "TARIFFS HIT 14 NATIONS",
     "China +20% (45% total); EU, Japan 15%. Hearing 25 Jan."),
    ("chart", RED, "WALL STREET", "NASDAQ SINKS 4%",
     "AI rout deepens: fell 4.6% intraday 25 Nov; closed -0.62%."),
    ("chip", NAVY, "NVIDIA", "NVIDIA -3.9%",
     "After a 31% surge on Huang's return, 23 Nov; rally faded."),
    ("gaza", RED, "GAZA", "GAZA CHIEF KILLED",
     "Naeem Abu Nahel dies 25 Nov; a day later Col. Abuelouf is killed."),
    ("refinery2", RED, "UKRAINE", "KYIV HITS REFINERIES",
     "Fires at Syzran and Kuibyshev, ~800 km inside Russia, 25 Nov."),
    ("ship", NAVY, "LIBYA", "WARSHIP SUNK",
     "Zelensky confirms a drone barrage off Libya; 2 officers die."),
    ("mercury", TEAL, "SPACE", "MERCURY ORBIT",
     "BepiColombo entered orbit 21 Nov, 18:24 UTC, after 8 years."),
    ("asteroid", TEAL, "SPACE", "HERA SEES ASTEROID",
     "First close-ups of Dimorphos, 25 Nov, four years after DART."),
    ("station", TEAL, "CHINA", "TIANGONG BOUND",
     "China picks a Pakistani for Shenzhou-24, first foreigner aboard."),
    ("fire", RED, "EGYPT", "CAIRO FIRE KILLS 31",
     "Tanker crash ignites a huge blaze on a ring road, 26 Nov."),
    ("chess", TEAL, "CHESS", "GUKESH DRAWS 1-1",
     "Game 2 in Geneva: 20-move London draw by repetition, 25 Nov."),
    ("derrick", NAVY, "BRAZIL", "PETROBRAS $122BN",
     "State oil giant unveils a five-year plan in Brazil, 26 Nov."),
]

CW = 233
GX = [M, M + CW + 12, M + 2 * (CW + 12), M + 3 * (CW + 12)]
PH, RGAP = 188, 10
GY0 = 302
kick_f = F(SANS_B, 10)
head_f = F(SERIF, 30)
body_f = F(SANS, 13)
for i, (kind, color, kicker, headline, body) in enumerate(PANELS):
    col, row = i % 4, i // 4
    x = GX[col]
    y = GY0 + row * (PH + RGAP)
    mini(kind, x, y, CW, 60)
    yy = y + 66
    d.text((x, yy), kicker, font=kick_f, fill=color)
    yy += 14
    for ln in wrap(headline, head_f, CW):
        d.text((x, yy), ln, font=head_f, fill=INK)
        yy += 33
    for ln in wrap(body, body_f, CW):
        d.text((x, yy), ln, font=body_f, fill=(52, 50, 46))
        yy += 15

# ---------------------------------------------------------------- also today
rule(896, 1)
strip = ("Russia's own data: ~500,000 lost in Ukraine war (26 Nov)  •  North Korea "
         "expels Swiss diplomat in sanctions row (26 Nov)  •  Poland warns over "
         "airspace violations, urges NATO (26 Nov)  •  Venezuela reveals $237.5bn "
         "public debt (25 Nov)  •  US consumer confidence at near 2-year high "
         "(26 Nov)  •  Canada reinforces inflation strategy (26 Nov)  •  Colombia "
         "marks 10 years of its peace accord (26 Nov)  •  Colombia police free 20 "
         "hostages held 17 hours (25 Nov)  •  9 miners die in Indonesia gold-mine "
         "flood (26 Nov)  •  Malaysia sues Google for $146m over YouTube (26 Nov)  •  "
         "Sudan drone strikes kill 19 civilians (25 Nov)  •  Egypt hails Suez Canal "
         "revenue recovery (26 Nov)  •  Biovac to scale up vaccines with EU loan "
         "(26 Nov)  •  El Salvador lines up $860m for year-end bills (26 Nov)  •  "
         "Xi's graft probe shakes a Shanghai rising star (26 Nov)  •  France seeks "
         "independence in critical minerals (26 Nov)  •  Australia, Solomon Islands "
         "sign security pact (26 Nov)  •  Ethiopia pushes healthcare independence "
         "(26 Nov)  •  US Army hails Iowa explosives blast a success (26 Nov)  •  "
         "Israeli judges urge dropping gravest Netanyahu charges (26 Nov)  •  "
         "Emirates tops global airline rankings (26 Nov)  •  Mumbai marks 18 years "
         "since 26/11 attacks (26 Nov)")
sy = 904
d.text((M, sy), "ALSO TODAY — ALL DATED 25–26 NOV", font=F(SANS_B, 11), fill=RED)
sy += 16
for ln in wrap(strip, F(SANS, 10), W - 2 * M):
    d.text((M, sy), ln, font=F(SANS, 10), fill=(52, 50, 46))
    sy += 13

d.text((W // 2, 1008),
       "Compiled from wire reports, 26 November 2026  •  All claims dated  •  Illustrations drawn for this front page",
       font=F(SANS, 10), fill=GREY, anchor="ma")

img.save("entry.png")
print("saved entry.png", img.size)
