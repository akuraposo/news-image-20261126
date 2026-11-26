#!/usr/bin/env python3
"""Draw a one-page newspaper front page summing up 26 November 2026.

Fresh design for the 26 Nov 2026 news-image bounty: masthead, a big lead
story on the Houthi strike on Saudi Arabia's Ras Tanura refinery, two
column stories (Strait of Hormuz tankers, Gaza ceasefire strain), a
Ukraine strip, and an 'Also today' footer strip. All art is drawn with
Pillow shapes; no external images, no network. Deterministic output.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 233)
INK = (17, 17, 17)
NAVY = (20, 33, 61)
RED = (179, 32, 44)
GOLD = (201, 162, 39)
GREY = (90, 90, 88)
LIGHT = (232, 226, 212)
SKY_DUSK = (58, 48, 74)
SEA = (31, 78, 121)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; return y just below it."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, xy, text, fnt):
    x, y = xy
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + 22


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_refinery(d, box):
    """Dusk refinery scene: dark towers, orange glow, grey smoke columns."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY_DUSK)
    # horizon glow
    d.rectangle([x0, y1 - 46, x1, y1], fill=(214, 116, 44))
    d.rectangle([x0, y1 - 20, x1, y1], fill=(96, 44, 34))
    # storage tanks
    for tx, tw, th in [(x0 + 14, 74, 62), (x0 + 100, 60, 46), (x0 + 168, 84, 70)]:
        d.rectangle([tx, y1 - th, tx + tw, y1], fill=(24, 24, 30))
        d.ellipse([tx, y1 - th - 12, tx + tw, y1 - th + 12], fill=(24, 24, 30))
    # distillation towers
    for tx in (x0 + 268, x0 + 300, x0 + 332):
        d.rectangle([tx, y1 - 118, tx + 16, y1], fill=(16, 16, 22))
        d.polygon([(tx, y1 - 118), (tx + 16, y1 - 118), (tx + 8, y1 - 138)], fill=(16, 16, 22))
    # flare stack with flame
    d.rectangle([x0 + 380, y1 - 150, x0 + 390, y1], fill=(16, 16, 22))
    d.polygon([(x0 + 372, y1 - 150), (x0 + 398, y1 - 150), (x0 + 385, y1 - 178)],
              fill=(255, 176, 32))
    # smoke plumes: stacked grey circles drifting up
    for cx, cy, r in [(x0 + 120, y0 + 58, 30), (x0 + 150, y0 + 34, 38),
                      (x0 + 196, y0 + 16, 30), (x0 + 300, y0 + 46, 26),
                      (x0 + 330, y0 + 22, 32)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 116))
    d.rectangle(box, outline=INK, width=2)


def draw_tanker(d, box):
    """Tanker at sea with a mine-blast splash beside the bow."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 228, 238))
    d.rectangle([x0, y0 + 96, x1, y1], fill=SEA)
    # hull
    d.polygon([(x0 + 10, y0 + 78), (x0 + 268, y0 + 78), (x0 + 244, y0 + 118),
               (x0 + 34, y0 + 118)], fill=(140, 28, 28))
    d.rectangle([x0 + 40, y0 + 46, x0 + 118, y0 + 78], fill=(240, 240, 236))
    d.rectangle([x0 + 196, y0 + 54, x0 + 220, y0 + 78], fill=(240, 240, 236))
    # blast splash at the bow
    for cx, cy, r in [(x0 + 258, y0 + 78, 16), (x0 + 270, y0 + 64, 11),
                      (x0 + 246, y0 + 64, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.polygon([(x0 + 258, y0 + 78), (x0 + 252, y0 + 52), (x0 + 266, y0 + 54)],
              fill=(255, 176, 32))
    # waves
    for wx in range(x0 + 8, x1 - 20, 30):
        d.arc([wx, y1 - 24, wx + 26, y1 - 8], 180, 360, fill=(255, 255, 255), width=3)
    d.rectangle(box, outline=INK, width=2)


def draw_city(d, box):
    """City skyline at dusk with a smoke column."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 196, 130))
    heights = [58, 88, 72, 104, 78, 96, 62]
    bx = x0 + 6
    for h in heights:
        d.rectangle([bx, y1 - h, bx + 30, y1], fill=(52, 44, 52))
        bx += 38
    for cx, cy, r in [(x0 + 210, y0 + 36, 20), (x0 + 230, y0 + 18, 24),
                      (x0 + 254, y0 + 8, 18)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 108, 106))
    d.rectangle(box, outline=INK, width=2)


