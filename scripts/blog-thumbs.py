#!/usr/bin/env python3
"""Draws the 3:2 picture each guide shows on the blog page.

The diagrams inside the posts are mostly words, which turn to mush at
thumbnail size, so every post gets its own small night-road scene here.

New post: add an entry to SCENES (post slug: drawing), then run
  python3 scripts/blog-thumbs.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'img', 'blog-thumbs')
INK, INK2, PANEL, IVORY, BRASS, BRASSD, SLATE = '#0f1722', '#142031', '#1d3049', '#f6f2ea', '#e8a33d', '#c9832a', '#94a3b8'
GLASS, ROAD, GREEN, RED, BLUE = '#33506f', '#1a2432', '#1f6b45', '#d9534a', '#5b8fd6'


def rect(x, y, w, h, fill, r=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def circ(x, y, r, fill, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def path(d, fill='none', stroke=None, w=0, extra=''):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def g(inner, tf):
    return f'<g transform="{tf}">{inner}</g>'


HILLS = path('M0 300 C90 220 170 250 260 226 C360 196 440 250 540 222 C620 204 680 232 720 220 V360 H0Z', '#182739') + path('M0 320 C120 270 220 300 330 276 C460 250 560 296 720 268 V360 H0Z', '#1c2d42')


def glow(x, y, r=130, o=.3):
    return ''.join(circ(x, y, r * k, BRASS, f'opacity="{o * f:.3f}"') for k, f in ((1, .28), (.72, .34), (.44, .5)))


def road(y=338, lane=True):
    s = rect(0, 0, 720, 480, INK) + HILLS + rect(0, y, 720, 480 - y, ROAD) + rect(0, y, 720, 5, '#3b4a5e')
    return s + (''.join(rect(30 + i * 150, 440, 80, 7, BRASS, 3) for i in range(5)) if lane else '')


def wheel(x, y, r=25):
    return circ(x, y, r, '#0a0f17') + circ(x, y, r * .52, SLATE) + circ(x, y, r * .18, INK)


def car(x, y, s=1, c=IVORY, flip=False, hood=False, wheels=True, tf=''):
    """Side view, nose to the right; (x, y) is the ground under its middle."""
    b = path('M-132 -30 C-134 -62 -120 -72 -92 -76 L-58 -116 C-52 -122 -44 -124 -36 -124 H26 C36 -124 42 -121 48 -114 L78 -78 L118 -68 C132 -64 136 -54 134 -30 Z', c)
    b += path('M-74 -78 L-48 -108 H-12 V-78Z', GLASS) + path('M0 -78 V-108 H28 L56 -78Z', GLASS) + rect(-132, -40, 266, 8, INK, 0, 'opacity=".18"')
    b += rect(118, -60, 16, 11, '#ffe2a6', 4) + rect(-134, -62, 12, 14, RED, 3)
    if hood:
        b += path('M74 -80 L126 -132', stroke=c, w=9) + path('M78 -78 L120 -68', stroke=INK, w=8)
    if wheels:
        b += wheel(-78, -25) + wheel(82, -25)
    return g(b, f'translate({x} {y}) {tf} scale({-s if flip else s} {s})')


def flatbed(x, y, s=1, load='', beacon=True):
    """Flatbed, cab to the right; the deck top sits at -84."""
    b = (glow(150, -196, 120, .5) if beacon else '') + rect(-220, -84, 330, 18, BRASS, 4) + rect(-200, -66, 390, 18, '#3b4a5e')
    b += path('M112 -40 V-176 C112 -184 118 -190 126 -190 H176 C186 -190 192 -186 196 -178 L222 -118 L238 -110 V-40Z', IVORY) + path('M134 -170 H172 L196 -118 H134Z', GLASS)
    b += rect(140, -204, 46, 14, BRASS, 6) + rect(226, -84, 14, 14, '#ffe2a6', 4) + wheel(-140, -27, 27) + wheel(-78, -27, 27) + wheel(180, -27, 27)
    return g(b + load, f'translate({x} {y}) scale({s})')


def wrecker(x, y, s=1):
    b = glow(80, -196, 120, .5) + rect(-150, -96, 200, 50, BRASS, 6) + path('M-20 -96 L-140 -168', stroke=IVORY, w=12) + path('M-140 -168 V-70', stroke=SLATE, w=4) + path('M-150 -50 H-222 V-34', stroke=SLATE, w=11)
    b += path('M46 -40 V-176 C46 -184 52 -190 60 -190 H110 C120 -190 126 -186 130 -178 L156 -118 L172 -110 V-40Z', IVORY) + path('M68 -170 H106 L130 -118 H68Z', GLASS) + rect(74, -204, 46, 14, BRASS, 6) + wheel(-80, -27, 27) + wheel(114, -27, 27)
    return g(b, f'translate({x} {y}) scale({s})')


def sign(x, y, inner, w=150, h=86, fill=GREEN):
    return rect(x + w / 2 - 5, y + h, 10, 346 - y - h, '#4a5a70') + rect(x, y, w, h, fill, 10, f'stroke="{IVORY}" stroke-width="4"') + inner


def txt(x, y, t, s=40, fill=IVORY):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="{s}" fill="{fill}">{t}</text>'


def fence(x0, x1, top=170, bottom=344):
    b = ''.join(path(f'M{x} {bottom} V{top}', stroke='#4a5a70', w=5) for x in range(x0, x1 + 1, 80))
    n = range(x0, x1, 20)
    return b + ''.join(path(f'M{x} {bottom} L{min(x + 174, x1)} {bottom - min(174, x1 - x)} M{x} {top} L{min(x + 174, x1)} {top + min(174, x1 - x)}', stroke='#4a5a70', w=1.5, extra='opacity=".6"') for x in n) + path(f'M{x0} {top} H{x1}', stroke='#4a5a70', w=6)


def pin(x, y, s=1, fill=BRASS):
    return g(path('M0 0 C-34 -44 -48 -62 -48 -88 A48 48 0 0 1 48 -88 C48 -62 34 -44 0 0Z', fill) + circ(0, -88, 19, INK), f'translate({x} {y}) scale({s})')


def tag(x, y, s=1, rot=-10):
    b = path('M-96 0 L-52 -46 H96 A10 10 0 0 1 106 -36 V36 A10 10 0 0 1 96 46 H-52Z', BRASS) + circ(-56, 0, 11, INK) + path('M52 -18 C40 -30 12 -26 14 -9 C16 6 50 -2 52 14 C52 30 22 30 10 18 M31 -34 V34', stroke=INK, w=9)
    return g(b, f'translate({x} {y}) rotate({rot}) scale({s})')


def steam(x, y):
    return ''.join(circ(x + a, y + b, r, IVORY, f'opacity="{o}"') for a, b, r, o in ((0, 0, 24, .5), (22, -40, 32, .38), (-8, -84, 40, .26), (34, -128, 46, .15)))


def bike(x, y, s=1):
    b = wheel(-74, -34, 34) + wheel(78, -34, 34) + path('M-74 -34 L-30 -72 H30 L78 -34 M30 -72 L52 -120 H34 M-30 -72 L-4 -34 H30 L30 -72', stroke=IVORY, w=9) + path('M-84 -86 C-60 -96 -30 -92 -14 -84 L34 -98 C44 -86 40 -72 24 -68 H-40Z', BRASS) + rect(-20, -66, 48, 34, SLATE, 8) + circ(62, -108, 11, '#ffe2a6')
    return g(b, f'translate({x} {y}) scale({s})')


BOLT = path('M14 -62 L-30 8 H-4 L-14 62 L32 -12 H6Z', BRASS)
CAN = rect(-52, -124, 104, 124, RED, 12) + path('M-24 -124 V-146 H22 V-124', stroke=RED, w=14) + path('M40 -120 L78 -158', stroke=SLATE, w=14) + path('M-26 -92 L26 -32 M26 -92 L-26 -32', stroke=INK, w=8, extra='opacity=".35"')
KEY = circ(0, 0, 26, 'none', f'stroke="{BRASS}" stroke-width="12"') + path('M26 0 H96 M72 0 V22 M94 0 V26', stroke=BRASS, w=12)

SCENES = {
    'car-towed-can-you-leave-it': road(lane=False) + glow(150, 110, 120, .5) + fence(0, 720) + car(330, 420, 1.35, '#a9b4c2') + tag(560, 150, 1.05),
    'find-out-where-car-was-towed': road(lane=False) + rect(110, 398, 480, 5, IVORY, 0, 'opacity=".5"') + ''.join(path(f'M{x} 400 l-40 78', stroke=IVORY, w=5, extra='opacity=".5"') for x in (110, 590)) + car(350, 412, 1.3, 'none', wheels=False).replace('fill="none"', f'fill="none" stroke="{SLATE}" stroke-width="5" stroke-dasharray="14 11"', 1).replace(f'fill="{GLASS}"', 'fill="none"').replace(f'fill="{RED}"', 'fill="none"').replace('fill="#ffe2a6"', 'fill="none"') + glow(350, 170, 120, .4) + pin(350, 268, 1.35),
    'ran-out-of-gas-i80': road() + sign(60, 130, txt(135, 188, '80', 46), fill='#27518c') + car(330, 420, 1.15) + g(CAN, 'translate(590 420) scale(1.1)'),
    'flatbed-vs-wheel-lift-tow': rect(0, 0, 720, 480, INK) + rect(0, 212, 720, 28, ROAD) + rect(0, 452, 720, 28, ROAD) + rect(0, 238, 720, 4, BRASS) + flatbed(360, 216, .95, car(-62, -84, .92)) + wrecker(480, 456, .95) + car(170, 440, .95, tf='rotate(-7)'),
    'long-distance-towing-cost-how-it-works': rect(0, 0, 720, 480, INK) + path('M0 330 L130 170 L220 262 L350 110 L500 280 L600 190 L720 310 V400 H0Z', '#1c2d42') + path('M316 150 L350 110 L388 153 L352 170Z', IVORY, extra='opacity=".7"') + rect(0, 366, 720, 114, ROAD) + path('M96 150 C230 40 470 40 622 140', stroke=BRASS, w=6, extra='stroke-dasharray="4 18"') + pin(96, 168, .62) + pin(622, 160, .62) + flatbed(350, 448, 1.02, car(-62, -84, .95)),
    'rv-box-truck-breakdown-i80': road() + rect(40, 160, 330, 216, IVORY, 18) + path('M364 216 H402 L446 288 V376 H364Z', IVORY) + path('M376 232 H398 L424 288 H376Z', GLASS) + rect(76, 200, 84, 56, GLASS, 8) + rect(196, 200, 84, 56, GLASS, 8) + rect(40, 284, 406, 20, BRASSD) + rect(304, 206, 44, 160, '#e4dccd', 6) + wheel(120, 378, 32) + wheel(394, 378, 32)
        + rect(490, 190, 190, 176, SLATE, 6) + path('M676 246 H720 V366 H676Z', BRASS) + wheel(550, 378, 30) + wheel(700, 378, 30),
    'highway-12-breakdown-where-to-pull-off': rect(0, 0, 720, 480, INK) + HILLS + rect(0, 282, 720, 198, '#22372f') + path('M340 282 H380 L640 480 H80Z', ROAD) + ''.join(path(d, BRASS) for d in ('M357 296 h6 l2 24 h-10Z', 'M354 340 h12 l4 40 h-20Z', 'M348 406 h24 l6 74 h-36Z')) + sign(500, 116, txt(570, 188, '12', 58), 140, 100) + circ(208, 390, 13, RED) + circ(258, 390, 13, RED) + rect(186, 340, 96, 58, SLATE, 12) + rect(200, 322, 68, 34, GLASS, 8) + circ(204, 382, 9, RED) + circ(264, 382, 9, RED) + rect(194, 396, 18, 18, '#0a0f17') + rect(256, 396, 18, 18, '#0a0f17'),
    'broke-down-carquinez-benicia-bridge': rect(0, 0, 720, 480, INK) + path('M0 300 C140 262 260 300 420 270 S640 260 720 280 V480 H0Z', '#182739') + rect(0, 404, 720, 76, '#17324a') + path('M0 180 Q95 330 190 90 Q360 420 530 90 Q625 330 720 180', stroke=SLATE, w=6) + ''.join(path(f'M{x} {y} V340', stroke=SLATE, w=2.5) for x, y in ((40, 240), (80, 250), (120, 226), (160, 160), (230, 184), (270, 238), (310, 262), (360, 268), (410, 262), (450, 238), (490, 184), (560, 160), (600, 226), (640, 250), (680, 240)))
        + rect(180, 80, 20, 400, BRASSD) + rect(520, 80, 20, 400, BRASSD) + rect(0, 338, 720, 26, '#3b4a5e') + glow(280, 300, 70, .5) + car(360, 340, .74),
    'flat-tire-i80-spare-or-tow': rect(0, 0, 720, 480, INK) + rect(0, 392, 720, 88, ROAD) + path('M0 130 C120 110 210 100 300 104 C420 108 600 150 720 170 V330 H560 A200 200 0 0 0 162 330 H0Z', IVORY) + rect(0, 210, 720, 9, SLATE, 0, 'opacity=".5"') + path('M180 300 A180 180 0 1 1 540 300 C542 350 566 380 574 396 H146 C154 380 178 350 180 300Z', '#0a0f17') + circ(360, 290, 108, SLATE) + circ(360, 290, 84, '#5f6f84') + ''.join(circ(360, 290, 1, 'none') + rect(350, 214, 20, 60, SLATE, 8, f'transform="rotate({a} 360 290)"') for a in range(0, 360, 72)) + circ(360, 290, 22, INK),
    'locked-keys-in-car-fairfield': rect(0, 0, 720, 480, INK) + path('M0 250 C40 240 60 236 90 226 L210 90 C222 78 236 74 254 74 H640 C660 74 690 76 720 84 V480 H0Z', IVORY) + path('M150 226 L246 112 H462 V226Z', GLASS) + path('M492 226 V112 H720 V226Z', GLASS) + rect(472, 100, 10, 380, SLATE) + rect(380, 268, 72, 20, SLATE, 10) + g(glow(40, 0, 90, .6) + KEY, 'translate(270 170) scale(1.05)'),
    'broke-down-cordelia-junction': rect(0, 0, 720, 480, INK) + HILLS + rect(0, 320, 720, 160, '#17271f') + path('M-20 420 C180 400 260 300 420 260 S640 200 760 210', stroke=ROAD, w=62) + path('M-20 300 C160 300 300 360 420 390 S640 440 760 430', stroke='#26344a', w=70) + path('M-20 300 C160 300 300 360 420 390 S640 440 760 430', stroke=BRASS, w=5, extra='stroke-dasharray="26 24"') + sign(470, 70, txt(520, 124, '80', 38) + txt(622, 124, '680', 38), 200, 80) + glow(230, 290, 80, .5) + car(250, 356, .8, tf='rotate(13)'),
    'tow-cost-solano-county': road() + wrecker(330, 420, 1.18) + tag(560, 120, 1.15),
    'car-overheating-i80-vaca-grade': road() + path('M0 338 L720 250 V480 H0Z', ROAD) + car(330, 372, 1.25, hood=True, tf='rotate(-7)') + steam(500, 196),
    'car-wont-start-fairfield': road(lane=False) + rect(0, 120, 230, 220, '#22334a') + path('M-20 130 L110 50 L250 130Z', '#2b4059') + rect(40, 190, 150, 150, '#1a2738') + car(360, 420, 1.3, hood=True) + glow(610, 170, 90, .5) + g(BOLT, 'translate(610 170) scale(1.15)'),
    'motorcycle-towing-fairfield': road() + flatbed(360, 424, 1.3, bike(-60, -84, .92) + path('M-108 -84 L-60 -150 M4 -84 L-44 -150', stroke=RED, w=5)),
    'stuck-in-ditch-mud-winch-out': rect(0, 0, 720, 480, INK) + HILLS + path('M0 300 H330 C380 300 390 420 470 424 H640 C680 424 690 380 720 370 V480 H0Z', '#3a3226') + rect(0, 296, 330, 10, '#4a5a70') + wrecker(180, 298, .82) + path('M76 226 L430 340', stroke=SLATE, w=4) + car(520, 418, 1.02, tf='rotate(17)') + path('M420 424 H660', stroke='#584a35', w=20),
    'tesla-ev-towing-guide': road() + rect(560, 190, 76, 210, IVORY, 14) + rect(574, 208, 48, 56, INK, 6) + g(BOLT, 'translate(598 236) scale(.34)') + path('M562 300 C500 300 520 400 470 364', stroke=BRASS, w=8) + glow(598, 230, 100, .35) + car(320, 420, 1.3) + g(BOLT, 'translate(330 340) scale(.42)'),
    'car-towed-parking-lot-california': road(lane=False) + sign(70, 96, txt(120, 164, 'P', 66), 100, 90, '#27518c') + ''.join(path(f'M{x} 400 l-50 80', stroke=IVORY, w=5, extra='opacity=".45"') for x in (130, 310, 490, 670)) + flatbed(400, 416, 1.12, car(-62, -84, .92, SLATE)),
    'roadside-assistance-fairfield-vs-tow': road() + car(160, 420, 1.02, hood=True) + car(560, 420, 1.02, SLATE, flip=True, hood=True) + path('M262 340 C300 250 410 250 458 340', stroke=RED, w=8) + path('M262 346 C310 300 400 300 458 346', stroke=BRASS, w=8) + glow(360, 200, 90, .5) + g(BOLT, 'translate(360 190) scale(.95)'),
    'towed-chp-solano-county-impound': road() + circ(212, 226, 74, RED, 'opacity=".22"') + circ(280, 226, 74, BLUE, 'opacity=".28"') + car(260, 420, 1.35, '#0a0f17') + rect(192, 318, 140, 70, IVORY, 4) + rect(206, 236, 38, 16, RED, 5) + rect(246, 236, 38, 16, BLUE, 5) + path('M262 330 l7 14 l16 2 l-12 11 l3 16 l-14 -8 l-14 8 l3 -16 l-12 -11 l16 -2Z', BRASS) + car(610, 420, .98, SLATE),
    'accident-i80-fairfield-what-to-do': road() + sign(500, 70, txt(590, 130, 'EXIT', 44), 180, 92) + car(190, 420, 1.12, SLATE) + car(478, 420, 1.12, IVORY) + ''.join(path(d, stroke=BRASS, w=8) for d in ('M332 290 L332 246', 'M300 300 L276 262', 'M364 300 L390 262')) + path('M328 346 l16 14 l-14 16 l18 16', stroke=INK, w=6),
    'tule-fog-i80-solano-county': rect(0, 0, 720, 480, '#26313f') + rect(0, 338, 720, 142, '#1e2835') + ''.join(rect(30 + i * 150, 440, 80, 7, BRASS, 3) for i in range(5)) + car(320, 420, 1.2, '#8d99a8') + path('M476 350 L720 300 V440 L476 372Z', '#ffe2a6', extra='opacity=".28"') + glow(478, 354, 60, .7)
        + ''.join(rect(-40, y, 800, h, '#c9d3de', h / 2, f'opacity="{o}"') for y, h, o in ((90, 60, .16), (170, 80, .26), (262, 70, .36), (330, 44, .26), (396, 40, .2))),
}

os.makedirs(OUT, exist_ok=True)
for slug, art in SCENES.items():
    with open(os.path.join(OUT, f'{slug}.svg'), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 480" width="720" height="480">{art}</svg>\n')
print(f'Wrote {len(SCENES)} blog thumbnails.')
