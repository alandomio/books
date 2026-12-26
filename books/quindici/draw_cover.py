#!/usr/bin/env python3
"""Draw cover.png for Quindici: fifteen solid lines, each opening into many threads.

Usage: JOST_FONT=path/to/Jost[wght].ttf python3 draw_cover.py [output.png]

The author chose this cover (REG-142). It replaces the artwork of generate_cover.sh, which
is not used for this book. Needs Pillow and the Jost variable font (SIL Open Font License,
https://github.com/google/fonts/tree/main/ofl/jost). Title and subtitle come from
INSTRUCTION.md, the author from PUBLISH_CONFIG.md. Same input, same image: the seed is fixed.
"""
import math
import os
import random
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT, SCALE = 1600, 2560, 2
RED, CREAM = (166, 50, 38), (247, 235, 212)
LEFT, RIGHT, TOP = 150, WIDTH - 150, 1090
# Where each line opens. A drawing, not a measure: no chapter is ranked here.
OPENINGS = [1420, 1290, 1210, 1330, 1560, 1700, 1480, 1830, 1620, 1950, 1540, 1760, 2010, 1390, 1880]


def field(name, file):
    m = re.search(rf"\*\*{name}:\*\* *(.+)", (HERE / file).read_text(encoding="utf-8"))
    return m.group(1).strip() if m else sys.exit(f"{name} not found in {file}")


def font(size, weight):
    f = ImageFont.truetype(os.environ.get("JOST_FONT") or sys.exit("set JOST_FONT"), size)
    f.set_variation_by_axes([weight])
    return f


def text(draw, x, y, s, f, tracking=0):
    for c in s if tracking else [s]:
        draw.text((x, y), c, font=f, fill=CREAM, anchor="ls")
        x += draw.textlength(c, font=f) + tracking


def main():
    random.seed(15)
    k = SCALE
    ink = Image.new("L", (WIDTH * k, HEIGHT * k), 0)
    draw = ImageDraw.Draw(ink)
    xs = [LEFT + (RIGHT - LEFT) * i / 14 for i in range(15)]
    for x, s in zip(xs, OPENINGS):
        for j in range(26):
            dx = (j - 12.5) / 12.5 * (40 + (HEIGHT - s) * 0.17) + random.uniform(-14, 14)
            sway, phase = random.uniform(-10, 10), random.uniform(0, 6.28)
            pts = []
            for n in range(120):
                u = n / 119
                pts.append(((x + dx * u * u * (3 - 2 * u) + sway * math.sin(phase + u * 5) * u) * k,
                            (s + (HEIGHT + 30 - s) * u) * k))
            draw.line(pts, fill=random.randint(120, 205), width=3, joint="curve")
    # The lines go on top of every thread; each narrows smoothly into its own.
    for x, s in zip(xs, OPENINGS):
        side = [(9 - 7.5 * (v := n / 40) * v * (3 - 2 * v), s - 40 + 170 * v) for n in range(41)]
        shape = [(x - 9, TOP + 9)] + [(x - w, y) for w, y in side] + [(x + w, y) for w, y in reversed(side)] + [(x + 9, TOP + 9)]
        draw.polygon([(a * k, b * k) for a, b in shape], fill=255)
        draw.ellipse([(x - 9) * k, TOP * k, (x + 9) * k, (TOP + 18) * k], fill=255)
    cover = Image.new("RGB", ink.size, RED)
    cover.paste(Image.new("RGB", ink.size, CREAM), (0, 0), ink)
    cover = cover.resize((WIDTH, HEIGHT), Image.LANCZOS)
    draw = ImageDraw.Draw(cover)
    text(draw, 141, 250, field("Author", "PUBLISH_CONFIG.md").upper(), font(50, 500), 16)
    text(draw, 130, 640, field("Title", "INSTRUCTION.md"), font(350, 600), -6)
    first, _, second = field("Subtitle", "INSTRUCTION.md").partition(", ")
    text(draw, 141, 785, first + ("," if second else ""), font(62, 400))
    text(draw, 141, 868, second, font(62, 400))
    out = sys.argv[1] if len(sys.argv) > 1 else HERE / "cover.png"
    cover.save(out, optimize=True)
    print(out)


if __name__ == "__main__":
    main()
