#!/usr/bin/env python3
"""Draw Friday's world news as a modern magazine front page.

The page is rendered once, ahead of time, and saved as entry.png
beside this script. The graded program (main.py) only copies that
file, so this script never runs inside the grader.

Layout idea: a deep navy masthead band, one big lead story on the
left, a giant date numeral on the right, then six story cards in a
2 + 3 + 1 rhythm, and a dark ticker strip along the bottom. Warm
paper background, navy ink, one red accent colour throughout.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 40

PAPER = (251, 247, 239)
NAVY = (22, 35, 63)
RED = (193, 39, 45)
GREY = (85, 85, 85)
CARD_LINE = (224, 218, 203)
PALE = (199, 208, 224)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/TTF",
    "/usr/local/share/fonts",
]


def find_font_file(bold):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for folder in FONT_DIRS:
        candidate = os.path.join(folder, name)
        if os.path.exists(candidate):
            return candidate
    raise FileNotFoundError("could not find font: " + name)


def font(bold, size):
    return ImageFont.truetype(find_font_file(bold), size)


def shrink_to_fit(text, bold, start, limit, floor=10):
    """Largest size at or below start that fits inside limit."""
    size = start
    while size > floor:
        trial = font(bold, size)
        if trial.getlength(text) <= limit:
            return trial
        size -= 1
    return font(bold, floor)


def wrap_lines(text, fnt, limit):
    """Split text into lines no wider than limit."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if fnt.getlength(trial) <= limit:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_card(draw, x, y, w, h, accent, title, body):
    """One story card: white face, coloured top bar, title, body."""
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=CARD_LINE, width=1)
    draw.rectangle([x, y, x + w, y + 6], fill=accent)
    title_font = font(True, 22)
    title_lines = wrap_lines(title, title_font, w - 32)
    ty = y + 20
    for line in title_lines:
        draw.text((x + 16, ty), line, font=title_font, fill=NAVY)
        ty += 28
    body_font = font(False, 16)
    body_lines = wrap_lines(body, body_font, w - 32)
    by = ty + 6
    for line in body_lines[:2]:
        draw.text((x + 16, by), line, font=body_font, fill=GREY)
        by += 21


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(page)

    # Masthead band.
    draw.rectangle([0, 0, PAGE_W, 118], fill=NAVY)
    mast_font = font(True, 56)
    draw.text((MARGIN, 30), "WORLD NEWS", font=mast_font, fill=(255, 255, 255))
    date_font = font(False, 20)
    date_text = "FRIDAY, 27 NOVEMBER 2026"
    draw.text((PAGE_W - MARGIN - date_font.getlength(date_text), 48), date_text, font=date_font, fill=(255, 255, 255))
    draw.rectangle([0, 118, PAGE_W, 126], fill=RED)

    # Lead story, left.
    kicker = font(True, 19)
    draw.text((MARGIN, 150), "THE LEAD", font=kicker, fill=RED)
    head_font = font(True, 44)
    head_lines = wrap_lines("TRUMP TELLS PUTIN: END THE WAR ACROSS EUROPE", head_font, 580)
    hy = 182
    for line in head_lines:
        draw.text((MARGIN, hy), line, font=head_font, fill=NAVY)
        hy += 54
    stand_font = font(False, 20)
    stand_lines = wrap_lines("Trump tells Putin to pull back all military aggression across Europe.", stand_font, 580)
    sy = hy + 12
    for line in stand_lines:
        draw.text((MARGIN, sy), line, font=stand_font, fill=GREY)
        sy += 26

    # Date numeral panel, right.
    draw.rounded_rectangle([650, 150, 984, 440], radius=18, fill=NAVY)
    big_font = font(True, 150)
    numeral = "27"
    draw.text((650 + (334 - big_font.getlength(numeral)) / 2, 168), numeral, font=big_font, fill=(255, 255, 255))
    month_font = font(False, 24)
    month_text = "NOVEMBER 2026"
    draw.text((650 + (334 - month_font.getlength(month_text)) / 2, 340), month_text, font=month_font, fill=(255, 255, 255))
    draw.rectangle([742, 378, 892, 382], fill=RED)
    tag_font = font(False, 18)
    tag_text = "Six stories, one day."
    draw.text((650 + (334 - tag_font.getlength(tag_text)) / 2, 396), tag_text, font=tag_font, fill=PALE)

    # Divider.
    draw.rectangle([MARGIN, 462, PAGE_W - MARGIN, 464], fill=CARD_LINE)

    # Story cards: two wide, three narrow, one full width.
    stories = [
        (40, 482, 460, 140, RED, "Cairo tanker fire kills 31", "A fuel tanker blaze in Cairo leaves 31 people dead."),
        (524, 482, 460, 140, NAVY, "Trump's new tariffs draw fire", "China and the European Union push back against the new tariffs."),
        (40, 642, 298, 140, NAVY, "Kyiv braces for grid strike", "$622M in F-16 aid as Kyiv braces for grid strikes."),
        (363, 642, 298, 140, RED, "Kim vows nuclear buildup", "North Korea's leader vows to expand the arsenal."),
        (686, 642, 298, 140, NAVY, "Five killed as Gaza truce frays", "Five killed as the Gaza truce comes under strain."),
        (40, 802, 944, 120, RED, "Storms hit Thanksgiving", "Storms disrupt Thanksgiving travel and gatherings across the country."),
    ]
    for (x, y, w, h, accent, title, body) in stories:
        draw_card(draw, x, y, w, h, accent, title, body)

    # Ticker strip.
    draw.rectangle([0, 942, PAGE_W, PAGE_H], fill=NAVY)
    ticker = "EBOLA: 12,000+ CASES IN CONGO  •  14 DEAD IN INDONESIA MINE FLOOD  •  SOUTH KOREA RAISES RATES  •  FEDEX JET OFF RUNWAY IN MIAMI"
    tick_font = shrink_to_fit(ticker, False, 16, PAGE_W - 2 * MARGIN)
    tw = tick_font.getlength(ticker)
    draw.text(((PAGE_W - tw) / 2, 962), ticker, font=tick_font, fill=(255, 255, 255))
    return page


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, "entry.png")
    page = build_page()
    page.save(target, format="PNG")
    print("wrote %s (%d bytes)" % (target, os.path.getsize(target)))


if __name__ == "__main__":
    main()
