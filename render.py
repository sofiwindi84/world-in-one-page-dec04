#!/usr/bin/env python3
"""Draw the front page for 4 December 2026: five stories, one image.

Everything is drawn from simple shapes with PIL. No network, no clock,
no randomness, so every run writes identical bytes.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 231)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
NAVY = (22, 38, 63)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 200, 74)
RED = (178, 34, 34)
GREEN = (35, 120, 60)
BLUE = (40, 90, 160)
SKY = (203, 222, 240)
SAND = (232, 220, 190)
GREY = (120, 120, 120)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size=size)


def fit(path, text, max_width, start, draw):
    """Largest size at or below start whose width fits max_width."""
    size = start
    while size > 8:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 2
    return font(path, 8)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, outer, inner):
    pts = []
    for i in range(10):
        r = outer if i % 2 == 0 else inner
        a = math.radians(-90 + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 116], fill=NAVY)
    title = font(SERIF_BOLD, 56)
    draw.text((512, 46), "THE WORLD IN ONE PAGE", font=title,
              fill=WHITE, anchor="mm")
    date = font(SANS_BOLD, 25)
    draw.text((512, 92), "FRIDAY 4 DECEMBER 2026", font=date,
              fill=GOLD_LIGHT, anchor="mm")
    draw.rectangle([0, 116, W, 120], fill=GOLD)


def draw_vote_board(draw):
    draw.rectangle([40, 400, 430, 462], fill=NAVY)
    head = font(SANS_BOLD, 16)
    draw.text((52, 406), "RAJYA SABHA VOTE", font=head, fill=WHITE)
    rows = [("FOR", 177, GREEN, 428), ("AGAINST", 65, RED, 446)]
    lab = font(SANS_BOLD, 14)
    val = font(SANS_BOLD, 15)
    for label, votes, color, y in rows:
        draw.text((52, y + 3), label, font=lab, fill=WHITE)
        bar_w = int(225 * votes / 177)
        draw.rectangle([160, y, 160 + bar_w, y + 14], fill=color)
        draw.text((166 + bar_w, y + 1), str(votes), font=val, fill=WHITE)


def draw_parliament(draw):
    draw.rectangle([40, 148, 430, 392], fill=SKY)
    # Flag on the dome.
    draw.line([235, 150, 235, 196], fill=INK, width=3)
    draw.rectangle([235, 150, 235 + 40, 150 + 8], fill=(255, 153, 51))
    draw.rectangle([235, 158, 235 + 40, 158 + 8], fill=WHITE)
    draw.rectangle([235, 166, 235 + 40, 166 + 8], fill=(19, 136, 8))
    draw.ellipse([251, 158, 259, 166], outline=NAVY, width=2)
    # Dome and drum.
    draw.pieslice([173, 188, 297, 312], start=180, end=360, fill=SAND,
                  outline=INK, width=2)
    draw.rectangle([173, 250, 297, 300], fill=SAND, outline=INK, width=2)
    # Entablature, columns, base, step.
    draw.rectangle([110, 300, 360, 320], fill=SAND, outline=INK, width=2)
    for x in (120, 152, 184, 216, 248, 280, 312):
        draw.rectangle([x, 320, x + 18, 372], fill=WHITE, outline=INK, width=2)
    draw.rectangle([100, 372, 370, 384], fill=SAND, outline=INK, width=2)
    draw.rectangle([90, 384, 380, 392], fill=SAND, outline=INK, width=2)
    draw_vote_board(draw)


def draw_lead(draw):
    draw.rectangle([24, 132, 1000, 478], fill=WHITE, outline=INK, width=2)
    draw_parliament(draw)
    draw.text((450, 150), "INDIA  \u2022  PARLIAMENT",
              font=font(SANS_BOLD, 20), fill=RED)
    lines = ["INDIA PASSES", "WOMEN'S RESERVATION", "BILLS"]
    y = 178
    for line in lines:
        f = fit(SERIF_BOLD, line, 534, 42, draw)
        draw.text((450, y), line, font=f, fill=INK)
        y += 46
    summary = ("Parliament clears three bills tied to women's reservation, "
               "including the Constitution (132nd Amendment) Bill and the "
               "Delimitation Bill. The Rajya Sabha approved it 177-65, "
               "clearing the two-thirds majority.")
    body = font(SANS, 21)
    y = 326
    for line in wrap(draw, summary, body, 534):
        draw.text((450, y), line, font=body, fill=INK)
        y += 28


def draw_quad_table(draw, ix, iy):
    draw.rectangle([ix, iy, ix + 150, iy + 150], fill=(240, 230, 200),
                   outline=INK, width=2)
    # Round table with four seats; one seat has walked away.
    draw.ellipse([ix + 29, iy + 52, ix + 121, iy + 104], fill=(150, 105, 60),
                 outline=INK, width=2)
    draw.text((ix + 75, iy + 78), "QUAD", font=font(SANS_BOLD, 16),
              fill=WHITE, anchor="mm")
    for x, y, w, h in [(ix + 67, iy + 34, 16, 12), (ix + 67, iy + 106, 16, 12),
                        (ix + 16, iy + 72, 12, 16)]:
        draw.rectangle([x, y, x + w, y + h], fill=NAVY, outline=INK, width=1)
    # Departing seat, with an arrow pointing away from the table.
    draw.rectangle([ix + 122, iy + 66, ix + 136, iy + 84], fill=RED,
                   outline=INK, width=1)
    draw.line([ix + 112, iy + 75, ix + 120, iy + 75], fill=INK, width=2)
    draw.polygon([(ix + 118, iy + 71), (ix + 118, iy + 79),
                  (ix + 124, iy + 75)], fill=INK)
    draw.text((ix + 129, iy + 100), "UAE", font=font(SANS_BOLD, 14),
              fill=RED, anchor="mm")


def draw_globe(draw, ix, iy):
    draw.rectangle([ix, iy, ix + 150, iy + 150], fill=(215, 230, 245),
                   outline=INK, width=2)
    cx, cy, r = ix + 75, iy + 70, 48
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
                 outline=BLUE, width=3)
    draw.ellipse([cx - 22, cy - r, cx + 22, cy + r], outline=BLUE, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=BLUE, width=2)
    draw.line([cx, cy - r, cx, cy + r], fill=BLUE, width=2)
    draw.arc([cx - 40, cy - 24, cx + 40, cy + 24], start=0, end=360,
             fill=BLUE, width=2)
    draw.rectangle([ix + 18, iy + 124, ix + 132, iy + 148], fill=NAVY)
    draw.text((ix + 75, iy + 136), "$2.8 BILLION", font=font(SANS_BOLD, 15),
              fill=WHITE, anchor="mm")


def draw_flags(draw, ix, iy):
    draw.rectangle([ix, iy, ix + 150, iy + 150], fill=(225, 232, 240),
                   outline=INK, width=2)
    # Great Wall battlements along the bottom.
    draw.rectangle([ix + 10, iy + 118, ix + 140, iy + 140], fill=GREY,
                   outline=INK, width=1)
    for k in range(6):
        x = ix + 12 + k * 22
        draw.rectangle([x, iy + 110, x + 12, iy + 118], fill=GREY,
                       outline=INK, width=1)
    # China flag: red field, one large gold star.
    draw.line([ix + 40, iy + 28, ix + 40, iy + 118], fill=INK, width=3)
    draw.rectangle([ix + 40, iy + 28, ix + 78, iy + 56], fill=RED)
    draw.polygon(star_points(ix + 51, iy + 42, 8, 3.5), fill=GOLD_LIGHT)
    for sx, sy in [(ix + 64, iy + 35), (ix + 69, iy + 41),
                   (ix + 69, iy + 48), (ix + 64, iy + 52)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD_LIGHT)
    # North Korea flag: blue-white-red-white-blue stripes, white disc, star.
    draw.line([ix + 95, iy + 28, ix + 95, iy + 118], fill=INK, width=3)
    draw.rectangle([ix + 95, iy + 28, ix + 133, iy + 56], fill=WHITE)
    draw.rectangle([ix + 95, iy + 28, ix + 133, iy + 34], fill=BLUE)
    draw.rectangle([ix + 95, iy + 50, ix + 133, iy + 56], fill=BLUE)
    draw.rectangle([ix + 95, iy + 34, ix + 133, iy + 50], fill=RED)
    draw.ellipse([ix + 106, iy + 34, ix + 122, iy + 50], fill=WHITE)
    draw.polygon(star_points(ix + 114, iy + 42, 7, 3), fill=RED)


def draw_chess(draw, ix, iy):
    draw.rectangle([ix, iy, ix + 150, iy + 150], fill=WHITE, outline=INK,
                   width=2)
    cell = 17
    for row in range(8):
        for col in range(8):
            shade = WHITE if (row + col) % 2 == 0 else (150, 150, 150)
            draw.rectangle([ix + 7 + col * cell, iy + 7 + row * cell,
                            ix + 7 + (col + 1) * cell,
                            iy + 7 + (row + 1) * cell], fill=shade)
    draw.rectangle([ix + 7, iy + 7, ix + 7 + 8 * cell, iy + 7 + 8 * cell],
                   outline=INK, width=2)
    # White king and black knight, diagram style.
    kx, ky = ix + 7 + 3 * cell + cell // 2, iy + 7 + 2 * cell + cell // 2
    draw.ellipse([kx - 7, ky - 7, kx + 7, ky + 7], fill=WHITE, outline=INK,
                 width=2)
    draw.text((kx, ky), "K", font=font(SANS_BOLD, 13), fill=INK, anchor="mm")
    nx, ny = ix + 7 + 5 * cell + cell // 2, iy + 7 + 5 * cell + cell // 2
    draw.ellipse([nx - 7, ny - 7, nx + 7, ny + 7], fill=INK, outline=INK,
                 width=2)
    draw.text((nx, ny), "N", font=font(SANS_BOLD, 13), fill=WHITE,
              anchor="mm")


def draw_cell(draw, x0, y0, artist, headline, summary):
    draw.rectangle([x0, y0, x0 + 476, y0 + 190], fill=WHITE, outline=INK,
                   width=2)
    artist(draw, x0 + 14, y0 + 20)
    tx = x0 + 178
    head = font(SANS_BOLD, 23)
    y = y0 + 18
    for line in wrap(draw, headline, head, 284):
        draw.text((tx, y), line, font=head, fill=INK)
        y += 28
    body = font(SANS, 18)
    y += 6
    for line in wrap(draw, summary, body, 284):
        draw.text((tx, y), line, font=body, fill=INK)
        y += 24


def draw_grid(draw):
    draw_cell(draw, 24, 502, draw_quad_table,
              "UAE LEAVES SUDAN PEACE GROUP",
              "The Emirates withdraws from the Quad group over "
              "differences on the approach to peace.")
    draw_cell(draw, 524, 502, draw_globe,
              "UN SEEKS $2.8BN FOR HORN OF AFRICA",
              "Guterres appeals for funds as famine and malnutrition "
              "risks grow in the region.")
    draw_cell(draw, 24, 704, draw_flags,
              "KIM ENDS LANDMARK CHINA VISIT",
              "North Korea's leader concludes his visit after meeting "
              "Xi Jinping in Beijing.")
    draw_cell(draw, 524, 704, draw_chess,
              "GUKESH DRAWS GAME 7 IN GENEVA",
              "The defending champion shares the point with Javokhir "
              "Sindarov in Geneva.")


def draw_ticker(draw):
    draw.rectangle([0, 906, W, 942], fill=INK)
    segment = ("INDIA PASSES WOMEN'S RESERVATION BILLS  \u2022  "
               "UAE LEAVES SUDAN PEACE GROUP  \u2022  "
               "UN APPEALS FOR $2.8BN  \u2022  "
               "KIM ENDS CHINA VISIT  \u2022  "
               "GUKESH DRAWS GAME 7  \u2022  ")
    fnt = font(SANS_BOLD, 23)
    seg_w = draw.textlength(segment, font=fnt)
    text = segment * (int(W / seg_w) + 2)
    draw.text((0, 924), text, font=fnt, fill=WHITE, anchor="lm")


def draw_footer(draw):
    draw.text((512, 958), "THE WORLD IN ONE PAGE",
              font=font(SERIF_BOLD, 24), fill=INK, anchor="ma")
    draw.text((512, 990),
              "FRIDAY 4 DECEMBER 2026  \u2022  FIVE STORIES FROM ONE DAY "
              "AROUND THE WORLD",
              font=font(SANS, 17), fill=INK, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_lead(draw)
    draw_grid(draw)
    draw_ticker(draw)
    draw_footer(draw)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")


if __name__ == "__main__":
    main()
