#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up 4 December 2026.

All artwork is drawn with PIL shapes only: no photos, no copied art,
no network. The output is a fixed 1024x1024 PNG.

Stories (all verified against reports published 4 December 2026):
  1. Kim Jong Un returns home at dawn by private train, ending his
     first state visit to China (Reuters, 4 Dec).
  2. SpaceX flies twice: Falcon 9 from Cape Canaveral ~8am ET, then
     NROL-132 from Vandenberg 12:02-3:02pm PT.
  3. Rocket Companies joins the S&P 500 before Friday's open,
     replacing Bio-Techne.
  4. India's central bank announces its rate decision at 10am IST;
     a hike is expected (25bp to 5.75% most likely).
  5. Parramatta releases Josh Addo-Carr on Friday morning; he joins
     the Wests Tigers on a two-year deal for 2027.

Layout budget (y): masthead 12-146, date band 152-208,
lead 222-480, row 2 508-672, row 3 700-864, footer 880-1000.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 32, 38)
DARKRED = (122, 18, 24)
BLUE = (28, 60, 108)
GOLD = (198, 156, 44)
GREY = (92, 88, 78)
LIGHTBLUE = (88, 130, 180)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def fit(draw, text, make, max_size, width):
    """Largest font size (<= max_size) at which text fits width."""
    size = max_size
    while size > 10:
        fnt = make(size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return make(10)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=3, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_train(d, x, y):
    """Armoured train crossing at dawn: sun, loco, two carriages."""
    # Dawn sun with rays
    cx, cy = x + 228, y + 8
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 34, 48
        a = math.radians(ang)
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=GOLD, width=4)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=GOLD)
    # Rails
    d.line([(x, y + 148), (x + 268, y + 148)], fill=INK, width=4)
    d.line([(x, y + 162), (x + 268, y + 162)], fill=INK, width=4)
    for sx in range(x + 8, x + 268, 22):
        d.line([(sx, y + 148), (sx, y + 162)], fill=INK, width=3)
    # Carriages (dark blue, red stripe, lit windows)
    for i, cx0 in enumerate([x, x + 96, x + 192]):
        d.rectangle([cx0, y + 78, cx0 + 88, y + 146], fill=BLUE,
                    outline=INK, width=2)
        d.rectangle([cx0, y + 118, cx0 + 88, y + 126], fill=RED)
        for wx in (cx0 + 12, cx0 + 38, cx0 + 64):
            d.rectangle([wx, y + 90, wx + 16, y + 108], fill=PAPER,
                        outline=INK, width=1)
        d.ellipse([cx0 + 14, y + 140, cx0 + 30, y + 156], fill=INK)
        d.ellipse([cx0 + 58, y + 140, cx0 + 74, y + 156], fill=INK)
    # Locomotive chimney + smoke
    d.rectangle([x + 8, y + 56, x + 22, y + 78], fill=INK)
    d.ellipse([x + 2, y + 30, x + 20, y + 48], fill=GREY)
    d.ellipse([x + 14, y + 14, x + 30, y + 30], fill=GREY)
    d.ellipse([x + 28, y + 2, x + 42, y + 16], fill=GREY)


def draw_rocket(d, x, y):
    """Falcon 9 climbing, drawn to fit a ~100x84 box."""
    d.ellipse([x + 6, y + 52, x + 22, y + 68], fill=GREY)
    d.ellipse([x + 70, y + 58, x + 84, y + 72], fill=GREY)
    # Flame
    d.polygon([(x + 40, y + 62), (x + 54, y + 62), (x + 47, y + 82)],
              fill=(226, 110, 28))
    d.polygon([(x + 43, y + 62), (x + 51, y + 62), (x + 47, y + 74)],
              fill=GOLD)
    # Body
    d.rectangle([x + 36, y + 18, x + 58, y + 62], fill=(255, 255, 255),
                outline=INK, width=2)
    d.polygon([(x + 36, y + 18), (x + 58, y + 18), (x + 47, y + 2)],
              fill=RED)
    d.rectangle([x + 36, y + 40, x + 58, y + 46], fill=BLUE)
    d.polygon([(x + 36, y + 62), (x + 28, y + 76), (x + 36, y + 70)],
              fill=RED)
    d.polygon([(x + 58, y + 62), (x + 66, y + 76), (x + 58, y + 70)],
              fill=RED)
    # Stars
    for sx, sy in [(x + 2, y + 2), (x + 80, y + 8), (x + 86, y + 40)]:
        d.text((sx, sy), "*", font=sans_b(14), fill=GOLD)


def draw_chart(d, x, y):
    """Index debut: rising bars and an arrowed line, ~100x84 box."""
    d.line([(x, y + 78), (x + 96, y + 78)], fill=INK, width=3)
    d.line([(x, y + 78), (x, y + 6)], fill=INK, width=3)
    heights = [18, 30, 42, 56]
    for i, h in enumerate(heights):
        bx = x + 12 + i * 22
        d.rectangle([bx, y + 78 - h, bx + 14, y + 78],
                    fill=LIGHTBLUE if i < 3 else BLUE)
    d.line([(x + 8, y + 62), (x + 34, y + 48), (x + 58, y + 32),
            (x + 84, y + 16)], fill=RED, width=4)
    d.polygon([(x + 84, y + 16), (x + 72, y + 14), (x + 82, y + 26)],
              fill=RED)


def draw_rate(d, x, y):
    """Rate decision: red up-arrow beside a percent sign, ~100x84."""
    d.line([(x + 16, y + 70), (x + 16, y + 28)], fill=RED, width=7)
    d.polygon([(x + 16, y + 10), (x + 2, y + 32), (x + 30, y + 32)],
              fill=RED)
    d.text((x + 40, y + 26), "%", font=serif_b(46), fill=BLUE)


