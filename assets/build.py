"""Draws the profile pictures. Text becomes outlines, so it looks the same on every device.

Run on Windows (it reads the Bahnschrift font): uv run --with fonttools python assets/build.py
"""

from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ASSETS = Path(__file__).parent
FONT_PATH = 'C:/Windows/Fonts/bahnschrift.ttf'
THEMES = {
    'dark': {'sheet': '#0f3054', 'grid': '#1c416a', 'line': '#9cc3ea', 'ink': '#f3f8fd', 'accent': '#ffb62e'},
    'light': {'sheet': '#f3f7fb', 'grid': '#dde7f1', 'line': '#2f639c', 'ink': '#0f2c4c', 'accent': '#d4480b'},
}


def load_font(weight: int, width: int) -> TTFont:
    return instantiateVariableFont(TTFont(FONT_PATH), {'wght': weight, 'wdth': width})


BOLD = load_font(700, 87)
REGULAR = load_font(400, 100)


def text_width(text: str, size: float, font: TTFont) -> float:
    cmap, metrics = font.getBestCmap(), font['hmtx']
    return sum(metrics[cmap[ord(char)]][0] for char in text) * size / font['head'].unitsPerEm


def write(text: str, x: float, y: float, size: float, color: str, font: TTFont = REGULAR, anchor: str = 'start') -> str:
    if anchor == 'middle':
        x -= text_width(text, size, font) / 2
    scale = size / font['head'].unitsPerEm
    cmap, glyphs = font.getBestCmap(), font.getGlyphSet()
    pen = SVGPathPen(glyphs, ntos=lambda number: f'{number:.1f}'.rstrip('0').rstrip('.'))
    for char in text:
        glyph = glyphs[cmap[ord(char)]]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += glyph.width * scale
    return f'<path fill="{color}" d="{pen.getCommands()}"/>'


def line(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 2, delay: float | None = None) -> str:
    drawn = '' if delay is None else f' class="draw" pathLength="1" style="animation-delay:{delay:.2f}s"'
    return (
        f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{width}"'
        f' stroke-linecap="round" fill="none"{drawn}/>'
    )


def sheet(width: int, height: int, title: str, theme: dict[str, str], style: str, body: list[str]) -> str:
    grid = ''.join(f'M{x} 0V{height}' for x in range(40, width, 40))
    grid += ''.join(f'M0 {y}H{width}' for y in range(40, height, 40))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
        f'<title>{title}</title><style>{style}'
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}.dot{display:none}}</style>'
        f'<clipPath id="sheet"><rect width="{width}" height="{height}" rx="14"/></clipPath><g clip-path="url(#sheet)">'
        f'<rect width="{width}" height="{height}" fill="{theme["sheet"]}"/>'
        f'<path d="{grid}" stroke="{theme["grid"]}" fill="none"/>{"".join(body)}</g></svg>'
    )


def banner(theme: dict[str, str]) -> str:
    stroke, ink, accent = theme['line'], theme['ink'], theme['accent']
    bays_long, bays_short, floors, bay, storey = 3, 2, 4, 66, 54

    def point(along: float, across: float, level: float) -> tuple[float, float]:
        return 945 + (along - across) * 0.866 * bay, 246 + (along + across) * 0.34 * bay - level * storey

    # The frame goes up floor by floor: columns first, then the beams they carry.
    body = []
    for level in range(floors + 1):
        start = level * 0.45
        if level:
            for along in range(bays_long + 1):
                for across in range(bays_short + 1):
                    body.append(line(*point(along, across, level - 1), *point(along, across, level), stroke, 2, start))
        color, width = (accent, 3) if level == floors else (stroke, 2)
        for across in range(bays_short + 1):
            body.append(line(*point(0, across, level), *point(bays_long, across, level), color, width, start + 0.25))
        for along in range(bays_long + 1):
            body.append(line(*point(along, 0, level), *point(along, bays_short, level), color, width, start + 0.25))

    # Grid bubbles, as on a structural plan.
    for along, label in enumerate('ABCD'):
        x, y = point(along, bays_short + 0.62, 0)
        body.append(line(*point(along, bays_short, 0), *point(along, bays_short + 0.36, 0), stroke, 1.5))
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{theme["sheet"]}" stroke="{stroke}" stroke-width="1.5"/>')
        body.append(write(label, x, y + 5.5, 16, ink, anchor='middle'))

    name, size, left = 'Mohamed Yousef', 104, 60
    right = left + text_width(name, size, BOLD)
    body.append(write(name, left, 200, size, ink, BOLD))
    role = 'Python backend and AI agents'
    middle, gap = (left + right) / 2, text_width(role, 31, REGULAR) / 2 + 18
    for edge in (left, right):
        body.append(line(edge, 226, edge, 272, stroke))
        body.append(line(edge - 8, 262, edge + 8, 246, accent, 3))
    body.append(line(middle - gap, 254, left, 254, stroke, 2, 0.3))
    body.append(line(middle + gap, 254, right, 254, stroke, 2, 0.3))
    body.append(write(role, middle, 265, 31, ink, anchor='middle'))

    style = (
        '.draw{stroke-dasharray:1;animation:draw .7s ease-out both}'
        '@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}'
    )
    return sheet(1200, 420, 'Mohamed Yousef, Python backend and AI agents', theme, style, body)