def draw_flames(d, box):
    """Small flame motif on dark ground for the Ukraine strip."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(28, 26, 34))
    for fx, fh, col in [(x0 + 20, 46, (255, 176, 32)), (x0 + 52, 66, (235, 94, 40)),
                        (x0 + 88, 40, (255, 200, 90))]:
        d.polygon([(fx, y1 - 8), (fx + 14, y1 - 8), (fx + 7, y1 - fh)], fill=col)
    d.rectangle(box, outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 34  # outer margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((m, 14), "THE WORLD TODAY", font=font(SERIF_B, 62), fill=(250, 248, 240))
    d.text((m, 88), "THURSDAY, 26 NOVEMBER 2026  •  WORLD NEWS IN ONE PAGE",
           font=font(SANS_B, 17), fill=GOLD)
    d.text((W - m - 118, 92), "No. 330", font=font(SANS, 15), fill=(200, 200, 200))

    # ---- lead story: Ras Tanura ----
    y = 140
    y = kicker(d, (m, y), "MIDDLE EAST  •  OIL", font(SANS_B, 16))
    y += 2
    y = para(d, (m, y), "HOUTHIS HIT SAUDI'S\nBIGGEST REFINERY",
             font(SERIF_B, 50), 620, 52)
    y += 6
    y = para(d, (m, y),
             "Smoke over Ras Tanura as Yemen's Houthis claim a strike on the "
             "kingdom's largest refinery; oil prices jump.",
             font(SERIF, 21), 620, 27)
    y += 10
    lead_img = (m, y, m + 620, y + 160)
    draw_refinery(d, lead_img)
    y = lead_img[3] + 8
    y = para(d, (m, y),
             "Yemen's Houthis said on Wednesday they had attacked Saudi "
             "Aramco's Ras Tanura refinery, the kingdom's largest at 550,000 "
             "barrels a day, beside one of the world's biggest crude export "
             "terminals. Satellite images showed thick black smoke over the "
             "complex. The Saudi-led coalition said its air defences "
             "destroyed four drones over Ras Tanura. Crude prices rallied "
             "on fears of a supply disruption.",
             font(SANS, 16), 620, 21)
    lead_bottom = y

    # ---- right column: Hormuz + Gaza ----
    rx, rw = 700, 1024 - m - 700
    y = 140
    y = kicker(d, (rx, y), "STRAIT OF HORMUZ", font(SANS_B, 15))
    y = para(d, (rx, y), "Two tankers hit by\nnaval mines",
             font(SERIF_B, 28), rw, 33)
    y += 4
    draw_tanker(d, (rx, y, rx + rw, y + 104))
    y += 112
    y = para(d, (rx, y),
             "Two oil tankers were struck by naval mines in the Strait of "
             "Hormuz, the passage carrying a fifth of the world's seaborne oil.",
             font(SANS, 15), rw, 20)
    y += 8
    rule(d, rx, rx + rw, y, 1, GREY)
    y += 10
    y = kicker(d, (rx, y), "GAZA", font(SANS_B, 15))
    y = para(d, (rx, y), "Israel strikes Hamas\nofficial; truce strains",
             font(SERIF_B, 28), rw, 33)
    y += 4
    draw_city(d, (rx, y, rx + rw, y + 96))
    y += 104
    y = para(d, (rx, y),
             "An Israeli strike killed a Hamas official in Gaza, putting the "
             "fragile ceasefire under its heaviest strain yet.",
             font(SANS, 15), rw, 20)

    # ---- Ukraine strip ----
    y = max(lead_bottom, y) + 12
    rule(d, m, W - m, y, 2)
    y += 10
    ux = m
    draw_flames(d, (ux, y, ux + 120, y + 64))
    tx = ux + 136
    y2 = kicker(d, (tx, y), "UKRAINE  •  ENERGY WAR", font(SANS_B, 15))
    y2 = para(d, (tx, y2), "Kyiv hits Russian refineries; Putin vows retaliation",
              font(SERIF_B, 24), W - m - tx, 28)
    y2 = para(d, (tx, y2),
              "Ukrainian strikes on Russian oil refineries drew a vow of retaliation from Moscow.",
              font(SANS, 15), W - m - tx, 20)
    y = y + 64

    # ---- Also today strip ----
    y += 14
    rule(d, m, W - m, y, 2)
    y += 10
    d.text((m, y), "ALSO TODAY", font=font(SANS_B, 17), fill=RED)
    y += 28
    items = [
        ("SPACE", "Pakistan's first astronaut heads to China's Tiangong station."),
        ("INDIA", "Mumbai marks 18 years since the 26/11 attacks; Constitution Day."),
        ("EGYPT", "Cairo tanker fire kills at least 30 on a highway."),
        ("CHESS", "Gukesh draws Game 2 of the World Chess Championship."),
        ("MARKETS", "Wall Street slides as Nvidia leads an AI sell-off."),
    ]
    col_w = (W - 2 * m) // 5
    for i, (tag, txt) in enumerate(items):
        cx = m + i * col_w
        d.text((cx, y), tag, font=font(SANS_B, 14), fill=NAVY)
        para(d, (cx, y + 20), txt, font(SANS, 13), col_w - 14, 17)
        if i:
            d.line([(cx - 8, y), (cx - 8, y + 96)], fill=LIGHT, width=2)

    # ---- footer ----
    d.rectangle([0, H - 34, W, H], fill=NAVY)
    d.text((m, H - 27), "THE WORLD TODAY  •  THURSDAY 26 NOVEMBER 2026  •  ALL THE DAY'S NEWS ON ONE PAGE",
           font=font(SANS_B, 14), fill=(230, 228, 220))

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
