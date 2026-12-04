#!/usr/bin/env python3
"""Render the 4 December 2026 front page for make.fun news-image-20261204.

Draws a 1024x1024 newspaper-style summary, "THE WORLD TODAY", with five
numbered stories, a stat chip on each kicker line, and a dated footer.
Output: assets/entry.png next to the repository root.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 48
TEXT_LEFT = 124
TEXT_W = 852

PAPER = (249, 245, 237)
INK = (24, 24, 24)
ACCENT = (164, 28, 28)
BADGE_NAVY = (28, 54, 92)
FOOTER_GREY = (112, 105, 94)
HAIRLINE = (181, 172, 155)
WHITE = (255, 255, 255)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

ROW_TOP = 204
ROW_H = 140
ROW_GAP = 8
FOOTER_RULE_Y = 952

MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "FRIDAY  \u00b7  4 DECEMBER 2026"
STRAP = "GENEVA  \u00b7  KYIV  \u00b7  WASHINGTON  \u00b7  NEW DELHI  \u00b7  GAZA"
FOOTER_LINE = (
    "THE WORLD TODAY  \u00b7  FRIDAY, 4 DECEMBER 2026"
    "  \u00b7  FIVE STORIES FROM AROUND THE GLOBE"
)

STORIES = [
    {
        "bar": (190, 70, 20),
        "kicker": "GENEVA  \u00b7  CLIMATE",
        "stat": "+3.7\u00b0C",
        "headline": "Strongest El Ni\u00f1o on record, UN warns",
        "summary": (
            "The WMO says the record-breaking El Ni\u00f1o peaks in "
            "December\u2013January and will likely persist into 2027, "
            "fuelling extreme heat, floods and droughts."
        ),
    },
    {
        "bar": (164, 28, 28),
        "kicker": "KYIV  \u00b7  WAR",
        "stat": "13 DEAD",
        "headline": "Kyiv mourns after third day of strikes",
        "summary": (
            "Ukraine's capital holds a day of mourning on Friday after "
            "Russian daylight strikes killed 13 people in Kyiv over two "
            "days, four of them at a shopping mall."
        ),
    },
    {
        "bar": (28, 54, 92),
        "kicker": "WASHINGTON  \u00b7  TECHNOLOGY",
        "stat": "3 HOURS",
        "headline": "Senators grill Nvidia chief over China chips",
        "summary": (
            "Jensen Huang admits under oath that Nvidia chips were "
            "smuggled into China, as senators from both parties accuse "
            "him of endangering national security."
        ),
    },
    {
        "bar": (176, 124, 22),
        "kicker": "NEW DELHI  \u00b7  POLITICS",
        "stat": "33%",
        "headline": "India backs one-third seats for women",
        "summary": (
            "Parliament passes bills reserving a third of seats for "
            "women from 2029 and expanding the Lok Sabha to 850; half "
            "of India's states must still ratify."
        ),
    },
    {
        "bar": (30, 120, 80),
        "kicker": "GAZA  \u00b7  HUMANITARIAN",
        "stat": "1.4M",
        "headline": "80 UK MPs demand urgent Gaza aid",
        "summary": (
            "Lawmakers urge Britain to get aid into flooded Gaza, "
            "where 1.4 million people live in tents, and to sanction "
            "officials blocking deliveries."
        ),
    },
]


def load_font(path, size):
    return ImageFont.truetype(path, size)


def text_width(draw, text, font):
    left, _top, right, _bottom = draw.textbbox((0, 0), text, font=font)
    return right - left


def fit_headline(draw, text):
    """Pick the largest bold size from 30 down to 22 that fits one line."""
    for size in range(30, 21, -1):
        font = load_font(SERIF_BOLD, size)
        if text_width(draw, text, font) <= TEXT_W:
            return font
    return load_font(SERIF_BOLD, 22)


def wrap_summary(draw, text, font, max_lines=2):
    """Greedy word wrap to TEXT_W, ellipsising anything past max_lines."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if text_width(draw, trial, font) <= TEXT_W:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
            if len(lines) >= max_lines:
                break
    if len(lines) < max_lines and current:
        lines.append(current)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
    # If words remain unplaced, mark the last line with an ellipsis.
    placed = " ".join(lines).split()
    if len(placed) < len(words):
        last = lines[-1] if lines else ""
        while last and text_width(draw, last + "\u2026", font) > TEXT_W:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "\u2026"
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, PAGE_W, 10], fill=ACCENT)
    mast_font = load_font(SERIF_BOLD, 64)
    draw.text((PAGE_W // 2, 40), MASTHEAD, font=mast_font, fill=INK, anchor="ma")
    date_font = load_font(SANS_BOLD, 26)
    draw.text((PAGE_W // 2, 122), DATE_LINE, font=date_font, fill=ACCENT, anchor="ma")
    strap_font = load_font(SANS, 17)
    draw.text((PAGE_W // 2, 156), STRAP, font=strap_font, fill=FOOTER_GREY, anchor="ma")
    draw.rectangle([MARGIN, 186, PAGE_W - MARGIN, 189], fill=INK)
    draw.rectangle([MARGIN, 192, PAGE_W - MARGIN, 193], fill=INK)


def draw_story(draw, index, story, top):
    bar_colour = story["bar"]
    draw.rectangle([MARGIN, top + 4, MARGIN + 8, top + ROW_H - 4], fill=bar_colour)

    badge_cx, badge_cy, badge_r = 88, top + 36, 27
    draw.ellipse(
        [badge_cx - badge_r, badge_cy - badge_r, badge_cx + badge_r, badge_cy + badge_r],
        fill=BADGE_NAVY,
    )
    number_font = load_font(SERIF_BOLD, 28)
    draw.text(
        (badge_cx, badge_cy), str(index), font=number_font, fill=WHITE, anchor="mm"
    )

    kicker_font = load_font(SANS_BOLD, 19)
    draw.text((TEXT_LEFT, top + 2), story["kicker"], font=kicker_font, fill=ACCENT)

    stat_font = load_font(SANS_BOLD, 26)
    draw.text(
        (PAGE_W - MARGIN, top + 2),
        story["stat"],
        font=stat_font,
        fill=bar_colour,
        anchor="ra",
    )

    headline_font = fit_headline(draw, story["headline"])
    draw.text(
        (TEXT_LEFT, top + 30), story["headline"], font=headline_font, fill=INK
    )

    summary_font = load_font(SANS, 21)
    lines = wrap_summary(draw, story["summary"], summary_font)
    for offset, line in enumerate(lines):
        draw.text((TEXT_LEFT, top + 74 + offset * 28), line, font=summary_font, fill=INK)


def draw_footer(draw):
    draw.rectangle([MARGIN, FOOTER_RULE_Y, PAGE_W - MARGIN, FOOTER_RULE_Y + 2], fill=INK)
    footer_font = load_font(SANS, 19)
    draw.text(
        (PAGE_W // 2, 964), FOOTER_LINE, font=footer_font, fill=FOOTER_GREY, anchor="ma"
    )


def main():
    image = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    for position, story in enumerate(STORIES):
        top = ROW_TOP + position * (ROW_H + ROW_GAP)
        draw_story(draw, position + 1, story, top)
        if position < len(STORIES) - 1:
            sep_y = top + ROW_H + ROW_GAP // 2
            draw.line([MARGIN, sep_y, PAGE_W - MARGIN, sep_y], fill=HAIRLINE, width=1)
    draw_footer(draw)

    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "assets" / "entry.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG", optimize=True)
    size = out_path.stat().st_size
    print(f"{out_path} {size} bytes")


if __name__ == "__main__":
    main()
