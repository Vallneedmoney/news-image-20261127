#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026.

Entry for make.fun bounty news-image-20261127:
"Sum up 27 November's world news in one image" ($100 USDC).

draw.py renders the page with Pillow (run where Pillow and the
DejaVu fonts are installed) and writes entry.png. The entry's
main.py only copies entry.png to the output directory, using the
Python standard library alone, so the graded run needs no
third-party packages.

Run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 draw.py
    # writes out/entry.png (1024x1024, PNG, under 1 MiB)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 33, 61)
RED = (180, 35, 24)
MUTED = (90, 90, 82)
WHITE = (255, 255, 255)
BLUE = (37, 99, 168)
TEAL = (31, 122, 109)
ORANGE = (217, 108, 0)
GOLD = (184, 134, 11)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def serif_bold(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans_bold(size):
    return load("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def wrap(d, text, font, max_w):
    """Split text into lines that fit max_w. Returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centred(d, cx, y, lines, font, fill, spacing=None):
    """Draw centred lines from y. Returns the y below the last line."""
    if spacing is None:
        spacing = int(font.size * 1.18)
    for line in lines:
        w = d.textlength(line, font=font)
        d.text((cx - w / 2, y), line, font=font, fill=fill)
        y += spacing
    return y


def left(d, x, y, lines, font, fill, spacing=None):
    if spacing is None:
        spacing = int(font.size * 1.25)
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += spacing
    return y


# ---------------------------------------------------------------- icons
def icon_podiums(d, cx, cy):
    """Two podiums with flags and a speech line between them."""
    # left flag: stars and stripes
    d.rectangle([cx - 118, cy - 66, cx - 58, cy - 26], fill=WHITE,
                outline=INK, width=2)
    for i in range(4):
        d.rectangle([cx - 118, cy - 66 + i * 10, cx - 58,
                     cy - 61 + i * 10], fill=RED)
    d.rectangle([cx - 118, cy - 66, cx - 96, cy - 46], fill=BLUE)
    # right flag: white-blue-red tricolour
    d.rectangle([cx + 58, cy - 66, cx + 118, cy - 26], fill=WHITE,
                outline=INK, width=2)
    d.rectangle([cx + 58, cy - 53, cx + 118, cy - 39], fill=BLUE)
    d.rectangle([cx + 58, cy - 39, cx + 118, cy - 26], fill=RED)
    # podiums (with flag poles joining flags to podiums)
    for x0, pole_x in ((-108, -88), (68, 88)):
        d.line([cx + pole_x, cy - 26, cx + pole_x, cy - 8], fill=INK,
               width=3)
        d.polygon([(cx + x0, cy - 8), (cx + x0 + 40, cy - 8),
                   (cx + x0 + 34, cy + 52), (cx + x0 + 6, cy + 52)],
                  fill=INK)
    # speech bubble: WITHDRAW
    d.ellipse([cx - 46, cy - 78, cx + 46, cy - 34], fill=GOLD,
              outline=INK, width=2)
    d.polygon([(cx - 8, cy - 36), (cx + 6, cy - 36), (cx - 2, cy - 20)],
              fill=GOLD, outline=INK)
    d.text((cx - 33, cy - 67), "STOP", font=sans_bold(20), fill=INK)


def icon_flame(d, cx, cy):
    """Flame over a road with smoke."""
    d.rectangle([cx - 56, cy + 22, cx + 56, cy + 30], fill=INK)
    d.line([cx - 56, cy + 26, cx + 56, cy + 26], fill=GOLD, width=2)
    d.polygon([(cx - 26, cy + 22), (cx - 8, cy - 30), (cx + 2, cy - 4),
               (cx + 14, cy - 26), (cx + 28, cy + 22)], fill=ORANGE)
    d.polygon([(cx - 12, cy + 22), (cx - 2, cy - 10), (cx + 14, cy + 22)],
              fill=GOLD)
    for (dx, dy) in ((-44, -18), (44, -24), (30, -34)):
        d.ellipse([cx + dx - 7, cy + dy - 7, cx + dx + 7, cy + dy + 7],
                  fill=MUTED)


def icon_tariff(d, cx, cy):
    """Bar chart with a rising arrow."""
    base = cy + 26
    d.line([cx - 52, base, cx + 52, base], fill=INK, width=3)
    for i, (hgt, col) in enumerate(((15, TEAL), (25, BLUE), (37, RED))):
        x0 = cx - 46 + i * 31
        d.rectangle([x0, base - hgt, x0 + 21, base], fill=col)
    d.line([cx - 48, cy - 20, cx + 48, cy - 26], fill=INK, width=3)
    d.polygon([(cx + 48, cy - 26), (cx + 32, cy - 28), (cx + 44, cy - 14)],
              fill=INK)


def icon_pylon(d, cx, cy):
    """Transmission tower with a lightning bolt."""
    base = cy + 30
    d.line([cx - 34, base, cx + 34, base], fill=INK, width=3)
    d.polygon([(cx - 8, cy - 34), (cx + 8, cy - 34), (cx + 20, base),
               (cx - 20, base)], fill=INK)
    d.line([cx - 26, cy - 22, cx + 26, cy - 22], fill=INK, width=3)
    d.line([cx - 18, cy - 6, cx + 18, cy - 6], fill=INK, width=3)
    d.polygon([(cx + 22, cy - 30), (cx + 6, cy + 2), (cx + 16, cy + 2),
               (cx - 2, cy + 32), (cx + 2, cy + 6), (cx - 8, cy + 6)],
              fill=GOLD)


def icon_rocket(d, cx, cy):
    """Rocket with a radiation trefoil below it."""
    d.polygon([(cx, cy - 46), (cx + 14, cy - 14), (cx + 14, cy + 22),
               (cx, cy + 32), (cx - 14, cy + 22), (cx - 14, cy - 14)],
              fill=RED)
    d.ellipse([cx - 5, cy - 8, cx + 5, cy + 2], fill=WHITE)
    d.polygon([(cx - 14, cy + 22), (cx - 26, cy + 38), (cx - 10, cy + 30)],
              fill=INK)
    d.polygon([(cx + 14, cy + 22), (cx + 26, cy + 38), (cx + 10, cy + 30)],
              fill=INK)
    d.polygon([(cx - 6, cy + 32), (cx, cy + 48), (cx + 6, cy + 32)],
              fill=ORANGE)
    # trefoil
    tx, ty = cx, cy + 62
    d.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill=GOLD)
    for ang in (90, 210, 330):
        r = math.radians(ang)
        x0 = tx + int(11 * math.cos(r))
        y0 = ty + int(11 * math.sin(r))
        d.pieslice([x0 - 9, y0 - 9, x0 + 9, y0 + 9],
                   start=ang - 55, end=ang + 55, fill=GOLD)


def icon_dove(d, cx, cy):
    """White dove with an olive branch over a cracked wall."""
    d.rectangle([cx - 56, cy + 22, cx + 56, cy + 30], fill=INK)
    d.line([cx - 40, cy + 22, cx - 28, cy + 28], fill=WHITE, width=2)
    d.line([cx - 28, cy + 28, cx - 34, cy + 22], fill=WHITE, width=2)
    # body and head
    d.ellipse([cx - 38, cy - 24, cx + 30, cy + 12], fill=WHITE,
              outline=INK, width=2)
    d.ellipse([cx + 22, cy - 36, cx + 46, cy - 14], fill=WHITE,
              outline=INK, width=2)
    d.polygon([(cx + 44, cy - 30), (cx + 58, cy - 25), (cx + 44, cy - 21)],
              fill=GOLD)
    d.ellipse([cx + 32, cy - 30, cx + 36, cy - 26], fill=INK)
    # wing
    d.arc([cx - 26, cy - 22, cx + 22, cy + 10], start=200, end=340,
          fill=INK, width=3)
    # tail feathers
    d.polygon([(cx - 38, cy - 8), (cx - 56, cy + 2), (cx - 38, cy + 6)],
              fill=WHITE, outline=INK)
    # olive branch from the beak
    d.line([cx + 56, cy - 26, cx + 72, cy - 40], fill=TEAL, width=3)
    d.ellipse([cx + 68, cy - 44, cx + 76, cy - 36], fill=TEAL)
    d.ellipse([cx + 60, cy - 40, cx + 68, cy - 32], fill=TEAL)


def icon_storm(d, cx, cy):
    """Storm cloud with rain and a lightning bolt."""
    d.ellipse([cx - 48, cy - 30, cx + 8, cy + 6], fill=MUTED)
    d.ellipse([cx - 16, cy - 40, cx + 48, cy + 6], fill=INK)
    d.ellipse([cx - 40, cy - 12, cx + 40, cy + 10], fill=INK)
    for dx in (-36, -12, 12, 36):
        d.line([cx + dx, cy + 16, cx + dx - 4, cy + 34], fill=BLUE,
               width=4)
    d.polygon([(cx + 6, cy + 2), (cx - 6, cy + 26), (cx + 2, cy + 26),
               (cx - 8, cy + 46), (cx + 14, cy + 18), (cx + 6, cy + 18)],
              fill=GOLD)


# ---------------------------------------------------------------- page
PANELS = [
    ("DISASTER", icon_flame,
     "CAIRO TANKER FIRE KILLS 31",
     "A fuel tanker overturned and burst into flames on a busy highway "
     "near Cairo, killing at least 31 people."),
    ("TRADE", icon_tariff,
     "TRUMP'S NEW TARIFFS DRAW FIRE",
     "Washington unveiled tariffs on China and the EU over 'excess "
     "capacity'; Beijing warned of retaliation."),
    ("UKRAINE", icon_pylon,
     "KYIV BRACES FOR GRID STRIKE",
     "Zelenskyy warned of a massive Russian attack on Ukraine's power "
     "grid; the U.S. approved $622M in F-16 aid."),
    ("ASIA", icon_rocket,
     "KIM VOWS NUCLEAR BUILDUP",
     "Kim Jong Un declared North Korea's nuclear armament irreversible "
     "and ordered more warheads."),
    ("GAZA", icon_dove,
     "FIVE KILLED AS GAZA TRUCE FRAYS",
     "Israeli strikes killed five Palestinians in Gaza, including a "
     "deputy education minister."),
    ("U.S.", icon_storm,
     "STORMS HIT THANKSGIVING",
     "Severe rain, wind and floods swept the U.S. on Thanksgiving Day, "
     "disrupting holiday travel."),
]

TICKER = ("ALSO TODAY:  Ebola passes 12,000 cases in Congo"
          "  •  14 dead in Indonesia mine flood"
          "  •  South Korea raises rates"
          "  •  FedEx jet off runway in Miami")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28

    # ---- header
    d.rectangle([mx, 20, W - mx, 26], fill=RED)
    centred(d, W // 2, 34, ["WORLD NEWS"], serif_bold(80), INK, spacing=92)
    centred(d, W // 2, 128, ["FRIDAY, 27 NOVEMBER 2026"],
            sans_bold(32), RED, spacing=42)
    d.line([mx, 176, W - mx, 176], fill=INK, width=2)
    centred(d, W // 2, 186,
            ["Trump to Putin: pull back  ·  tariffs, a tanker fire, a nuclear vow"],
            sans(18), MUTED, spacing=24)

    # ---- lead story
    ly0, ly1 = 212, 508
    d.rectangle([mx, ly0, W - mx, ly1], fill=WHITE, outline=INK, width=2)
    d.rectangle([mx, ly0, W - mx, ly0 + 8], fill=RED)
    tx = mx + 24
    d.text((tx, ly0 + 22), "LEAD STORY  ·  WASHINGTON",
           font=sans_bold(17), fill=RED)
    hl = wrap(d, "TRUMP TELLS PUTIN: END THE WAR ACROSS EUROPE",
              serif_bold(34), 600)
    y = left(d, tx, ly0 + 52, hl, serif_bold(34), INK, spacing=42)
    body = wrap(d,
                "President Trump told Vladimir Putin to withdraw all "
                "military aggression across Europe, in his bluntest call "
                "yet for an end to the war in Ukraine. The call came as "
                "Kyiv warned a massive Russian strike on its power grid "
                "is days away, and Europe's leaders prepared to debate "
                "Ukraine funding.",
                sans(18), 600)
    left(d, tx, y + 14, body, sans(18), INK, spacing=24)
    icon_podiums(d, 800, 368)

    # ---- six panels, 3 x 2
    pw, ph, gap = 312, 206, 16
    gy0 = 524
    for i, (tag, icon, headline_text, body_text) in enumerate(PANELS):
        col, row = i % 3, i // 3
        x0 = mx + col * (pw + gap)
        y0 = gy0 + row * (ph + gap)
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=WHITE,
                    outline=INK, width=2)
        d.text((x0 + 14, y0 + 10), tag, font=sans_bold(13), fill=RED)
        icon(d, x0 + pw // 2, y0 + 54)
        hl2 = wrap(d, headline_text, sans_bold(20), pw - 24)
        y = centred(d, x0 + pw // 2, y0 + 92, hl2,
                    sans_bold(20), INK, spacing=23)
        bl = wrap(d, body_text, sans(14), pw - 28)
        centred(d, x0 + pw // 2, y + 4, bl, sans(14), MUTED, spacing=17)

    # ---- ticker (shrink the font until it fits the page width)
    d.line([mx, 962, W - mx, 962], fill=INK, width=2)
    tick_font = sans_bold(13)
    for size in (13, 12, 11, 10):
        tick_font = sans_bold(size)
        if d.textlength(TICKER, font=tick_font) <= W - 2 * mx:
            break
    centred(d, W // 2, 970, [TICKER], tick_font, INK, spacing=20)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=False)
    return path


if __name__ == "__main__":
    print(build())