def box(x: float, y: float, width: float, label: str, theme: dict[str, str], accent: bool = False) -> str:
    color = theme['accent'] if accent else theme['line']
    return (
        f'<rect x="{x}" y="{y - 27}" width="{width}" height="54" rx="4" fill="{theme["sheet"]}"'
        f' stroke="{color}" stroke-width="{3 if accent else 2}"/>'
        + write(label, x + width / 2, y + 8, 23, theme['ink'], BOLD if accent else REGULAR, 'middle')
    )


def wire(path: str, theme: dict[str, str]) -> str:
    return f'<path d="{path}" fill="none" stroke="{theme["line"]}" stroke-width="2"/>'


def dot(path: str, seconds: float, theme: dict[str, str], begin: float = 0, stops: str = '') -> str:
    return (
        f'<circle class="dot" r="7" fill="{theme["accent"]}"><animateMotion dur="{seconds}s" begin="{begin}s"'
        f' repeatCount="indefinite" path="{path}" {stops}/></circle>'
    )


def invoice_flow(theme: dict[str, str]) -> str:
    approved = 'M90 110H560C600 110 600 60 640 60H720'
    body = [
        wire(approved, theme),
        wire('M560 110C600 110 600 160 640 160H720', theme),
        # The dot waits at the review, as the graph does.
        dot(approved, 7, theme, stops='calcMode="linear" keyPoints="0;.72;.72;1" keyTimes="0;.4;.75;1"'),
        box(24, 110, 118, 'Invoice', theme),
        box(184, 110, 118, 'Extract', theme),
        box(344, 110, 104, 'EVM', theme),
        box(490, 110, 120, 'Review', theme, accent=True),
        box(658, 60, 118, 'Commit', theme),
        box(658, 160, 118, 'Discard', theme),
    ]
    title = 'An invoice is extracted, checked with earned value, reviewed by a person, then committed or discarded'
    return sheet(800, 220, title, theme, '', body)


def supervisor_flow(theme: dict[str, str]) -> str:
    routes = [f'M90 110H290C370 110 370 {y} 440 {y}H520C600 {y} 600 110 660 110H720' for y in (46, 110, 174)]
    body = [wire(route, theme) for route in routes]
    body += [dot(route, 6, theme, begin=-index * 2) for index, route in enumerate(routes)]
    body += [
        box(24, 110, 130, 'Message', theme),
        box(210, 110, 130, 'Planner', theme, accent=True),
        *(box(430, y, 110, 'Agent', theme) for y in (46, 110, 174)),
        box(666, 110, 110, 'Reply', theme),
    ]
    return sheet(800, 220, 'A planner sends each message to the right agent, which replies', theme, '', body)


for theme_name, palette in THEMES.items():
    for picture, draw in (('banner', banner), ('boq-agent', invoice_flow), ('agentframe', supervisor_flow)):
        (ASSETS / f'{picture}-{theme_name}.svg').write_text(draw(palette), encoding='utf-8')
