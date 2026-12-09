#!/usr/bin/env python3
"""Render a terminal capture (text with ANSI SGR sequences) as an SVG image of a terminal window.

Usage: ansi2svg.py [--theme light|dark] [--cols N] [--rows N] [--title TEXT] CAPTURE.txt [CAPTURE.txt ...] IMAGE.svg

The captures are shown one after the other in one window, as one terminal session. The window is --cols characters
wide (default: the longest line) and shows at least --rows lines; a line longer than the window wraps, as it does in a
terminal. A line that opens with "$ " is a command: the prompt is drawn in the accent.

Every SGR sequence FACE writes is interpreted: the reset; bold, italics, underline, inverse, strikethrough, framed,
encircled and overlined, with their _off codes; the 8 colours and their intense variants, for the text (30-37, 90-97)
and behind it (40-47, 100-107); the defaults (39, 49); the 24-bit colours (38;2;r;g;b and 48;2;r;g;b), drawn as they
are. Any other escape sequence is dropped. Every run of text is placed at its column, so the backgrounds, the lines
and the frames stay aligned whatever monospace font the viewer falls back to.

The colours are the documentation's (docs/.vitepress/theme/custom.css, Inretsu in Iwa-enogu): washi by day, silver
ink by night. The six pigments are the colours 31-36, in the order colors_samples prints them (shu, moegi, ōdo,
gunjō, botan, rokushō); black and white are the theme's ink and ground tones. The intense variants: by day, each
pigment half-way to its night tone (lighter, as a terminal's bright colours are); by night, each pigment 40% of the way
to the ink. The font is the family's code face, IBM Plex Mono.

Used by scripts/gallery.sh: the images are generated, never edited by hand; the same captures give the same bytes.
"""

from __future__ import annotations

import argparse
import re
from html import escape

FONT = 14  # font size (px)
CHAR = 8.4  # width of a character (px): IBM Plex Mono advances 600/1000 em
LINE = 19  # line height (px)
PAD = 18  # padding around the text (px)
BAR = 32  # height of the title bar (px)
FAMILY = "'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
PIGMENTS = {  # custom.css: --face-pigment-1..6, light and dark
    "light": ["#c23a22", "#6f8a12", "#a97808", "#2a6fb5", "#c22f72", "#1f8a80"],
    "dark": ["#ff8a70", "#b5cc4a", "#e8b53e", "#7fb0ff", "#f27fb2", "#5fd0c2"],
}


