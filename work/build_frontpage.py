#!/usr/bin/env python3
"""Draw the 27 November 2026 news front page (1024x1024 PNG).

A newspaper front page -- "THE WORLD IN ONE IMAGE" -- with four
illustrated stories verified against real sources on 27 Nov 2026:

  hero   Macy's Thanksgiving Day Parade postponed by a nor'easter --
         first weather postponement in its 100-year history (CNN,
         Reuters, NY Post, USA Today, 25-26 Nov 2026).
  panel  Kim Jong Un orders wider tactical nuclear deployment --
         KCNA, reported by Reuters 26 Nov 2026.
  panel  Cairo fuel-tanker fire kills 31 on the Ring Road
         (CNN / BBC, 26 Nov 2026).
  panel  Flooded illegal gold mine in Pongkor, Bogor: 13 dead,
         13 missing (BBC / CNA / Reuters, 26 Nov 2026).
  footer Gaza strikes and Katz warning; London Tube 8-day strikes;
         EU leaders haggle over the 1.7tn euro budget; US envoy says
         the biggest Russia-Ukraine prisoner swap comes "shortly".

All illustrations are flat shapes drawn with Pillow -- no photos, no
network, no randomness -- so every word is exactly legible and the
output is byte-identical on every run.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RULE = (20, 20, 20)
MUTE = (90, 86, 78)
RED = (178, 34, 34)
DARK = (28, 34, 44)
ORANGE = (214, 90, 20)
GOLD = (212, 160, 32)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, returning lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading=None):
    """Draw wrapped text, return y just below the block."""
    x, y = xy
    leading = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin

# ---------- masthead ----------
d.text((M, 18), "THE WORLD IN ONE IMAGE", font=font(SERIF, 52), fill=INK)
d.text((M, 82), "FRIDAY  ·  27 NOVEMBER 2026", font=font(SANS_B, 22), fill=RED)
d.text((1024 - M - 300, 82), "ONE DAY  ·  ONE PICTURE", font=font(SANS_B, 22), fill=MUTE)
rule(d, M, 116, W - M, 3)

# ---------- hero: the grounded parade ----------
hx0, hy0, hx1, hy1 = M, 130, W - M, 512
d.rectangle([hx0, hy0, hx1, hy1], fill=DARK)
# storm clouds
for cx, cy, r in [(140, 190, 70), (260, 165, 90), (420, 185, 80),
                  (600, 170, 95), (780, 190, 75), (900, 165, 65)]:
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(58, 66, 82))
# rain streaks
for i in range(46):
    x = hx0 + 20 + (i * 197) % (hx1 - hx0 - 40)
    y = hy0 + 60 + (i * 89) % 260
    d.line([(x, y), (x - 8, y + 26)], fill=(140, 155, 180), width=3)
# wind swirls
for wx, wy in [(180, 300), (700, 260), (880, 330)]:
    d.arc([wx - 45, wy - 25, wx + 45, wy + 25], 200, 20, fill=(180, 195, 215), width=4)
    d.arc([wx - 25, wy - 12, wx + 25, wy + 12], 200, 20, fill=(180, 195, 215), width=3)
# street + skyline
d.rectangle([hx0, 430, hx1, hy1], fill=(52, 56, 66))
for bx in range(hx0 + 30, hx1 - 40, 90):
    bh = 40 + (bx * 7) % 55
    d.rectangle([bx, 430 - bh, bx + 62, 430], fill=(38, 42, 52))
    for wy in range(430 - bh + 8, 424, 16):
        d.rectangle([bx + 8, wy, bx + 20, wy + 9], fill=(232, 196, 90))
        d.rectangle([bx + 34, wy, bx + 46, wy + 9], fill=(232, 196, 90))
# the drooping balloon: a big sagging red balloon, half-deflated,
# with panel seams, tether strings and a small basket
d.ellipse([300, 210, 724, 400], fill=(178, 34, 34))
d.ellipse([300, 210, 724, 330], fill=(205, 55, 55))
for sx in (400, 512, 624):
    d.arc([sx - 60, 215, sx + 60, 395], 300, 60, fill=(150, 25, 25), width=3)
d.polygon([(330, 390), (360, 430), (392, 388)], fill=(178, 34, 34))
d.polygon([(620, 392), (650, 430), (682, 390)], fill=(178, 34, 34))
d.text((468, 258), "100", font=font(SERIF, 72), fill=(247, 243, 234))
# headline + caption over the hero
d.rectangle([hx0, hy1 - 118, hx1, hy1], fill=(247, 243, 234))
d.text((hx0 + 16, hy1 - 112), "THE PARADE THAT WAITED 100 YEARS",
       font=font(SERIF, 34), fill=INK)
text_block(d, (hx0 + 16, hy1 - 66),
           "The 100th Macy's Thanksgiving Day Parade is postponed to Saturday by a "
           "nor'easter -- the first weather postponement in its history. Balloons "
           "grounded, gusts to 50 mph.",
           font(SANS, 19), INK, hx1 - hx0 - 32, leading=24)

# ---------- three story panels ----------
py0, py1 = 528, 884
pw = 304
gap = 20
panels = [
    # (x0, bg, accent, kicker, headline, body, art)
    (M, (24, 30, 40), (212, 160, 32), "PYONGYANG",
     "DOUBLES DOWN ON THE BOMB",
     "Kim orders tactical nuclear weapons deployed \"across "
     "multiple domains\". KCNA calls it \"now a reality\".",     "nuke"),
    (M + pw + gap, (60, 22, 12), (214, 90, 20), "CAIRO",
     "31 DEAD IN RING ROAD FIRE",
     "A fuel tanker overturns on Cairo's Ring Road and bursts "
     "into flames. 31 killed, 21 injured, 27 vehicles destroyed.",
     "fire"),
    (M + 2 * (pw + gap), (34, 44, 30), (120, 170, 90), "BOGOR, JAVA",
     "13 DEAD IN JAVA MINE FLOOD",
     "Floodwater swamps an illegal gold mine in Pongkor, Bogor. "
     "13 miners dead, 13 missing in 100-metre shafts.",
     "mine"),
]

for x0, bg, accent, kicker, headline, body, art in panels:
    x1 = x0 + pw
    d.rectangle([x0, py0, x1, py1], fill=bg)
    # --- art strip (top 150 px of panel) ---
    if art == "nuke":
        for i in range(5):
            cx = x0 + 30 + i * 52
            d.rectangle([cx, py0 + 55, cx + 30, py0 + 140], fill=(90, 100, 118))
            d.ellipse([cx - 4, py0 + 46, cx + 34, py0 + 64], fill=(140, 150, 170))
        d.polygon([(x0 + 210, py0 + 140), (x0 + 235, py0 + 60),
                   (x0 + 260, py0 + 140)], fill=(212, 160, 32))
        d.ellipse([x0 + 224, py0 + 44, x0 + 246, py0 + 66], fill=(212, 160, 32))
    elif art == "fire":
        for fx, fh in [(x0 + 40, 90), (x0 + 120, 120), (x0 + 200, 80)]:
            d.polygon([(fx - 34, py0 + 150), (fx, py0 + 150 - fh),
                       (fx + 34, py0 + 150)], fill=(214, 90, 20))
            d.polygon([(fx - 18, py0 + 150), (fx, py0 + 150 - fh + 42),
                       (fx + 18, py0 + 150)], fill=(232, 196, 90))
        d.rectangle([x0, py0 + 150, x1, py0 + 158], fill=(20, 20, 20))
        for vx in range(x0 + 20, x1 - 20, 46):
            d.rectangle([vx, py0 + 158, vx + 26, py0 + 168], fill=(70, 70, 70))
    else:  # mine
        d.rectangle([x0, py0 + 40, x1, py0 + 150], fill=(74, 58, 38))
        d.rectangle([x0 + 120, py0 + 40, x0 + 184, py0 + 150], fill=(30, 24, 16))
        d.rectangle([x0 + 120, py0 + 118, x0 + 184, py0 + 150], fill=(40, 90, 130))
        d.line([(x0 + 152, py0 + 40), (x0 + 152, py0 + 118)],
               fill=(212, 160, 32), width=4)
        d.ellipse([x0 + 142, py0 + 84, x0 + 162, py0 + 104], fill=(212, 160, 32))
        for gx in range(x0 + 12, x1 - 12, 30):
            d.polygon([(gx, py0 + 40), (gx + 12, py0 + 22), (gx + 24, py0 + 40)],
                      fill=(120, 170, 90))
    # --- text ---
    ty = py0 + 164
    d.text((x0 + 14, ty), kicker, font=font(SANS_B, 17), fill=accent)
    ty = text_block(d, (x0 + 14, ty + 28), headline,
                    font(SERIF, 24), (247, 243, 234), pw - 28, leading=28)
    text_block(d, (x0 + 14, ty + 8), body,
               font(SANS, 16), (220, 220, 214), pw - 28, leading=21)

# ---------- footer briefs ----------
rule(d, M, 900, W - M, 2)
d.text((M, 914), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
briefs = (
    "Gaza: Israeli strikes kill seven; Katz warns of an operation that could "
    "displace a million.  |  London Tube drivers begin the first of eight days "
    "of winter strikes.  |  EU leaders haggle over a 1.7 trillion euro budget "
    "and Ukraine aid.  |  US envoy: the biggest Russia-Ukraine prisoner swap "
    "of the war comes \"shortly\"."
)
text_block(d, (M, 942), briefs, font(SANS, 16), MUTE, W - 2 * M, leading=21)
rule(d, M, 1012, W - M, 2)

img.save("entry.png", format="PNG")
print("saved entry.png", img.size)
