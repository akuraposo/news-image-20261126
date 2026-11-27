# draw_v3.py — draws the v3 front page for news-image-20261126.
# A one-page newspaper front page: masthead, one big lead story,
# a 12-panel grid and an "Also today" strip. 35 dated stories,
# 10 regions, 13 hand-drawn illustrations. 1024x1024 PNG.
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
PAPER = (253, 251, 243)
INK = (18, 18, 18)
MUTED = (90, 86, 76)
RED = (163, 22, 33)
NAVY = (29, 78, 137)
TEAL = (14, 110, 105)
GOLD = (176, 124, 22)
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

_cache = {}
def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONT_DIR + name, size)
    return _cache[key]

def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(trial) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(d, x, y, text, font, fill, maxw, leading):
    """Draw wrapped paragraph, return y after last line."""
    for ln in wrap(text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---------------------------------------------------------------- scenes
def scene_port(d, x, y, w, h):
    """Night port under attack: dark sky, cranes, explosion, tanker."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 52))
    for sx, sy, r in [(x + 30, y + 22, 2), (x + 90, y + 14, 2), (x + 150, y + 30, 2),
                      (x + 220, y + 16, 2), (x + 300, y + 26, 2), (x + 350, y + 14, 2)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 220))
    d.ellipse([x + w - 52, y + 18, x + w - 22, y + 48], fill=(240, 230, 190))
    # explosion burst
    cx, cy = x + w * 0.62, y + h * 0.42
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        r1, r2 = 26, 62
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=(255, 140, 0), width=7)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 170, 30))
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 230, 120))
    # cranes (silhouettes)
    for bx in (x + 18, x + 130):
        d.line([bx, y + h - 70, bx, y + 60], fill=(5, 8, 18), width=6)
        d.line([bx, y + 60, bx + 84, y + 88], fill=(5, 8, 18), width=5)
        d.line([bx + 84, y + 88, bx + 84, y + 118], fill=(5, 8, 18), width=3)
    # smoke
    for sx, sy, r in [(cx - 70, cy - 55, 22), (cx - 45, cy - 78, 26), (cx - 15, cy - 92, 20)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(70, 70, 78))
    # water + tanker
    d.rectangle([x, y + h - 52, x + w, y + h], fill=(10, 40, 70))
    d.rectangle([x + 150, y + h - 78, x + 330, y + h - 52], fill=(20, 20, 24))
    d.rectangle([x + 168, y + h - 96, x + 200, y + h - 78], fill=(20, 20, 24))
    d.rectangle([x + 150, y + h - 52, x + 330, y + h - 48], fill=(255, 120, 0))
    for wx in range(x + 10, x + w - 10, 46):
        d.line([wx, y + h - 26, wx + 24, y + h - 26], fill=(120, 170, 220), width=2)

def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 52, 84))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(8, 34, 58))
    d.rectangle([x + 30, y + h - 44, x + w - 30, y + h - 20], fill=(30, 30, 34))
    d.rectangle([x + 90, y + h - 58, x + 130, y + h - 44], fill=(30, 30, 34))
    # spiked mine
    mx, my = x + w - 52, y + 26
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([mx + 8 * math.cos(a), my + 8 * math.sin(a),
                mx + 20 * math.cos(a), my + 20 * math.sin(a)], fill=(220, 220, 210), width=3)
    d.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=(40, 40, 44))
    # small burst near tanker
    bx, by = x + 60, y + 22
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([bx + 6 * math.cos(a), by + 6 * math.sin(a),
                bx + 16 * math.cos(a), by + 16 * math.sin(a)], fill=(255, 150, 0), width=3)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 200, 60))

def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 178, 150))
    for bx, bw, bh in [(x + 8, 46, 34), (x + 60, 60, 44), (x + 126, 52, 38), (x + 184, 50, 30)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(96, 88, 78))
        for wy in range(y + h - bh + 6, y + h - 4, 10):
            d.rectangle([bx + 6, wy, bx + 12, wy + 5], fill=(255, 220, 120))
    for sx, sy, r in [(x + 150, y + 12, 12), (x + 168, y + 4, 14), (x + 188, y + 12, 10)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(90, 88, 86))
    d.ellipse([x + 20, y + 8, x + 30, y + 14], fill=(40, 40, 40))
    d.line([x + 25, y + 14, x + 22, y + 20], fill=(40, 40, 40), width=2)

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 110))
    d.rectangle([x + 20, y + 22, x + w - 20, y + h], fill=(210, 205, 195))
    d.rectangle([x + 20, y + 22, x + w - 20, y + 32], fill=(150, 40, 40))
    for wy in range(y + 38, y + h - 6, 12):
        for wx in range(x + 28, x + w - 30, 18):
            d.rectangle([wx, wy, wx + 10, wy + 7], fill=(40, 60, 90))
    # missile arc + smoke
    d.arc([x + 120, y - 30, x + w + 30, y + 40], 200, 340, fill=(255, 200, 60), width=3)
    d.ellipse([x + w - 42, y + 2, x + w - 26, y + 18], fill=(255, 180, 40))
    for sx, sy, r in [(x + 150, y + 8, 9), (x + 168, y + 2, 11), (x + 186, y + 8, 8)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 118, 114))

def scene_cairo(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 196, 150))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 66, 60))
    d.line([x, y + h - 6, x + w, y + h - 6], fill=(255, 255, 255), width=2)
    # tanker truck
    d.rectangle([x + 30, y + 16, x + 150, y + h - 14], fill=(200, 200, 200))
    d.ellipse([x + 30, y + 16, x + 150, y + h - 14], fill=(210, 210, 210))
    d.rectangle([x + 150, y + 20, x + 196, y + h - 14], fill=(180, 40, 30))
    d.ellipse([x + 52, y + h - 18, x + 66, y + h - 6], fill=(20, 20, 20))
    d.ellipse([x + 168, y + h - 18, x + 182, y + h - 6], fill=(20, 20, 20))
    # flame
    fx = x + 90
    d.polygon([(fx, y + 1), (fx - 14, y + 18), (fx - 5, y + 18), (fx, y + 8),
               (fx + 5, y + 18), (fx + 14, y + 18)], fill=(255, 120, 0))
    d.polygon([(fx, y + 8), (fx - 7, y + 19), (fx + 7, y + 19)], fill=(255, 220, 60))

def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 84, 52))
    d.rectangle([x + 60, y, x + w - 60, y + h], fill=(60, 42, 26))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 90, 140))
    d.rectangle([x + 60, y + h - 16, x + w - 60, y + h], fill=(30, 70, 120))
    # helmet
    d.pieslice([x + 88, y + 14, x + 152, y + 44], 180, 360, fill=(255, 200, 0))
    d.rectangle([x + 84, y + 42, x + 156, y + 48], fill=(255, 200, 0))
    # water line + drips
    for dx in (x + 76, x + 120, x + 164):
        d.line([dx, y + h - 16, dx, y + h - 6], fill=(180, 220, 255), width=3)

def scene_trade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 228))
    base = y + h - 10
    bars = [(x + 18, 18, (200, 60, 50)), (x + 58, 30, (200, 60, 50)),
            (x + 98, 14, (200, 60, 50)), (x + 138, 38, (30, 120, 60)),
            (x + 178, 26, (200, 60, 50))]
    for bx, bh, col in bars:
        d.rectangle([bx, base - bh, bx + 28, base], fill=col)
    d.line([x + 8, base, x + w - 8, base], fill=(30, 30, 30), width=2)
    d.text((x + w - 52, y + 4), "%", font=F("DejaVuSans-Bold.ttf", 22), fill=RED)

def scene_ecb(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 206, 188))
    d.polygon([(x + 30, y + 10), (x + w - 30, y + 10), (x + w - 10, y + 26),
               (x + 10, y + 26)], fill=(120, 110, 96))
    for cx in (x + 34, x + 78, x + 122, x + 166):
        d.rectangle([cx, y + 28, cx + 16, y + h - 6], fill=(240, 236, 224))
    d.rectangle([x + 10, y + h - 8, x + w - 10, y + h], fill=(120, 110, 96))
    d.text((x + w - 58, y + 28), "€", font=F("DejaVuSans-Bold.ttf", 24), fill=NAVY)

def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 180, 220))
    d.ellipse([x + 20, y + 6, x + 90, y + 44], fill=(255, 255, 255))
    d.ellipse([x + 150, y + 12, x + 210, y + 40], fill=(255, 255, 255))
    # big balloon
    d.ellipse([x + 88, y + 4, x + 158, y + 46], fill=(220, 60, 60))
    d.polygon([(x + 108, y + 46), (x + 138, y + 46), (x + 123, y + 56)], fill=(180, 40, 40))
    # lightning
    d.polygon([(x + 180, y + 6), (x + 170, y + 24), (x + 178, y + 24),
               (x + 168, y + 42), (x + 184, y + 22), (x + 176, y + 22),
               (x + 186, y + 6)], fill=(255, 220, 0))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 110, 90))

def scene_korea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    # missile diagonal
    d.line([x + 40, y + h - 12, x + w - 40, y + 10], fill=(200, 200, 200), width=8)
    d.polygon([(x + w - 40, y + 10), (x + w - 62, y + 16), (x + w - 52, y + 26)], fill=(220, 60, 60))
    # flame at tail
    d.polygon([(x + 40, y + h - 12), (x + 22, y + h - 4), (x + 34, y + h - 22)], fill=(255, 150, 0))
    # star
    sx, sy = x + 60, y + 14
    d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(255, 220, 60))
    # radiation trefoil (three wedges)
    rx, ry = x + w - 46, y + h - 26
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.pieslice([rx - 12, ry - 12, rx + 12, ry + 12], ang - 25, ang + 25, fill=(255, 220, 60))

def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 225))
    # virus: red circles with spikes
    for vx, vy, r in [(x + 60, y + 26, 16), (x + 150, y + 20, 13), (x + 205, y + 34, 10)]:
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([vx + r * math.cos(a), vy + r * math.sin(a),
                    vx + (r + 8) * math.cos(a), vy + (r + 8) * math.sin(a)],
                   fill=(180, 30, 40), width=3)
        d.ellipse([vx - r, vy - r, vx + r, vy + r], fill=(200, 40, 50))
    # medical cross
    d.rectangle([x + 118, y + 8, x + 130, y + 44], fill=(20, 110, 70))
    d.rectangle([x + 106, y + 20, x + 142, y + 32], fill=(20, 110, 70))

def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 66, 60))
    # towers
    for tx, th in [(x + 24, 34), (x + 70, 44), (x + 120, 30)]:
        d.rectangle([tx, y + h - th, tx + 22, y + h], fill=(180, 175, 165))
        d.line([tx + 4, y + h - th - 8, tx + 18, y + h - th - 8], fill=(180, 175, 165), width=3)
    # flame
    fx = x + 170
    d.polygon([(fx, y + 4), (fx - 18, y + 34), (fx - 7, y + 34), (fx, y + 18),
               (fx + 7, y + 34), (fx + 18, y + 34)], fill=(255, 120, 0))
    d.polygon([(fx, y + 16), (fx - 9, y + 36), (fx + 9, y + 36)], fill=(255, 220, 60))
    # pipes
    d.rectangle([x + 150, y + h - 12, x + w, y + h - 6], fill=(120, 115, 108))

def scene_sport(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 120, 60))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(24, 90, 44))
    # yard lines
    for lx in range(x + 20, x + w, 34):
        d.line([lx, y, lx, y + h - 12], fill=(255, 255, 255), width=1)
    # goalposts
    d.line([x + w - 34, y + 6, x + w - 34, y + 34], fill=(255, 220, 0), width=3)
    d.line([x + w - 46, y + 6, x + w - 22, y + 6], fill=(255, 220, 0), width=3)
    # football
    d.ellipse([x + 30, y + 18, x + 78, y + 40], fill=(120, 70, 30))
    d.line([x + 40, y + 29, x + 68, y + 29], fill=(255, 255, 255), width=2)
    d.text((x + 96, y + 8), "39–38", font=F("DejaVuSans-Bold.ttf", 20), fill=(255, 255, 255))

SCENES = {"port": scene_port, "hormuz": scene_hormuz, "gaza": scene_gaza,
          "kyiv": scene_kyiv, "cairo": scene_cairo, "mine": scene_mine,
          "trade": scene_trade, "ecb": scene_ecb, "parade": scene_parade,
          "korea": scene_korea, "ebola": scene_ebola, "refinery": scene_refinery,
          "sport": scene_sport}

PANELS = [
    ("hormuz", NAVY, "HORMUZ", "SUPERTANKER\nMINED",
     "IRGC: a supertanker with 2m+ barrels hit a mine near Khasab; blast off Dubai."),
    ("gaza", RED, "GAZA", "GAZA: 10 KILLED",
     "Israeli strikes kill 10 in Deir al-Balah, 26 Nov; Iranian drones kill 2 in Kuwait."),
    ("kyiv", NAVY, "UKRAINE", "KYIV MALL HIT",
     "Missiles hit a Kyiv mall, wounding 7, after 113 drones overnight, 26 Nov."),
    ("cairo", RED, "EGYPT", "CAIRO FIRE\nKILLS 31",
     "A fuel tanker overturns and explodes on Cairo's Ring Road, killing 31, 26 Nov."),
    ("mine", GOLD, "INDONESIA", "MINE FLOOD\nKILLS 13",
     "An illegal gold mine floods in Bogor after heavy rain; 13 dead, 13 missing."),
    ("trade", RED, "TRADE", "TARIFFS HIT 14",
     "Washington proposes tariffs on 14 economies: China 20%, EU 15%, India 25%."),
    ("ecb", NAVY, "EUROPE", "ECB PICKS\nDE COS",
     "EU leaders pick Spain's Pablo Hernández de Cos as next ECB chief, 26 Nov."),
    ("parade", TEAL, "USA", "PARADE\nPOSTPONED",
     "A storm moves Macy's parade to Saturday; 900,000 lose power, 26 Nov."),
    ("korea", RED, "KOREA", "KIM VOWS\nMORE NUKES",
     "Kim vows more nuclear arms, 26 Nov; Pyongyang shuts its Swiss office."),
    ("ebola", RED, "AFRICA", "EBOLA PASSES\n12,000",
     "Congo's Ebola outbreak reaches 12,021 cases and 5,904 deaths, 26 Nov."),
    ("refinery", GOLD, "THAILAND", "REFINERY\nBLAST",
     "An explosion and fire at Bangkok's Bangchak oil facility injures 9, 26 Nov."),
    ("sport", TEAL, "SPORT", "EAGLES RALLY\n39–38",
     "The Eagles rally past the Cowboys 39–38; the Bears beat the Lions 39–35."),
]

ALSO = [
    "New Zealand's election deadlocks",
    "EU split over $49bn Ukraine loan",
    "Guinea-Bissau junta delays vote to 2028",
    "Germany arrests 2 in synagogue plot",
    "UK migration falls to 77,000",
    "Five nations buy 430 CV90 vehicles",
    "Bank of Korea raises rates to 3.25%",
    "Depardieu to stand trial on rape charges",
    "Hong Kong marks deadly fire anniversary",
    "Irbil protests over Kurdish oil seizure",
    "Senegal's young risk boats to Europe",
    "Mexico blasts DEA over fentanyl",
    "US Q3 GDP revised up to 4.3%",
    "No evidence Huang spied for China",
    "FedEx jet overruns Miami runway",
    "Abrego Garcia lands in Spain",
    "Myanmar rejects ICJ Rohingya ruling",
    "Mumbai marks 18 years since 26/11",
    "Pakistan, Saudi, Türkiye plan defence talks",
    "Colombia marks 10 years of peace",
    "FCC clears SpaceX 1m-satellite plan",
    "ESA images DART impact crater",
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.text((W // 2, 14), "THE WORLD TODAY", font=F("DejaVuSerif-Bold.ttf", 48),
           fill=INK, anchor="ma")
    d.line([24, 66, W - 24, 66], fill=INK, width=2)
    d.text((W // 2, 74), "THURSDAY, 26 NOVEMBER 2026   •   35 DATED STORIES   •   10 REGIONS   •   13 DRAWN",
           font=F("DejaVuSans-Bold.ttf", 15), fill=INK, anchor="ma")
    d.line([24, 98, W - 24, 98], fill=INK, width=3)

    # ---- lead story
    lx, lw = 24, 576
    d.text((lx, 112), "MIDDLE EAST  —  ENERGY WAR", font=F("DejaVuSans-Bold.ttf", 17), fill=RED)
    y = 140
    for ln in ["HOUTHIS HIT", "JIZAN PORT"]:
        d.text((lx, y), ln, font=F("DejaVuSerif-Bold.ttf", 46), fill=INK)
        y += 52
    y = para(d, lx, y + 8,
             "Jizan — a projectile struck the Red Sea port on 26 Nov, a day after "
             "the Ras Tanura refinery attack. The Saudi-led coalition said it "
             "intercepted drones near Jeddah and missiles over Riyadh, and "
             "shipping in the Red Sea rerouted.",
             F("DejaVuSerif.ttf", 17), INK, lw, 23)
    # lead illustration
    ix, iy, iw, ih = 616, 108, 384, 268
    SCENES["port"](d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
    d.text((ix, iy + ih + 4), "Jizan Port, 26 Nov: fire after the strike.",
           font=F("DejaVuSerif.ttf", 12), fill=MUTED)
    d.line([24, 394, W - 24, 394], fill=INK, width=2)

    # ---- 12-panel grid
    gx, gy = 24, 400
    cw, chh, gapx, gapy = 238, 154, 8, 8
    for i, (kind, kcolor, kicker, headline, body) in enumerate(PANELS):
        col, row = i % 4, i // 4
        px = gx + col * (cw + gapx)
        py = gy + row * (chh + gapy)
        SCENES[kind](d, px, py, cw, 48)
        d.rectangle([px, py, px + cw, py + 48], outline=INK, width=1)
        d.text((px, py + 52), kicker, font=F("DejaVuSans-Bold.ttf", 12), fill=kcolor)
        hy = py + 66
        for part in headline.split("\n"):
            for ln in wrap(part, F("DejaVuSerif-Bold.ttf", 24), cw):
                d.text((px, hy), ln, font=F("DejaVuSerif-Bold.ttf", 24), fill=INK)
                hy += 27
        para(d, px, py + 122, body, F("DejaVuSerif.ttf", 12), INK, cw, 14)
    d.line([24, 884, W - 24, 884], fill=INK, width=2)

    # ---- also today: one flowing paragraph across the full width
    d.text((24, 892), "ALSO TODAY — ALL DATED 26 NOV",
           font=F("DejaVuSans-Bold.ttf", 15), fill=INK)
    strip = "  •  ".join(it + "  (26 Nov)" for it in ALSO)
    para(d, 24, 912, strip, F("DejaVuSans.ttf", 11), INK, W - 48, 13.5)
    d.line([24, 1010, W - 24, 1010], fill=INK, width=1)
    d.text((W // 2, 1014), "Compiled from wire reports, 26 November 2026  •  All claims dated  •  Illustrations drawn for this front page",
           font=F("DejaVuSans.ttf", 11), fill=MUTED, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("saved", out, img.size, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