def draw_ball(d, x, y):
    """Rugby ball on a green strip, ~100x76 box (ends above body)."""
    d.rectangle([x, y + 64, x + 96, y + 74], fill=(46, 110, 58))
    d.ellipse([x + 8, y + 8, x + 88, y + 60], fill=(122, 74, 34),
              outline=INK, width=2)
    d.arc([x + 8, y + 8, x + 88, y + 60], start=200, end=340,
          fill=(255, 255, 255), width=3)
    d.line([(x + 40, y + 22), (x + 54, y + 50)], fill=(255, 255, 255),
           width=3)
    for t in (0.3, 0.55, 0.8):
        px = x + 40 + (54 - 40) * t
        py = y + 22 + (50 - 22) * t
        d.line([(px - 6, py - 2), (px + 6, py + 2)],
               fill=(255, 255, 255), width=2)


def story_cell(d, x, y, w, kicker, headline_text, body_text, icon=None):
    """One story cell: kicker, headline (icon at its top right),
    then body text at full cell width underneath."""
    d.text((x, y), kicker, font=sans_b(15), fill=RED)
    hy = y + 24
    if icon is not None:
        icon(d, x + w - 100, hy - 4)
        hy = draw_wrapped(d, x, hy, headline_text, serif_b(28), w - 112,
                          fill=INK, leading=31)
    else:
        hy = draw_wrapped(d, x, hy, headline_text, serif_b(28), w,
                          fill=INK, leading=31)
    by = hy + 6
    by = draw_wrapped(d, x, by, body_text, sans(16), w,
                      fill=INK, leading=21)
    return by


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=3)

    # ---- Masthead ----
    d.text((W // 2, 24), "THE WORLD IN ONE PAGE",
           font=fit(d, "THE WORLD IN ONE PAGE", serif_b, 64, 950),
           fill=INK, anchor="ma")
    d.text((W // 2, 104), "ONE DAY'S WORLD NEWS, IN ONE IMAGE",
           font=sans_b(17), fill=GREY, anchor="ma")
    rule(d, 36, W - 36, 140, width=4)

    # ---- Date band: the most important line on the page ----
    d.rectangle([36, 152, W - 36, 208], fill=DARKRED)
    d.text((W // 2, 160), "FRIDAY, 4 DECEMBER 2026",
           font=fit(d, "FRIDAY, 4 DECEMBER 2026", serif_b, 44, 920),
           fill=(255, 255, 255), anchor="ma")

    # ---- Lead story: Kim goes home ----
    y = 224
    d.text((36, y), "LEAD  •  KOREA — CHINA", font=sans_b(17), fill=RED)
    y = draw_wrapped(d, 36, y + 26, "KIM GOES HOME", serif_b(54), 640,
                     fill=INK, leading=58)
    y = draw_wrapped(
        d, 36, y + 8,
        "Kim Jong Un crossed back into North Korea at dawn on "
        "Friday, aboard his private train, after leaving the "
        "Chinese port city of Tianjin on Thursday.",
        sans(19), 640, leading=25)
    draw_wrapped(
        d, 36, y + 4,
        "His first state visit to China — the first by a North "
        "Korean leader in 44 years — ended with ties raised to a "
        "“new higher stage”, state media said.",
        sans(19), 640, leading=25)
    draw_train(d, 700, 236)

    rule(d, 36, W - 36, 492, width=2)

    # ---- Row 2: space + markets ----
    story_cell(d, 36, 508, 464, "SPACE  •  USA",
               "TWO ROCKETS,\nONE DAY",
               "SpaceX flies twice on Friday: a Falcon 9 from Cape "
               "Canaveral around 8am ET, then the NROL-132 spy "
               "satellites from Vandenberg, California, in the "
               "afternoon.",
               icon=draw_rocket)
    story_cell(d, 524, 508, 464, "MARKETS  •  USA",
               "ROCKET JOINS\nTHE S&P 500",
               "Rocket Companies enters the S&P 500 before trading "
               "opens on Friday, replacing Bio-Techne after Merck's "
               "takeover. The Detroit lender joins the Financials "
               "sector.",
               icon=draw_chart)

    rule(d, 36, W - 36, 690, width=2)

    # ---- Row 3: economy + sport ----
    story_cell(d, 36, 704, 464, "ECONOMY  •  INDIA",
               "INDIA'S BANK\nDECIDES TODAY",
               "The Reserve Bank of India announces its rate decision "
               "at 10am IST on Friday. Most economists expect a "
               "25-point rise to 5.75%; some see 50 points to 6.00%, "
               "with inflation above 6%.",
               icon=draw_rate)
    story_cell(d, 524, 704, 464, "SPORT  •  AUSTRALIA",
               "FOX FINDS\nA NEW DEN",
               "Parramatta released winger Josh Addo-Carr on Friday "
               "morning. “The Fox” returns to the Wests Tigers on a "
               "two-year deal for 2027, the club where his NRL "
               "career began.",
               icon=draw_ball)

    # ---- Footer: sources ----
    rule(d, 36, W - 36, 888, width=2)
    d.text((W // 2, 900),
           "SOURCES: REUTERS  •  SPACEX  •  S&P DOW JONES INDICES  •  "
           "RESERVE BANK OF INDIA  •  NRL",
           font=sans_b(14), fill=GREY, anchor="ma")
    d.text((W // 2, 924),
           "Drawn from reports published on 4 December 2026.",
           font=sans(14), fill=GREY, anchor="ma")
    d.text((W // 2, 950),
           "ALL ARTWORK DRAWN — NO PHOTOGRAPHS",
           font=sans_b(13), fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
