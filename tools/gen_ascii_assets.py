#!/usr/bin/env python3
"""Generate ASCII-style colored SVG assets for the profile README.

GitHub cannot color text inside code blocks, so these SVGs render the same
monospace art with the westonrosch.com palette (sky #5cc8f5, sage #8fd1ae,
slate #4b5d73 on the site's #05080f). Run from the repo root:

    python3 tools/gen_ascii_assets.py
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "ascii"
MONO = "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
BG = "#05080f"
SKY = "#5cc8f5"
WHITE = "#f2f5f8"
SLATE = "#4b5d73"
DIM = "#6e7c89"

BANNER = [
    "██╗    ██╗███████╗███████╗████████╗ ██████╗ ███╗   ██╗",
    "██║    ██║██╔════╝██╔════╝╚══██╔══╝██╔═══██╗████╗  ██║",
    "██║ █╗ ██║█████╗  ███████╗   ██║   ██║   ██║██╔██╗ ██║",
    "██║███╗██║██╔══╝  ╚════██║   ██║   ██║   ██║██║╚██╗██║",
    "╚███╔███╔╝███████╗███████║   ██║   ╚██████╔╝██║ ╚████║",
    " ╚══╝╚══╝ ╚══════╝╚══════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═══╝",
    "██████╗  ██████╗ ███████╗ ██████╗██╗  ██╗",
    "██╔══██╗██╔═══██╗██╔════╝██╔════╝██║  ██║",
    "██████╔╝██║   ██║███████╗██║     ███████║",
    "██╔══██╗██║   ██║╚════██║██║     ██╔══██║",
    "██║  ██║╚██████╔╝███████║╚██████╗██║  ██║",
    "╚═╝  ╚═╝ ╚═════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝",
]
DOTS = "···· ···· ······ ······ ····· ···· ···· ··"

RAILS = {
    "lunar": (SKY, [
        ("─── ", SLATE),
        ("LUNAR ATLAS", SKY),
        (" · NASA Space Apps 2026 ", DIM),
        ("───", SLATE),
    ]),
    "academy": ("#8fd1ae", [
        ("─── ", SLATE),
        ("CENTAURI ACADEMY", "#8fd1ae"),
        (" · live · free FCC + GROL exam prep ", DIM),
        ("───", SLATE),
    ]),
    "bloom": (SKY, [
        ("─── ", SLATE),
        ("CENTAURI BLOOM", "#8fd1ae"),
        (" · open-source language models ", DIM),
        ("───", SLATE),
    ]),
    "archive": (SKY, [
        ("─── ", SLATE),
        ("CENTAURI ARCHIVE", SKY),
        (" · a record of Earth for interstellar carriage ", DIM),
        ("───", SLATE),
    ]),
    "walle": (SKY, [
        ("─── ", SLATE),
        ("WALL-E1", SKY),
        (" · high-altitude balloon · launch spring 2027 ", DIM),
        ("───", SLATE),
    ]),
}


def svg(lines, width, height, font_size=11, line_height=1.25):
    """lines: list of (text, color) runs per row."""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">',
        f'<rect width="100%" height="100%" fill="{BG}"/>',
    ]
    y = font_size * 1.4
    for row in lines:
        spans = "".join(
            f'<tspan fill="{color}">{text.replace("&", "&amp;").replace("<", "&lt;").replace(" ", "&#160;")}</tspan>'
            for text, color in row
        )
        out.append(
            f'<text x="{font_size}" y="{y:.1f}" font-family="{MONO}" '
            f'font-size="{font_size}" letter-spacing="0">{spans}</text>'
        )
        y += font_size * line_height
    out.append("</svg>")
    return "\n".join(out)


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)

    # Banner: WESTON in white, ROSCH in sky, dotted underline in sage.
    split = 6  # first 6 rows are WESTON, rest are ROSCH
    rows = [[(line, WHITE if i < split else SKY)] for i, line in enumerate(BANNER)]
    rows.append([("", BG)])
    rows.append([(DOTS, "#8fd1ae")])
    (ASSETS / "banner.svg").write_text(svg(rows, 700, 200))

    # Section header.
    (ASSETS / "section-work.svg").write_text(svg(
        [[("── ", SLATE), ("WORK", SKY), (" · things I'" + "ve made real ", DIM), ("──", SLATE)]],
        700, 34,
    ))

    # Project rails.
    for name, (_, runs) in RAILS.items():
        (ASSETS / f"rail-{name}.svg").write_text(svg([runs], 700, 34))

    # Footer.
    (ASSETS / "footer.svg").write_text(svg([
        [("", BG)],
        [("build useful things here · help build a future out there", WHITE)],
        [("", BG)],
        [("— · — ", SLATE), ("KO6OGZ", SKY), (" — · —", SLATE)],
    ], 700, 90))

    print("wrote", len(list(ASSETS.glob("*.svg"))), "SVGs to", ASSETS)


if __name__ == "__main__":
    main()
