#!/usr/bin/env python3
"""Draws the 3:2 picture each guide shows on the blog page.

The diagrams inside the posts are mostly words, which turn to mush at
thumbnail size, so most posts get their own small scene here. A few diagrams
already are pictures: those are cropped, with the words removed (CROPS).

New post: add an entry to SCENES or CROPS, then run
  python3 scripts/blog-thumbs.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'public', 'blog')
OUT = os.path.join(SRC, 'thumbs')
BG, BOX, TOP, EDGE, CYAN, STEEL, ICE = '#0B1520', '#0F2330', '#12303F', '#2C4A57', '#4FD1E9', '#7C93A6', '#CFE0E8'
AMBER, RED, FLOOR, SHELF, DARK = '#F2A93B', '#E0654F', '#0E1C2E', '#2F6E80', '#0A1620'


def rect(x, y, w, h, fill=BOX, r=0, stroke=None, sw=4, extra=''):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s} {extra}/>'


def circ(x, y, r, fill='none', stroke=None, sw=4, extra=''):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{s} {extra}/>'


def path(d, stroke=None, w=6, fill='none', extra=''):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def g(inner, tf):
    return f'<g transform="{tf}">{inner}</g>'


def txt(x, y, t, s=40, fill=CYAN):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-weight="700" font-size="{s}" fill="{fill}">{t}</text>'


def base(glow=CYAN, gx=360):
    return rect(0, 0, 720, 480, BG) + ''.join(f'<ellipse cx="{gx}" cy="0" rx="{a}" ry="{b}" fill="{glow}" opacity=".05"/>' for a, b in ((420, 260), (320, 200), (220, 140))) + rect(0, 410, 720, 70, FLOOR) + rect(0, 408, 720, 4, '#1E3450')


def flake(x, y, r=26, c=CYAN, w=5):
    arm = f'M0 0 V{-r} M{-r * .28:.0f} {-r * .85:.0f} L0 {-r * .55:.0f} L{r * .28:.0f} {-r * .85:.0f}'
    return g(''.join(g(path(arm, c, w), f'rotate({a})') for a in range(0, 360, 60)), f'translate({x} {y})')


def drop(x, y, s=1, c=CYAN):
    return g(path('M0 -30 C16 -8 22 2 22 13 A22 22 0 0 1 -22 13 C-22 2 -16 -8 0 -30Z', fill=c), f'translate({x} {y}) scale({s})')


def puddle(x, y, w=1):
    return g(f'<ellipse cx="0" cy="0" rx="{130 * w}" ry="20" fill="{CYAN}" opacity=".45"/><ellipse cx="-20" cy="-3" rx="{74 * w}" ry="8" fill="{ICE}" opacity=".45"/>', f'translate({x} {y})')


def cooler(x, y, s=1, lit=True, stock=True, temp='38°', tc=CYAN, edge=EDGE):
    """Glass-door reach-in, 210 wide by 330 tall; (x, y) is its floor center."""
    b = rect(-105, -330, 210, 322, BOX, 14, edge, 5) + rect(-93, -318, 186, 42, TOP, 7) + rect(4, -311, 78, 28, DARK, 6, tc, 2.5) + txt(43, -290, temp, 20, tc)
    b += rect(-88, -264, 176, 206, '#17394A' if lit else '#0C1A26', 6, edge, 3)
    for i in range(3):
        yy = -198 + i * 66
        if stock:
            b += ''.join(rect(-74 + k * 38, yy - 38, 25, 36, SHELF if lit else '#17303D', 4) for k in range(4))
        b += rect(-86, yy, 172, 4, edge)
    b += rect(74, -188, 9, 62, CYAN if lit else STEEL, 4) + rect(-93, -46, 186, 30, DARK, 5) + ''.join(path(f'M{-74 + k * 21} -39 v16', edge, 4) for k in range(8))
    return g(b, f'translate({x} {y}) scale({s})')


def chest(x, y, s=1, fill=True):
    """Ice machine head on its bin, 230 wide by 320 tall."""
    b = rect(-115, -320, 230, 132, BOX, 14, EDGE, 5) + rect(-93, -300, 104, 14, TOP, 6) + ''.join(path(f'M{-88 + k * 22} -262 v44', EDGE, 6) for k in range(9)) + circ(76, -293, 7, CYAN)
    b += rect(-115, -182, 230, 174, BOX, 14, EDGE, 5) + rect(-92, -160, 184, 118, DARK, 8, EDGE, 3)
    if fill:
        b += ''.join(g(rect(-15, -15, 30, 30, '#8FD9E8', 6, ICE, 2, 'opacity=".9"'), f'translate({a} {c}) rotate({r})') for a, c, r in ((-68, -62, 8), (-32, -60, -12), (4, -62, 20), (40, -60, -6), (72, -64, 14), (-50, -92, -18), (-14, -94, 10), (24, -92, -10), (58, -96, 22), (-30, -122, 14), (8, -124, -8)))
    return g(b, f'translate({x} {y}) scale({s})')


def thermo(x, y, level, c, s=1):
    b = rect(-20, -150, 40, 180, DARK, 20, ICE, 6) + circ(0, 46, 36, c, ICE, 6) + rect(-8, 30 - level, 16, level + 12, c, 8) + ''.join(path(f'M34 {-126 + k * 32} h18', STEEL, 5) for k in range(5))
    return g(b, f'translate({x} {y}) scale({s})')


def clipboard(x, y, s=1, n=4):
    b = rect(-100, -140, 200, 280, TOP, 14, EDGE, 5) + rect(-42, -158, 84, 36, CYAN, 9)
    for i in range(n):
        yy = -80 + i * 54
        b += rect(-74, yy - 16, 32, 32, DARK, 6, CYAN, 3) + path(f'M-66 {yy} l7 8 l12 -15', CYAN, 5) + rect(-24, yy - 6, (94, 72, 86, 60)[i], 12, EDGE, 6)
    return g(b, f'translate({x} {y}) scale({s})')


def walkin(x, y, s=1, ajar=False, sign=None, c=CYAN):
    b = rect(-190, -310, 380, 310, BOX, 10, EDGE, 5) + ''.join(path(f'M{k} -306 V-4', EDGE, 3) for k in (-120, 130))
    if ajar:
        b += rect(-92, -262, 184, 262, '#8FD9E8', 4, extra='opacity=".8"') + ''.join(rect(-80, -210 + k * 62, 160, 7, SHELF) + rect(-66, -244 + k * 62, 34, 34, SHELF, 4) + rect(-22, -238 + k * 62, 40, 28, SHELF, 4) for k in range(4)) + path('M92 -262 L214 -286 V26 L92 0Z', EDGE, 5, TOP) + rect(190, -150, 9, 60, CYAN, 4)
    else:
        b += rect(-92, -262, 184, 262, TOP, 6, EDGE, 5) + rect(-52, -222, 104, 74, DARK, 6, EDGE, 3) + rect(60, -140, 12, 66, STEEL, 6) + ''.join(rect(-102, yy, 20, 30, STEEL, 4) for yy in (-236, -56))
    if sign:
        b += txt(0, -170, sign, 44, c)
    return g(b, f'translate({x} {y}) scale({s})')


def gust(x, y, c=CYAN, n=3):
    return ''.join(path(f'M{x} {y + i * 36} q26 -18 52 0 t52 0', c, 7) for i in range(n))


BOLT = path('M14 -62 L-30 8 H-4 L-14 62 L32 -12 H6Z', fill=AMBER)
WRENCH = path('M-14 90 V-20 C-46 -34 -48 -80 -20 -98 V-58 H20 V-98 C48 -80 46 -34 14 -20 V90 A14 14 0 0 1 -14 90Z', fill=CYAN)
CYCLE = path('M-150 40 A156 156 0 0 1 96 -124', CYAN, 13) + path('M100 -170 L108 -118 L56 -116', CYAN, 13) + path('M150 -40 A156 156 0 0 1 -96 124', CYAN, 13) + path('M-100 170 L-108 118 L-56 116', CYAN, 13)
MOON = circ(600, 96, 42, ICE) + circ(582, 84, 38, BG) + ''.join(circ(a, b, 3, ICE) for a, b in ((90, 80), (190, 50), (470, 60), (660, 200), (60, 210)))


def cube(x, y, s, cloudy):
    b = path('M0 -110 L104 -56 V60 L0 116 L-104 60 V-56Z', ICE, 7, '#7E98A6' if cloudy else '#1E5162') + path('M-104 -56 L0 -2 L104 -56 M0 -2 V116', ICE, 7)
    if cloudy:
        b += ''.join(circ(a, c, r, ICE, extra='opacity=".6"') for a, c, r in ((-50, 30, 18), (-22, 62, 12), (46, 24, 20), (70, 50, 10), (30, 70, 13), (-70, -4, 10), (0, -56, 16), (34, -48, 9), (-34, -62, 8)))
    else:
        b += path('M-76 -24 V34 M34 24 L74 2', '#CFF5FC', 8)
    return g(b, f'translate({x} {y}) scale({s})')


SCENES = {
    'commercial-cooler-leaking-water': base() + puddle(380, 424, 2) + cooler(330, 412, 1.12) + drop(500, 260, .8) + drop(500, 340, 1.1) + path('M448 372 H500', STEEL, 10),
    'commercial-cooler-making-noise': base() + cooler(360, 412, 1.12) + ''.join(path(f'M{360 + d * a} {250 - h} Q{360 + d * (a + h * .55):.0f} 250 {360 + d * a} {250 + h}', CYAN, 10, extra=f'opacity="{o}"') for d in (1, -1) for a, h, o in ((150, 36, 1), (188, 66, .7), (226, 96, .4))),
    'commercial-cooler-running-nonstop': base() + cooler(360, 412, 1.0) + g(CYCLE, 'translate(360 244) scale(1.28)'),
    'commercial-freezer-not-freezing': base(AMBER) + cooler(270, 412, 1.12, temp='24°', tc=AMBER) + thermo(520, 250, 120, AMBER, 1.15) + flake(620, 120, 40, STEEL, 7) + path('M588 156 L652 84', RED, 9),
    'commercial-ice-machine-cleaning-schedule': base() + chest(270, 412, 1.16) + g(rect(-44, -60, 88, 150, CYAN, 16) + rect(-20, -92, 40, 36, STEEL, 4) + path('M-52 -100 H24 L36 -84 H-20', ICE, 16) + rect(-30, -14, 60, 60, BG, 8, extra='opacity=".35"'), 'translate(560 318)') + ''.join(circ(a, b, r, ICE, extra='opacity=".75"') for a, b, r in ((478, 206, 6), (456, 186, 5), (460, 222, 5), (436, 204, 7), (430, 172, 4), (430, 236, 4))),
    'commercial-ice-machine-installation': base() + chest(330, 412, 1.16) + g(WRENCH, 'translate(570 250) rotate(28) scale(1.35)') + path('M30 150 H140 V220 H196', CYAN, 12) + drop(66, 214, .9),
    'commercial-refrigeration-maintenance-checklist': base() + cooler(210, 412, 1.12) + clipboard(500, 252, 1.12),
    'display-case-not-cooling': base(AMBER) + rect(70, 110, 420, 300, BOX, 16, EDGE, 6) + rect(70, 110, 420, 50, TOP, 14) + rect(96, 176, 368, 170, '#17394A', 6) + ''.join(rect(96, 224 + k * 60, 368, 6, EDGE) + ''.join(rect(112 + j * 44, 190 + k * 60, 30, 32, SHELF, 4) for j in range(8)) for k in range(3)) + thermo(590, 262, 130, RED, 1.2) + ''.join(path(f'M{x} 96 q-14 -18 0 -36 t0 -36', AMBER, 7) for x in (190, 280, 370)),
    'emergency-refrigeration-repair-when-to-call': base(RED, 300) + MOON + cooler(300, 412, 1.02, temp='52°', tc=RED, edge='#4a3a42') + rect(274, 60, 52, 18, STEEL, 4) + path('M278 60 V40 A22 22 0 0 1 322 40 V60Z', fill=RED) + ''.join(path(d, RED, 7) for d in ('M250 40 L214 26', 'M350 40 L386 26')) + path('M560 236 L640 376 H480Z', AMBER, 14, DARK) + path('M560 284 V326', AMBER, 14) + circ(560, 350, 8, AMBER),
    'ice-machine-cloudy-cubes-hard-water': base() + cube(210, 236, 1.2, False) + cube(510, 236, 1.2, True),
    'ice-machine-not-making-ice': base(AMBER) + chest(360, 412, 1.2, False) + g(circ(0, 0, 40, BG, AMBER, 9) + path('M-26 26 L26 -26', AMBER, 9), 'translate(360 291)'),
    'power-outage-commercial-cooler-food-safety': base(AMBER, 560) + cooler(230, 412, 1.12, False, temp='', tc=STEEL) + g(BOLT, 'translate(560 150) scale(1.5)') + path('M348 380 C420 380 420 330 470 330', STEEL, 10) + rect(470, 308, 46, 44, STEEL, 8) + path('M516 320 H536 M516 340 H536', ICE, 7) + rect(590, 290, 70, 90, TOP, 10, EDGE, 5) + path('M614 320 v20 M636 320 v20', ICE, 6),
    'repair-or-replace-commercial-cooler': base() + cooler(180, 412, 1.0, False, temp='47°', tc=AMBER, edge='#54473a') + cooler(540, 412, 1.0) + g(WRENCH, 'translate(94 210) rotate(-24) scale(.8)') + path('M314 216 H400 M374 188 L404 216 L374 244', CYAN, 12) + path('M406 300 H320 M346 272 L316 300 L346 328', AMBER, 12),
    'walk-in-cooler-door-not-sealing': base() + walkin(290, 412, 1.12, True) + gust(560, 170) + gust(560, 330, AMBER, 2),
    'walk-in-cooler-temperature-health-inspection': base() + walkin(250, 412, 1.06, sign='38°F') + clipboard(570, 270, .92),
    'walk-in-cooler-warming-up-first-hour': base(AMBER) + walkin(270, 412, 1.12, sign='48°F', c=AMBER) + circ(580, 200, 78, DARK, ICE, 11) + path('M580 200 V126 A74 74 0 0 1 580 274Z', fill=AMBER, extra='opacity=".75"') + path('M580 200 V148 M580 200 L612 222', ICE, 9),
}

# Post slug: (diagram, crop x, y, width). Height is two thirds of the width.
CROPS = {
    'display-case-fogging-sweating': ('display-case-fogging', 180, 30, 840),
    'east-texas-summer-heat-refrigeration': ('summer-heat-condenser', 90, 10, 870),
    'prep-table-not-cold': ('prep-table-warm', -40, 75, 720),
    'reach-in-cooler-not-holding-temperature': ('reach-in-failure-points', -110, 40, 820),
    'walk-in-freezer-frost-buildup': ('freezer-frost-map', 390, 40, 780),
    'winter-refrigeration-problems': ('winter-refrigeration', 0, 60, 580),
}

os.makedirs(OUT, exist_ok=True)


def save(slug, box, art):
    with open(os.path.join(OUT, f'{slug}.svg'), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" width="720" height="480">{art}</svg>\n')


for slug, art in SCENES.items():
    save(slug, '0 0 720 480', art)
for slug, (name, x, y, w) in CROPS.items():
    svg = open(os.path.join(SRC, f'{name}.svg')).read()
    inner = re.search(r'<svg\b[^>]*>(.*)</svg>', svg, re.S)[1]
    inner = re.sub(r'<text\b.*?</text>', '', inner, flags=re.S)
    # Numbered dots and the thin lines that tied the words to the drawing.
    inner = re.sub(r'<circle [^>]*r="19" fill="#4FD1E9"/>', '', inner)
    inner = re.sub(r'<g [^>]*stroke-width="2" stroke-dasharray="5 5">.*?</g>', '', inner, flags=re.S)
    inner = re.sub(r'<line [^>]*stroke="(?:#6FD3EF|#F07B3F)" stroke-width="2"/>', '', inner)
    inner = inner.replace('<circle cx="380" cy="500" r="6" fill="#F07B3F"/>', '')
    save(slug, f'{x} {y} {w} {w * 2 / 3:g}', rect(-200, -200, 1700, 1100, BG) + inner)
print(f'Wrote {len(SCENES) + len(CROPS)} blog thumbnails.')