def mix(a: str, b: str, t: float) -> str:
    """The colour t of the way from a to b."""
    ca = [int(a[i : i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb, strict=True))


THEMES = {  # custom.css: --face-ground-raised, -ground-alt, -line, -ink, -ink-muted, -mesh, -seal
    "light": {
        "background": "#f7f2e8",
        "bar": "#ebe3d3",
        "border": "#ddd4c3",
        "ink": "#1d1b18",
        "dim": "#5f5a52",
        "accent": "#c23a22",
        "dots": PIGMENTS["light"][0:3],
        "sgr": ["#1d1b18", *PIGMENTS["light"], "#ddd4c3"],  # 30-37: ink, the pigments, line
        "intense": [  # 90-97: mesh, the pigments half-way to the night, ground-alt
            "#6f6a62",
            *[mix(day, night, 0.5) for day, night in zip(PIGMENTS["light"], PIGMENTS["dark"], strict=True)],
            "#ebe3d3",
        ],
    },
    "dark": {
        "background": "#141820",
        "bar": "#0a0d11",
        "border": "#222831",
        "ink": "#e8ecf0",
        "dim": "#a9b1bb",
        "accent": "#ff8a70",
        "dots": PIGMENTS["dark"][0:3],
        "sgr": ["#222831", *PIGMENTS["dark"], "#a9b1bb"],  # 30-37: line, the pigments, ink-muted
        "intense": [  # 90-97: mesh, the pigments 40% of the way to the ink, ink
            "#8b949e",
            *[mix(night, "#e8ecf0", 0.4) for night in PIGMENTS["dark"]],
            "#e8ecf0",
        ],
    },
}
SGR = re.compile(r"\x1b\[([0-9;]*)m")
OTHER = re.compile(r"\x1b\[[0-9;?]*[A-Za-ln-z]")  # every escape sequence but SGR
FLAGS = {1: "bold", 3: "italic", 4: "underline", 7: "inverse", 9: "strike", 51: "framed", 52: "encircled", 53: "over"}
OFF = {22: ("bold",), 23: ("italic",), 24: ("underline",), 27: ("inverse",), 29: ("strike",),
       54: ("framed", "encircled"), 55: ("over",)}  # fmt: skip

Style = tuple  # (fg, bg, bold, italic, underline, inverse, strike, framed, encircled, over): hashable, comparable
KEYS = ("fg", "bg", "bold", "italic", "underline", "inverse", "strike", "framed", "encircled", "over")


def apply(state: dict[str, object], params: str, theme: dict) -> None:
    """Update the state with the parameters of one SGR sequence."""
    codes = [int(c) for c in (params or "0").split(";") if c != ""] or [0]
    i = 0
    while i < len(codes):
        code = codes[i]
        if code == 0:
            state.clear()
        elif code in FLAGS:
            state[FLAGS[code]] = True
        elif code in OFF:
            for key in OFF[code]:
                state.pop(key, None)
        elif 30 <= code <= 37:
            state["fg"] = theme["sgr"][code - 30]
        elif 90 <= code <= 97:
            state["fg"] = theme["intense"][code - 90]
        elif 40 <= code <= 47:
            state["bg"] = theme["sgr"][code - 40]
        elif 100 <= code <= 107:
            state["bg"] = theme["intense"][code - 100]
        elif code == 39:
            state.pop("fg", None)
        elif code == 49:
            state.pop("bg", None)
        elif code in (38, 48) and i + 4 < len(codes) and codes[i + 1] == 2:
            state["fg" if code == 38 else "bg"] = "#" + "".join(f"{min(c, 255):02x}" for c in codes[i + 2 : i + 5])
            i += 4
        i += 1


def cells(line: str, theme: dict) -> list[tuple[str, Style]]:
    """The characters of a line, each with its style."""
    state: dict[str, object] = {}
    out: list[tuple[str, Style]] = []
    pos = 0
    for match in SGR.finditer(line):
        out += [(char, tuple(state.get(k) for k in KEYS)) for char in line[pos : match.start()]]
        apply(state, match.group(1), theme)
        pos = match.end()
    out += [(char, tuple(state.get(k) for k in KEYS)) for char in line[pos:]]
    return out


def runs(row: list[tuple[str, Style]]) -> list[tuple[int, str, Style]]:
    """The row as runs of characters of one style: (column, text, style)."""
    out: list[tuple[int, str, Style]] = []
    for col, (char, style) in enumerate(row):
        if out and out[-1][2] == style:
            out[-1] = (out[-1][0], out[-1][1] + char, style)
        else:
            out.append((col, char, style))
    return out


def draw(col: int, y: float, text: str, style: Style, theme: dict) -> tuple[list[str], str, list[str]]:
    """The background, the text and the lines of one run of a row whose baseline is y."""
    s = dict(zip(KEYS, style, strict=True))
    fg, bg = s["fg"] or theme["ink"], s["bg"]
    if s["inverse"]:
        fg, bg = bg or theme["background"], fg
    x, w = PAD + col * CHAR, len(text) * CHAR
    top = y - FONT + 1
    back = [f'<rect x="{x:.1f}" y="{top - 2}" width="{w:.1f}" height="{LINE}" fill="{bg}"/>'] if bg else []
    attributes = f' x="{x:.1f}" y="{y}"'
    if fg != theme["ink"]:
        attributes += f' fill="{fg}"'
    if s["bold"]:
        attributes += ' font-weight="600"'
    if s["italic"]:
        attributes += ' font-style="italic"'
    lines = []
    for flag, dy in (("underline", 3), ("strike", -4), ("over", -FONT + 1)):
        if s[flag]:
            lines.append(f'<rect x="{x:.1f}" y="{y + dy}" width="{w:.1f}" height="1" fill="{fg}"/>')
    if s["framed"] or s["encircled"]:
        radius = (LINE - 2) / 2 if s["encircled"] else 0
        lines.append(
            f'<rect x="{x - 1.5:.1f}" y="{top - 1.5}" width="{w + 3:.1f}" height="{LINE - 2}" rx="{radius}" '
            f'fill="none" stroke="{fg}"/>'
        )
    return back, f"<tspan{attributes}>{escape(text)}</tspan>", lines


def render(captures: list[str], theme: dict, cols: int | None, rows: int, title: str) -> str:
    """The SVG of a terminal window showing the captures."""
    lines = [OTHER.sub("", line) for capture in captures for line in capture.rstrip("\n").split("\n")]
    cols = cols or max(len(SGR.sub("", line)) for line in lines)
    screen: list[tuple[list[tuple[str, Style]], bool]] = []  # (row, is the first row of a command)
    for line in lines:
        chars = cells(line, theme)
        for n in range(0, max(len(chars), 1), cols):
            screen.append((chars[n : n + cols], n == 0 and line.startswith("$ ")))
    w = round(2 * PAD + cols * CHAR)
    h = round(BAR + 2 * PAD + max(rows, len(screen)) * LINE - (LINE - FONT))
    label = escape(title or SGR.sub("", lines[0]).lstrip("$ "))
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="{label}">',
        f"<title>{label}</title>",
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{theme["background"]}" '
        f'stroke="{theme["border"]}"/>',
        f'<path d="M0.5 {BAR}V8.5a8 8 0 0 1 8-8h{w - 17}a8 8 0 0 1 8 8V{BAR}z" fill="{theme["bar"]}" '
        f'stroke="{theme["border"]}"/>',
        "".join(f'<circle cx="{18 + 20 * n}" cy="16" r="6" fill="{c}"/>' for n, c in enumerate(theme["dots"])),
    ]
    if title:
        out.append(
            f'<text x="{w / 2:.1f}" y="21" text-anchor="middle" font-family="{FAMILY}" font-size="12" '
            f'fill="{theme["dim"]}">{escape(title)}</text>'
        )
    backs, texts, decorations = [], [], []
    for n, (row, command) in enumerate(screen):
        y = BAR + PAD + FONT + n * LINE - (LINE - FONT)
        if command:
            text = "".join(char for char, _ in row)
            texts.append(
                f'<tspan x="{PAD}" y="{y}" fill="{theme["accent"]}">$</tspan>'
                f'<tspan x="{PAD + CHAR:.1f}" y="{y}">{escape(text[1:])}</tspan>'
            )
            continue
        for col, text, style in runs(row):
            back, tspan, lines_ = draw(col, y, text, style, theme)
            backs += back
            texts.append(tspan)
            decorations += lines_
    out += backs
    out.append(f'<text font-family="{FAMILY}" font-size="{FONT}" fill="{theme["ink"]}" xml:space="preserve">')
    out += texts
    out.append("</text>")
    out += decorations
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    """Convert the captures named on the command line into one image."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--theme", choices=sorted(THEMES), default="light")
    parser.add_argument("--cols", type=int, default=None, help="width of the window, in characters")
    parser.add_argument("--rows", type=int, default=0, help="height of the window, in lines, at least")
    parser.add_argument("--title", default="", help="the title of the window")
    parser.add_argument("files", nargs="+", help="the captures, then the image")
    args = parser.parse_args()
    *captures, image = args.files
    texts = []
    for capture in captures:
        with open(capture, encoding="utf-8") as source:
            texts.append(source.read())
    svg = render(texts, THEMES[args.theme], args.cols, args.rows, args.title)
    with open(image, "w", encoding="utf-8") as target:
        target.write(svg)


if __name__ == "__main__":
    main()
