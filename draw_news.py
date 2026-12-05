#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (entry.png).

Local-only build script: uses Pillow to render a newspaper-style
1024x1024 front page from the six stories researched for this day.
The grader never runs this file; main.py only copies entry.png.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (248, 244, 232)
INK = (24, 24, 22)
RED = (178, 34, 34)
BLUE = (31, 68, 120)
GREY = (90, 86, 78)
RULE = (60, 56, 48)
ACCENT = (196, 148, 44)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def headline(draw, x, y, text, max_w, size=27):
    f = font(SERIF_B, size)
    lines = wrap(draw, text, f, max_w)
    return draw_text_block(draw, x, y, max_w, lines, f, leading=int(size * 1.12))


def summary(draw, x, y, text, max_w, size=20):
    f = font(SANS, size)
    lines = wrap(draw, text, f, max_w)
    return draw_text_block(draw, x, y, max_w, lines, f, leading=int(size * 1.35))


# ---------------------------------------------------------------- icons

def icon_atom(draw, cx, cy, r):
    """Atom / explosion mark for the Sarov blast story."""
    import math
    for ang_deg in (0, 60, 120):
        a = math.radians(ang_deg)
        pts = []
        for t in range(0, 361, 6):
            th = math.radians(t)
            ex, ey = r * math.cos(th), (r // 2) * math.sin(th)
            rx = ex * math.cos(a) - ey * math.sin(a)
            ry = ex * math.sin(a) + ey * math.cos(a)
            pts.append((cx + rx, cy + ry))
        draw.line(pts, fill=RED if ang_deg else BLUE, width=3, joint="curve")
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=ACCENT)
    # sparks
    for dx, dy in ((-r, -r // 2), (r, -r // 2), (-r, r // 2), (r, r // 2),
                   (0, -r - 8), (0, r + 8)):
        draw.line([cx + dx * 0.7, cy + dy * 0.7, cx + dx, cy + dy],
                  fill=RED, width=4)


def icon_crowd(draw, x, y, w, h):
    """Three figures with a flag: Papua unrest."""
    for i, cx in enumerate((x + w * 0.22, x + w * 0.5, x + w * 0.78)):
        c = (BLUE, RED, (46, 110, 60))[i]
        draw.ellipse([cx - 13, y + 8, cx + 13, y + 34], fill=c)
        draw.rounded_rectangle([cx - 16, y + 38, cx + 16, y + h - 6],
                               radius=8, fill=c)
    # flag pole + flag
    draw.line([x + w - 14, y, x + w - 14, y + h - 6], fill=INK, width=4)
    draw.polygon([(x + w - 14, y), (x + w - 34, y + 12),
                  (x + w - 14, y + 24)], fill=RED)


def icon_flags(draw, x, y, w, h):
    """Two crossed flags: China and North Korea."""
    # China flag (red, yellow stars)
    draw.rectangle([x, y + 14, x + w // 2 - 4, y + h - 30], fill=(222, 41, 16))
    for sx, sy in ((x + 16, y + 26), (x + 34, y + 22), (x + 40, y + 36),
                   (x + 30, y + 44), (x + 16, y + 40)):
        draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 222, 0))
    # North Korea flag (blue-white-red-white-blue bands + star)
    fx = x + w // 2 + 4
    fw = w // 2 - 4
    draw.rectangle([fx, y + 14, fx + fw, y + h - 30], fill=(2, 74, 157))
    draw.rectangle([fx, y + 24, fx + fw, y + h - 40], fill=(255, 255, 255))
    draw.rectangle([fx, y + 30, fx + fw, y + h - 46], fill=(237, 28, 36))
    draw.ellipse([fx + fw // 2 - 14, y + h // 2 - 14,
                  fx + fw // 2 + 14, y + h // 2 + 14], fill=(255, 255, 255))
    draw.ellipse([fx + fw // 2 - 8, y + h // 2 - 8,
                  fx + fw // 2 + 8, y + h // 2 + 8], fill=(237, 28, 36))


def icon_flood(draw, x, y, w, h):
    """Rain cloud over waves and a tent: Gaza floods."""
    # cloud
    draw.ellipse([x + 10, y + 6, x + w - 10, y + 44], fill=(120, 130, 145))
    draw.ellipse([x + 26, y - 4, x + w - 26, y + 30], fill=(120, 130, 145))
    # rain
    for rx in (x + 20, x + 48, x + 76, x + 104):
        draw.line([rx, y + 48, rx - 6, y + 66], fill=BLUE, width=4)
    # waves
    for wy in (y + 76, y + 92):
        for wx in range(x, x + w - 20, 20):
            draw.arc([wx, wy, wx + 22, wy + 14], 180, 360, fill=BLUE, width=4)
    # tent
    draw.polygon([(x + w // 2 - 26, y + h - 6), (x + w // 2, y + h - 34),
                  (x + w // 2 + 26, y + h - 6)], fill=(196, 148, 44))
    draw.polygon([(x + w // 2 - 8, y + h - 6), (x + w // 2, y + h - 22),
                  (x + w // 2 + 8, y + h - 6)], fill=INK)


def icon_sun(draw, x, y, w, h):
    """Blazing sun with thermometer: record El Nino."""
    cx, cy, r = x + w // 2, y + h // 2 - 6, 26
    for i in range(12):
        import math
        a = math.radians(i * 30)
        x1, y1 = cx + int(r * 1.35 * math.cos(a)), cy + int(r * 1.35 * math.sin(a))
        x2, y2 = cx + int(r * 1.85 * math.cos(a)), cy + int(r * 1.85 * math.sin(a))
        draw.line([x1, y1, x2, y2], fill=ACCENT, width=5)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 120, 30))
    # thermometer
    tx = x + w - 26
    draw.rounded_rectangle([tx - 6, y + 16, tx + 6, y + h - 18],
                           radius=6, outline=RED, width=3)
    draw.ellipse([tx - 12, y + h - 30, tx + 12, y + h - 6], fill=RED)
    draw.line([tx, y + h - 18, tx, y + 30], fill=RED, width=5)


def icon_chart(draw, x, y, w, h):
    """Rising bars with an arrow and the rupee mark: RBI rate rise."""
    bars = [0.35, 0.55, 0.45, 0.75, 1.0]
    bw = (w - 40) // len(bars)
    base = y + h - 26
    for i, frac in enumerate(bars):
        bx = x + 20 + i * bw
        bh = int((h - 46) * frac)
        draw.rectangle([bx, base - bh, bx + bw - 8, base], fill=BLUE)
    draw.line([x + 14, base - int((h - 46) * 0.3), x + w - 10,
               base - int((h - 46) * 0.95)], fill=RED, width=5)
    draw.polygon([(x + w - 10, base - int((h - 46) * 0.95)),
                  (x + w - 26, base - int((h - 46) * 0.95) + 2),
                  (x + w - 12, base - int((h - 46) * 0.95) - 14)], fill=RED)
    f = font(SANS_B, 30)
    draw.text((x + 6, y + 2), "\u20b9", font=f, fill=INK)


# ---------------------------------------------------------------- page

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    inner = W - 2 * M

    # outer double border
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=RULE, width=1)

    # ---- masthead ----
    y = 34
    f_title = font(SERIF_B, 58)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, y), title, font=f_title, fill=INK)
    y += 76
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 10
    f_date = font(SANS_B, 23)
    date = "SATURDAY  \u00b7  5 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, y), date, font=f_date, fill=RED)
    y += 34
    f_sub = font(SANS, 19)
    sub = "Six stories from around the globe \u2014 one day, one page"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, y), sub, font=f_sub, fill=GREY)
    y += 32
    d.line([M, y, W - M, y], fill=RULE, width=3)
    d.line([M, y + 5, W - M, y + 5], fill=RULE, width=1)
    y += 18

    # ---- lead story: Sarov ----
    lead_top = y
    lx, lw = M, inner
    icon_box = (W - M - 210, lead_top + 6, 210, 196)
    icon_atom(d, icon_box[0] + 105, icon_box[1] + 96, 58)
    d.rectangle([icon_box[0] - 6, icon_box[1] - 6,
                 icon_box[0] + icon_box[2] + 6, icon_box[1] + icon_box[3] + 6],
                outline=RULE, width=1)
    tx = lx
    ty = kicker(d, tx, lead_top, "RUSSIA  \u00b7  LEAD STORY")
    ty = headline(d, tx, ty, "Blast kills five at Russia's top nuclear research centre",
                  lw - 240, size=37)
    ty += 6
    summary(d, tx, ty,
            "An explosion at the Sarov nuclear research centre, Russia's "
            "largest, killed five people. Officials said there was no "
            "radiation risk to the surrounding area.",
            lw - 240, size=21)
    y = lead_top + 210
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 16

    # ---- grid: 2 columns x 2 rows ----
    col_w = (inner - 24) // 2
    row_h = 190
    stories = [
        ("INDONESIA", "62 killed as Papua unrest flares",
         "At least 62 people were killed in riots over self-rule in Papua, "
         "Indonesian police said, in the region's deadliest unrest in years.",
         icon_crowd),
        ("NORTH KOREA \u00b7 CHINA", "Kim ends first state visit to China",
         "Kim Jong Un returned home after his first state visit to China, "
         "where he met President Xi Jinping and pledged closer ties.",
         icon_flags),
        ("GAZA", "Floods swamp Gaza displacement camps",
         "Heavy winter rain flooded camps for displaced families in Gaza. "
         "The UN raised the alarm after a child's death in the floods.",
         icon_flood),
        ("CLIMATE", "Record El Ni\u00f1o to last into 2027",
         "The WMO warned the strongest El Ni\u00f1o on record will persist "
         "into 2027, prolonging extreme-weather risk.",
         icon_sun),
    ]
    for idx, (kick, head, summ, icon) in enumerate(stories):
        col = idx % 2
        row = idx // 2
        bx = M + col * (col_w + 24)
        by = y + row * (row_h + 14)
        if col == 1:
            d.line([bx - 13, by, bx - 13, by + row_h - 8], fill=(200, 194, 178),
                   width=1)
        iy, ih = by + 6, 108
        iw = 128
        icon(d, bx, iy, iw, ih)
        tx2 = bx + iw + 12
        tw2 = col_w - iw - 12
        ty2 = kicker(d, tx2, by + 2, kick)
        ty2 = headline(d, tx2, ty2, head, tw2, size=24)
        summary(d, tx2, ty2 + 4, summ, tw2, size=18)
    y += 2 * row_h + 14
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 14

    # ---- bottom band: RBI ----
    icon_chart(d, M, y, 128, 96)
    tx3 = M + 140
    ty3 = kicker(d, tx3, y + 2, "INDIA  \u00b7  ECONOMY")
    ty3 = headline(d, tx3, ty3, "India's central bank lifts its key rate to 6%",
                   inner - 140, size=26)
    summary(d, tx3, ty3 + 4,
            "The Reserve Bank of India raised its repo rate by 50 basis points "
            "to 6% in a bid to tame inflation.",
            inner - 140, size=18)
    y += 116
    d.line([M, y, W - M, y], fill=RULE, width=3)
    d.line([M, y + 5, W - M, y + 5], fill=RULE, width=1)

    # ---- footer ----
    y += 12
    f_foot = font(SANS, 16)
    foot = ("Sources: Associated Press \u00b7 Reuters \u00b7 Agence France-Presse "
            "\u00b7 Al Jazeera \u00b7 The Hindu \u00b7 JagranJosh  |  5 December 2026")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, y), foot, font=f_foot, fill=GREY)

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
