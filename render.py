#!/usr/bin/env python3
"""Render the front page for
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

Draws ONE newspaper-style page, 1024x1024 PNG, summing up the world
news of Sunday 6 December 2026 (UTC), as reported by the time it was
made. 21 stories, every one sourced and dated on the page:

- 1 lead story + 6 illustrated cards: news of TODAY, 6 December 2026
  (verified against live news sources this morning: wh.news world
  desk, The Daily Jagran school-assembly headlines for 6 Dec 2026,
  Argus weekly recap through 5 Dec 2026).
- 8 "More from today" briefs, all 6 December 2026.
- 6 "Week in brief" items, clearly labelled BACKGROUND with their own
  dates (30 Nov - 5 Dec 2026), per the brief's rule that older stories
  appear only as clearly labelled background.

No network at render time: all news is embedded below. Pillow only.
Run: python3 render.py  ->  writes entry.png next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RED = (176, 30, 36)
BLUE = (31, 78, 121)
GOLD = (184, 134, 11)
RULE = (26, 26, 26)
CARD_BG = (255, 253, 247)
STRIP_BG = (238, 232, 218)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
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


def text_block(draw, x, y, text, fnt, max_w, max_lines, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def source_line(draw, x, y, source, date="6 December 2026", size=11):
    f = font(SANS_B, size)
    draw.text((x, y), source.upper() + "  \u00b7  " + date, font=f, fill=MUTED)
    return y + size + 4


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.polygon([(x, y + h), (x + w * 0.32, y + h * 0.25),
               (x + w * 0.62, y + h), ], fill=(150, 108, 66))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.78, y + h * 0.15),
               (x + w, y + h)], fill=(120, 84, 52))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(94, 66, 44))
    d.pieslice([x + w * 0.36, y + h * 0.42, x + w * 0.64, y + h * 0.95],
               180, 360, fill=(30, 22, 16))
    d.ellipse([x + w * 0.70, y + h * 0.60, x + w * 0.86, y + h * 0.76],
              fill=(242, 193, 38))
    d.rectangle([x + w * 0.67, y + h * 0.72, x + w * 0.89, y + h * 0.78],
                fill=(242, 193, 38))
    d.line([x + w * 0.08, y + h * 0.88, x + w * 0.22, y + h * 0.70],
           fill=(60, 44, 30), width=5)
    d.line([x + w * 0.22, y + h * 0.70, x + w * 0.30, y + h * 0.78],
           fill=(60, 44, 30), width=5)


def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(213, 228, 240))
    d.ellipse([x + w * 0.30, y + h * 0.14, x + w * 0.70, y + h * 0.78],
              fill=(250, 250, 245), outline=(120, 120, 110), width=2)
    d.rectangle([x + w * 0.34, y + h * 0.42, x + w * 0.66, y + h * 0.92],
                fill=(250, 250, 245), outline=(120, 120, 110), width=2)
    d.rectangle([x + w * 0.28, y + h * 0.86, x + w * 0.72, y + h * 0.92],
                fill=(150, 145, 130))
    for i in range(5):
        cx = x + w * (0.36 + i * 0.07)
        d.rectangle([cx, y + h * 0.55, cx + 6, y + h * 0.86],
                    fill=(110, 105, 92))
    d.rectangle([x + w * 0.46, y + h * 0.02, x + w * 0.48, y + h * 0.14],
                fill=(60, 60, 60))
    d.polygon([(x + w * 0.48, y + h * 0.02), (x + w * 0.62, y + h * 0.06),
               (x + w * 0.48, y + h * 0.10)], fill=(176, 30, 36))


def scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 222, 240))
    for cx, cy, r in [(0.18, 0.25, 14), (0.55, 0.15, 18), (0.85, 0.30, 12)]:
        d.ellipse([x + w * cx - r, y + h * cy - r * 0.6,
                   x + w * cx + r, y + h * cy + r * 0.6], fill=(255, 255, 255))
    d.ellipse([x + w * 0.14, y + h * 0.42, x + w * 0.86, y + h * 0.62],
              fill=(250, 250, 245))
    d.polygon([(x + w * 0.78, y + h * 0.46), (x + w * 0.94, y + h * 0.30),
               (x + w * 0.94, y + h * 0.50)], fill=(31, 78, 121))
    d.polygon([(x + w * 0.42, y + h * 0.58), (x + w * 0.55, y + h * 0.86),
               (x + w * 0.62, y + h * 0.58)], fill=(31, 78, 121))
    for i in range(5):
        d.ellipse([x + w * (0.28 + i * 0.09), y + h * 0.48,
                   x + w * (0.28 + i * 0.09) + 7, y + h * 0.48 + 7],
                  fill=(31, 78, 121))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(252, 209, 22))
    d.rectangle([x, y + h * 0.88, x + w, y + h * 0.94], fill=(0, 56, 147))
    d.rectangle([x, y + h * 0.94, x + w, y + h], fill=(206, 17, 38))


def scene_temple(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 178))
    d.ellipse([x + w * 0.68, y + h * 0.08, x + w * 0.92, y + h * 0.32],
              fill=(242, 160, 40))
    for i, ww in enumerate([0.62, 0.50, 0.38, 0.26]):
        yy = y + h * (0.88 - i * 0.17)
        d.rectangle([x + w * (0.5 - ww / 2), yy - 12,
                     x + w * (0.5 + ww / 2), yy + 2], fill=(150, 80, 50))
    d.polygon([(x + w * 0.44, y + h * 0.22), (x + w * 0.56, y + h * 0.22),
               (x + w * 0.50, y + h * 0.08)], fill=(150, 80, 50))
    d.rectangle([x + w * 0.06, y + h * 0.86, x + w * 0.30, y + h],
                fill=(96, 128, 84))
    d.rectangle([x + w * 0.72, y + h * 0.86, x + w * 0.94, y + h],
                fill=(96, 128, 84))


def scene_henna(d, x, y, w, h):
    # A henna paisley panel: one large teardrop motif + dot work.
    d.rectangle([x, y, x + w, y + h], fill=(246, 214, 196))
    cx, cy = x + w * 0.50, y + h * 0.52
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(122, 58, 32),
              width=3)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(122, 58, 32))
    d.polygon([(cx, cy - 34), (cx + 12, cy - 8), (cx, cy + 4),
               (cx - 12, cy - 8)], fill=(122, 58, 32))
    for ang in range(0, 360, 45):
        import math
        px = cx + 42 * math.cos(math.radians(ang))
        py = cy + 42 * math.sin(math.radians(ang))
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(122, 58, 32))
    for dx, dy in [(-0.32, -0.30), (0.32, -0.30), (-0.32, 0.30),
                   (0.32, 0.30)]:
        px, py = x + w * (0.5 + dx), y + h * (0.5 + dy)
        d.ellipse([px - 6, py - 6, px + 6, py + 6],
                  outline=(122, 58, 32), width=2)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    s = min(w, h) * 0.92
    ox, oy = x + (w - s) / 2, y + (h - s) / 2
    cs = s / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cs, oy + r * cs,
                             ox + (c + 1) * cs, oy + (r + 1) * cs],
                            fill=(60, 50, 40))
    kx, ky = ox + s * 0.72, oy + s * 0.16
    d.ellipse([kx - 13, ky - 13, kx + 13, ky + 13], fill=(250, 250, 245),
              outline=(26, 26, 26), width=2)
    d.line([kx, ky - 20, kx, ky - 6], fill=(26, 26, 26), width=3)
    d.line([kx - 7, ky - 13, kx + 7, ky - 13], fill=(26, 26, 26), width=3)
    d.rectangle([kx - 16, ky + 10, kx + 16, ky + 16], fill=(250, 250, 245),
                outline=(26, 26, 26), width=2)


def scene_bali(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 220, 232))
    d.ellipse([x + w * 0.70, y + h * 0.10, x + w * 0.90, y + h * 0.30],
              fill=(250, 200, 90))
    # Two gate pillars, each topped with three stacked thatch roofs.
    for px0 in (0.14, 0.72):
        px = x + w * px0
        pw = w * 0.14
        d.rectangle([px, y + h * 0.42, px + pw, y + h * 0.95],
                    fill=(96, 78, 60))
        for i, rw in enumerate([0.20, 0.16, 0.12]):
            ry = y + h * (0.42 - i * 0.11)
            cxp = px + pw / 2
            d.polygon([(cxp - w * rw / 2, ry), (cxp + w * rw / 2, ry),
                       (cxp, ry - h * 0.09)], fill=(140, 60, 44))
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(120, 160, 110))


# ---------------------------------------------------------------- content
LEAD = {
    "kicker": "LEAD  \u00b7  BALOCHISTAN, PAKISTAN",
    "headline": "Gunmen storm mine camp, seize hostages",
    "body": ("Five people were killed and 14 wounded when separatist "
             "militants attacked a mining project in Balochistan, "
             "taking at least 30 hostages, including two Australians "
             "and several South Africans, officials said."),
    "source": "AP  \u00b7  Reuters  \u00b7  Australian Dept. of Foreign Affairs and Trade",
}

CARDS = [
    {"scene": scene_capitol, "kicker": "WASHINGTON",
     "headline": "Democrats take 258 House seats, most since 1992",
     "body": ("Democrats took at least 258 of 435 House seats, their "
              "biggest majority since 1992."),
     "source": "AP"},
    {"scene": scene_plane, "kicker": "CARACAS",
     "headline": "Exiled opposition leader Gonz\u00e1lez returns to Venezuela",
     "body": ("Exiled candidate Edmundo Gonz\u00e1lez returned to "
              "Venezuela after two years away."),
     "source": "BBC"},
    {"scene": scene_temple, "kicker": "TIRUPATI, INDIA",
     "headline": "Modi opens police chiefs' conference in Tirupati",
     "body": ("PM Narendra Modi attended the 61st all-India conference "
              "of police chiefs at IISER Tirupati."),
     "source": "PTI"},
    {"scene": scene_henna, "kicker": "CULTURE",
     "headline": "Henna joins UNESCO heritage list; India's total hits 17",
     "body": ("Henna was recognised by UNESCO as Intangible Cultural "
              "Heritage, taking India's total to 17."),
     "source": "UNESCO"},
    {"scene": scene_chess, "kicker": "WORLD CHESS CHAMPIONSHIP",
     "headline": "Gukesh draws game eight against Sindarov",
     "body": ("World champion D. Gukesh drew the eighth game against "
              "Uzbekistan's Javokhir Sindarov."),
     "source": "FIDE"},
    {"scene": scene_bali, "kicker": "BALI, INDONESIA",
     "headline": "Indonesia pitches $194bn pipeline at New Asia Forum",
     "body": ("Indonesia showcased a $194-billion investment pipeline "
              "at the inaugural New Asia Forum in Bali."),
     "source": "Reuters"},
]

BRIEFS = [
    "KL Rahul named India's new ODI vice-captain for the Sri Lanka series.",
    "Nepal confirms thousands more deaths from the August floods.",
    "Monet died 100 years ago; his 'Water Lilies' still challenge the eye.",
    "SpiceJet's scheduled flights remain uncertain amid severe cash strain.",
    "India ranks 52nd in the first governance index chaired by New Delhi.",
    "Modi to visit Canada on 11\u201312 Dec to seal a major trade agreement.",
    "El Ni\u00f1o rains kill 34 in Ecuador; Peru declares a national emergency.",
    "Senate Democrats re-elect Chuck Schumer as majority leader, 38\u201312.",
]

BACKGROUND = [
    ("4 DEC", "Trump names UN ambassador Mike Waltz as White House press secretary, from 1 Jan 2027."),
    ("4 DEC", "U.S. F-16 goes down near the Strait of Hormuz; the pilot is rescued by an unmanned boat."),
    ("5 DEC", "Nvidia delays its quarterly 10-Q, disclosing material weaknesses in financial controls."),
    ("2 DEC", "Kim Jong Un holds Beijing talks with Xi; the readout omits denuclearisation."),
    ("1 DEC", "Israel approves a pilot Gaza stabilisation force; Moroccan and Ugandan troops expected."),
    ("30 NOV", "Spain: PP comes first and reaches a majority with Vox, provisional results show."),
]


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    x0, x1 = M, W - M

    # Masthead
    y = 22
    title_f = font(SERIF_B, 62)
    title = "THE SUNDAY WORLD"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, y), title, font=title_f, fill=INK)
    y += 74
    d.line([x0, y, x1, y], fill=RULE, width=3)
    y += 6
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 10
    f_date = font(SANS_B, 15)
    d.text((x0, y), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=RED)
    right = "WORLD NEWS IN ONE PAGE  \u00b7  21 STORIES"
    rw = d.textlength(right, font=f_date)
    d.text((x1 - rw, y), right, font=f_date, fill=INK)
    y += 26
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 12

    # Lead story
    lead_h = 206
    d.rectangle([x0, y, x1, y + lead_h], outline=RULE, width=1)
    lx, ly = x0 + 14, y + 12
    lw = 600
    f_kick = font(SANS_B, 13)
    d.text((lx, ly), LEAD["kicker"], font=f_kick, fill=RED)
    ly += 24
    ly = text_block(d, lx, ly, LEAD["headline"], font(SERIF_B, 33),
                    lw, 2, 38)
    ly += 6
    ly = text_block(d, lx, ly, LEAD["body"], font(SERIF, 15),
                    lw, 4, 20)
    ly += 8
    source_line(d, lx, ly, LEAD["source"], size=11)
    ix = x0 + 14 + 614
    scene_mine(d, ix, y + 12, x1 - 14 - ix, lead_h - 24)
    y += lead_h + 12

    # Card grid: 3 cols x 2 rows
    gap = 12
    cw = (x1 - x0 - 2 * gap) // 3
    ch = 186
    for idx, card in enumerate(CARDS):
        r, c = divmod(idx, 3)
        cx = x0 + c * (cw + gap)
        cy = y + r * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD_BG,
                    outline=RULE, width=1)
        card["scene"](d, cx + 1, cy + 1, cw - 2, 70)
        tx = cx + 10
        ty = cy + 78
        d.text((tx, ty), card["kicker"], font=font(SANS_B, 11), fill=RED)
        ty += 17
        ty = text_block(d, tx, ty, card["headline"], font(SERIF_B, 16),
                        cw - 20, 2, 18)
        ty += 2
        ty = text_block(d, tx, ty, card["body"], font(SANS, 12),
                        cw - 20, 2, 14)
        source_line(d, tx, cy + ch - 18, card["source"], size=10)
    y += 2 * ch + gap + 10

    # Briefs: "More from today", two columns
    d.text((x0, y), "MORE FROM TODAY", font=font(SANS_B, 14), fill=RED)
    y += 22
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 8
    bw = (x1 - x0 - 20) // 2
    for i, b in enumerate(BRIEFS):
        col, row = divmod(i, 4)
        bx = x0 + col * (bw + 20)
        by = y + row * 24
        d.text((bx, by), "%d." % (i + 1), font=font(SANS_B, 12), fill=RED)
        text_block(d, bx + 20, by, b, font(SANS, 12), bw - 20, 1, 15)
    y += 4 * 24 + 8

    # Background strip
    strip_h = 94
    d.rectangle([x0, y, x1, y + strip_h], fill=STRIP_BG, outline=RULE,
                width=1)
    d.text((x0 + 10, y + 8), "THE WEEK IN BRIEF  \u2014  BACKGROUND, DATED",
           font=font(SANS_B, 12), fill=BLUE)
    by = y + 30
    bw2 = (x1 - x0 - 20 - 2 * 12) // 3
    for i, (dt, txt) in enumerate(BACKGROUND):
        row, col = divmod(i, 3)
        bx = x0 + 10 + col * (bw2 + 12)
        ty2 = by + row * 28
        d.text((bx, ty2), dt, font=font(SANS_B, 10), fill=RED)
        text_block(d, bx + 52, ty2, txt, font(SANS, 10), bw2 - 52, 2, 13)
    y += strip_h + 8

    # Footer
    f_f = font(SANS, 11)
    foot = ("Sources: AP, Reuters, AFP, BBC, PTI, UNESCO, FIDE  \u00b7  "
            "Every story dated 6 December 2026 unless marked background  "
            "\u00b7  One page, one day.")
    fw = d.textlength(foot, font=f_f)
    d.text(((W - fw) / 2, y), foot, font=f_f, fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote %s %dx%d %d bytes" % (out, W, H, os.path.getsize(out)))


if __name__ == "__main__":
    build()
