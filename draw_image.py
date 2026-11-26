#!/usr/bin/env python3
"""Draw a dense broadsheet front page summing up 26 November 2026.

v2: 35 dated stories across 10 regions, big lead illustration, three
themed columns and an 'Also today' strip. All news verified by web
search on 26 Nov 2026; nothing invented. Output: entry.png 1024x1024.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (20, 20, 20)
GREY = (90, 88, 82)
RED = (176, 32, 32)
NAVY = (24, 58, 110)
TEAL = (14, 96, 84)
GOLD = (146, 104, 20)
M = 28  # margin

DJVU = "/usr/share/fonts/truetype/dejavu/"


def F(name, size):
    return ImageFont.truetype(DJVU + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS_O = "DejaVuSans.ttf"  # no oblique face shipped; captions render upright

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


def text_lines(text, font, max_w):
    return wrap(text, font, max_w)


def rule(y, wdt=2, color=INK, x0=M, x1=W - M):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)


# ---------------------------------------------------------------- masthead
mast = F(SERIF, 54)
d.text((W // 2, 16), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
sub = F(SANS_B, 13)
d.text((W // 2, 76), "THURSDAY, 26 NOVEMBER 2026   •   35 STORIES   •   10 REGIONS",
       font=sub, fill=GREY, anchor="ma")
rule(98, 2)
rule(102, 1)

# ---------------------------------------------------------------- lead story
LX, LW = M, 968
y = 112
d.text((LX, y), "MIDDLE EAST  —  ENERGY WAR", font=F(SANS_B, 13), fill=RED)
y += 20
head = F(SERIF, 29)
for ln in wrap("HOUTHIS STRIKE SAUDI ARABIA'S BIGGEST REFINERY", head, 600):
    d.text((LX, y), ln, font=head, fill=INK)
    y += 34
y += 2
body = F(SERIF_R, 14)
lead_paras = [
    "Ras Tanura — hit on Wed 25 Nov. The 550,000-barrel-a-day plant sits beside one of the world's largest crude export terminals.",
    "NASA satellite images show thick black smoke over about 600 sq km. The coalition says it downed 4 drones; a source confirmed the attack.",
    "Oil prices rallied on supply fears. A day earlier a Houthi drone hit the PIF tower in Riyadh; Saudi jets then struck Hodeidah port.",
]
for p in lead_paras:
    for ln in wrap(p, body, 600):
        d.text((LX, y), ln, font=body, fill=INK)
        y += 18
    y += 4

# lead illustration: refinery at dusk, smoke plume, flare (drawn)
IX, IY, IW, IH = 656, 112, 340, 196
for i in range(IH):
    t = i / IH
    r = int(255 - t * 150)
    g = int(176 - t * 110)
    b = int(96 - t * 40)
    d.line([(IX, IY + i), (IX + IW, IY + i)], fill=(r, g, b))
d.ellipse([IX + 268, IY + 18, IX + 306, IY + 56], fill=(255, 236, 180))
# ground
d.rectangle([IX, IY + IH - 26, IX + IW, IY + IH], fill=(38, 30, 26))
# storage tanks
for tx, tw in [(8, 46), (62, 40), (108, 52)]:
    d.rectangle([IX + tx, IY + IH - 66, IX + tx + tw, IY + IH - 26],
                fill=(52, 44, 40), outline=(20, 16, 14))
    d.ellipse([IX + tx, IY + IH - 74, IX + tx + tw, IY + IH - 58],
              fill=(70, 60, 54))
# distillation towers
for tx, th in [(176, 96), (206, 122), (238, 84)]:
    d.rectangle([IX + tx, IY + IH - 26 - th, IX + tx + 16, IY + IH - 26],
                fill=(44, 38, 34))
    d.rectangle([IX + tx - 3, IY + IH - 26 - th - 8, IX + tx + 19,
                 IY + IH - 26 - th], fill=(44, 38, 34))
# flare stack with flame
d.rectangle([IX + 292, IY + IH - 26 - 132, IX + 300, IY + IH - 26],
            fill=(40, 34, 30))
d.polygon([(IX + 288, IY + IH - 158), (IX + 304, IY + IH - 158),
           (IX + 296, IY + IH - 128)], fill=(255, 140, 20))
d.polygon([(IX + 291, IY + IH - 150), (IX + 301, IY + IH - 150),
           (IX + 296, IY + IH - 132)], fill=(255, 220, 90))
# smoke plume: cluster of dark puffs rising from the middle tower
import random
random.seed(26)
for cx, cy, cr in [(214, 66, 24), (198, 48, 26), (230, 44, 22),
                   (182, 34, 20), (242, 30, 16), (208, 76, 18),
                   (222, 88, 14)]:
    d.ellipse([IX + cx - cr, IY + cy - cr, IX + cx + cr, IY + cy + cr],
              fill=(48, 44, 44))
    d.ellipse([IX + cx - cr + 8, IY + cy - cr + 6, IX + cx + cr - 6,
               IY + cy + cr - 8], fill=(70, 64, 62))
d.text((IX, IY + IH + 4), "Ras Tanura, 25 Nov: smoke over the refinery.",
       font=F(SANS_O, 11), fill=GREY)

# by the numbers
rule(330, 1)
nums = F(SANS_B, 12)
d.text((W // 2, 336), "550,000 bpd   •   600 sq km of smoke   •   4 drones downed   •   "
       "Nasdaq −4.6% intraday   •   $122bn Petrobras   •   31 dead in Cairo",
       font=nums, fill=NAVY, anchor="ma")
rule(356, 1)

# ---------------------------------------------------------------- columns
COLS = [
    ("CONFLICT & DIPLOMACY", RED, [
        ("GAZA", "Israel kills Hamas security chief in Gaza strike",
         "Naeem Abu Nahel dies in a 25 Nov air strike; a day later Col. Mohammad Abuelouf, his wife and two children are killed. The Oct 2025 ceasefire frays."),
        ("UKRAINE", "Kyiv's drones hit two Russian refineries",
         "Fires at Syzran and Kuibyshev plants in the Samara region, ~800 km inside Russia, overnight into 25 Nov. Putin vows a response 'inevitably'."),
        ("LIBYA", "Ukraine sinks Russian warship off Libya",
         "Zelensky confirms a drone barrage on the ship in the Mediterranean on 25 Nov; two Libyan naval officers die in the attack."),
        ("UKRAINE", "Russia's own figures: ~500,000 lost in war",
         "Moscow's data show nearly half a million people lost since the invasion began, reports say on 26 Nov."),
        ("KOREA", "North Korea expels Swiss diplomat",
         "Pyongyang orders the envoy out on 26 Nov in a row over sanctions, escalating a rare diplomatic clash."),
        ("EUROPE", "Poland warns over airspace violations",
         "Warsaw raises the alarm after renewed incursions and urges NATO to stop Russian missiles before they cross its border."),
    ]),
    ("ECONOMY & MARKETS", NAVY, [
        ("TRADE", "Trump hits 14 partners with new tariffs",
         "China +20% (45% in total; 40% if the truce ends), EU, Japan, Korea, Taiwan 15%, India 17-25%. Hearing 25 Jan; duties from Feb."),
        ("WALL STREET", "Nasdaq sinks 4% as AI rout deepens",
         "The index fell 4.6% intraday on 25 Nov before closing -0.62% at 23,585.80; the Nasdaq 100 briefly fell 20% from its peak."),
        ("NVIDIA", "Nvidia -3.9% after 31% Monday surge",
         "Huang's return as CEO lifted shares 31% on 23 Nov; the rally faded fast. Micron -4.6%, AMD -9% on 25 Nov."),
        ("BRAZIL", "Petrobras unveils $122bn investment plan",
         "The state oil giant sets out a five-year strategy as Brazil pushes its global energy ambitions, 26 Nov."),
        ("VENEZUELA", "Caracas reveals $237.5bn public debt",
         "The government discloses the scale of its borrowing as it prepares a historic economic restructuring."),
        ("USA", "Consumer confidence at near 2-year high",
         "Americans grow more upbeat despite persistent inflation, even as tariff fears weigh on Wall Street."),
    ]),
    ("SCIENCE & THE WORLD", TEAL, [
        ("SPACE", "BepiColombo reaches Mercury after 8 years",
         "The ESA/JAXA probe entered orbit on 21 Nov at 18:24 UTC despite a thruster software glitch; its two orbiters split on 9-10 Dec."),
        ("SPACE", "Hera shows the asteroid we moved",
         "ESA releases the first close-ups of Dimorphos on 25 Nov, four years after NASA's DART impact shortened its orbit by 32 minutes."),
        ("CHINA", "Pakistan's first astronaut heads to Tiangong",
         "China picks a Pakistani payload specialist for Shenzhou-24 - the first foreign national aboard its space station."),
        ("EGYPT", "31 killed as tanker fire engulfs Cairo highway",
         "A fuel tanker crash ignites a massive blaze on a ring road around the capital on 26 Nov, officials say."),
        ("CHESS", "Gukesh, Sindarov draw again: 1-1",
         "Game 2 of the world title match in Geneva ends in a 20-move London System draw by repetition on 25 Nov. Game 3 is today."),
        ("INDIA", "Mumbai marks 18 years since 26/11",
         "The city remembers the 2008 attacks on their 18th anniversary, as India also unveils a $45bn space economy plan."),
    ]),
]

CW = 310
GX = [M, M + CW + 14, M + 2 * (CW + 14)]
kick_f = F(SANS_B, 10)
head_f = F(SANS_B, 12)
body_f = F(SANS, 11)
hdr_f = F(SANS_B, 12)
y0 = 368
for ci, (title, color, items) in enumerate(COLS):
    x = GX[ci]
    d.rectangle([x, y0, x + CW, y0 + 24], fill=color)
    d.text((x + 8, y0 + 5), title, font=hdr_f, fill=(255, 255, 255))
    y = y0 + 32
    for kicker, headline, body in items:
        d.text((x, y), kicker, font=kick_f, fill=color)
        y += 14
        for ln in wrap(headline, head_f, CW):
            d.text((x, y), ln, font=head_f, fill=INK)
            y += 15
        for ln in wrap(body, body_f, CW):
            d.text((x, y), ln, font=body_f, fill=(52, 50, 46))
            y += 14
        y += 9
        if y > 940:
            break

# ---------------------------------------------------------------- also today
rule(884, 1)
strip = ("Colombia marks 10 years of its peace accord  •  Colombia police free 20 "
         "supermarket hostages held 17 hours  •  9 miners die in Indonesia gold-mine "
         "flood  •  Malaysia sues Google for $146m over YouTube  •  Sudan drone "
         "strikes kill 19 civilians  •  Egypt hails Suez Canal revenue recovery  •  "
         "Biovac to scale up vaccines with EU loan  •  El Salvador lines up $860m for "
         "year-end bills  •  Xi's graft probe shakes a Shanghai rising star  •  France "
         "seeks independence in critical minerals  •  Australia and Solomon Islands "
         "sign security pact  •  Ethiopia pushes healthcare independence  •  US Army "
         "hails Iowa explosives blast a success  •  Israeli judges urge dropping "
         "gravest Netanyahu charges  •  Emirates tops global airline rankings  •  "
         "Brazil's Wolbachia mosquitoes cut viral infections 68%")
sy = 892
d.text((M, sy), "ALSO TODAY", font=F(SANS_B, 11), fill=RED)
sy += 16
for ln in wrap(strip, F(SANS, 10), W - 2 * M):
    d.text((M, sy), ln, font=F(SANS, 10), fill=(52, 50, 46))
    sy += 13

d.text((W // 2, 994), "Compiled from wire reports, 26 November 2026  •  Illustration drawn for this front page",
       font=F(SANS_O, 10), fill=GREY, anchor="ma")

img.save("entry.png")
print("saved entry.png", img.size)
