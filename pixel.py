#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft Notion. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )



F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "101", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}


style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool evening workshop, wooden floor, no brand marks
sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT NOTION"
tx, ty = 26, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Window
r(6, 8, 16, 12, "#1c2228")
r(7, 9, 14, 10, "#7ec8c0", "glow")
r(13, 9, 1, 10, "#1c2228")
r(7, 13, 14, 1, "#1c2228")

# Stacked pages, a shelf of notes, and a small table (generic, no logo)
r(26, 11, 18, 13, "#efe6d2")
r(27, 12, 16, 1, "#2a2018")
r(27, 14, 14, 1, "#5a4a38")
r(27, 16, 12, 1, "#5a4a38")
r(27, 18, 10, 1, "#5a4a38")
r(28, 12, 16, 13, "#e2d4bc")
r(30, 13, 14, 13, "#d4c4a8")
r(31, 15, 12, 1, "#2a2018")
r(31, 17, 10, 1, "#5a4a38")
# shelf
r(50, 14, 20, 10, "#1a1814")
r(50, 22, 20, 2, "#4a3828")
r(52, 16, 4, 6, "#c4b070", "glow")
r(57, 16, 4, 6, "#8fbf90", "glow2")
r(62, 16, 4, 6, "#7ec8c0", "glow3")
# table / database grid
r(73, 12, 21, 12, "#1a1814")
r(73, 12, 21, 1, "#c4b8a0")
for gy in range(14, 23, 2):
    r(75, gy, 17, 1, "#2a241c")
for gx in range(75, 92, 4):
    r(gx, 14, 1, 9, "#2a241c")
r(76, 16, 3, 1, "#8fbf90", "led")
r(80, 18, 3, 1, "#d4a574", "led2")
r(84, 20, 3, 1, "#7ec8c0", "led3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c6d4c8">workshop pages</text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "\n".join(out)
    + "</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-notion.svg"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "bytes", dest.stat().st_size)
