"""1080 × 1920 flat-ink stage. Stroke weights are in output pixels at 1080p."""

from functools import lru_cache
from html import escape
from math import cos, hypot, pi, radians, sin, sqrt
from random import Random

import cv2
import numpy as np
import resvg_py
from PIL import Image

W, H = 1080, 1920
INK = '#1d1b2e'
SKIN, CHEEK, NOSE, HAIR = '#f2a195', '#e46978', '#de4d5c', '#5a3a29'
GOLD, BRASS, RED, BLUE = '#edc24d', '#cf9e32', '#df4f55', '#3964ba'
WHITE, IVORY, PINK = '#ffffff', '#faf6ee', '#f2a4b2'
GRASS, FAR, GREEN = '#6db15a', '#88be70', '#559646'
PAPER, WOOD, STEEL, SLATE = '#f5e7c4', '#a8693c', '#75829e', '#424b63'
PALETTES = {
    'rose': ('#99b8ef', '#f0a2b8', '#f7b9b5'),
    'peach': ('#efacae', '#f4aaa5', '#ffd494'),
    'lemon': ('#ffc574', '#f7adb9', '#f9c9ae'),
    'dusk': ('#839dde', '#bba2da', '#e9abc4'),
    'oat': ('#d8cbbf', '#ffd3a1', '#f7d5a3'),
}


def cat(items):
    return items if isinstance(items, str) else ''.join(items)


def g(items, x=0, y=0, s=1, r=0, flip=1, opacity=1):
    if abs(s) < 0.0001 or opacity <= 0:
        return ''
    return (
        f'<g transform="translate({x:.2f} {y:.2f}) rotate({r:.2f}) scale({s * flip:.5f} {s:.5f})" '
        f'opacity="{opacity:.3f}">{cat(items)}</g>'
    )


def put(items, x=0, y=0, s=1, r=0, flip=1, weight=5.4):
    """Place a principal actor. Nested shapes inherit its compensated outline."""
    return g(
        f'<g stroke-width="{weight / max(0.001, abs(s)):.3f}">{cat(items)}</g>', x, y, s, r, flip
    )


def paint(fill, stroke, w):
    width = '' if w is None else f' stroke-width="{w:.2f}"'
    return f'fill="{fill}" stroke="{stroke}"{width}'


def p(d, c='none', stroke=INK, w=None):
    return f'<path d="{d}" {paint(c, stroke, w)}/>'


def line(d, w=None, c=INK):
    return p(d, 'none', c, w)


def oval(x, y, rx, ry, c, stroke=INK, w=None):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" {paint(c, stroke, w)}/>'


def dot(x, y, a, c, stroke='none', w=None):
    return oval(x, y, a, a, c, stroke, w)


def box(x, y, w, h, c, r=0, stroke=INK, sw=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {paint(c, stroke, sw)}/>'


def text(x, y, words, size, c=INK, font='Songti SC', weight=900):
    return (
        f'<text x="{x}" y="{y + 0.33 * size}" fill="{c}" stroke="none" text-anchor="middle" '
        f'font-size="{size}" font-weight="{weight}" font-family="{font}, STHeiti, sans-serif">{escape(str(words))}</text>'
    )


def star(x, y, a, c=WHITE, stroke=INK):
    return g(p('M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z', c, stroke, 2.4), x, y, a / 20)


@lru_cache(256)
def ticks(x, y, rx, ry, count, size, seed=7, c=INK, w=2.1, angle=90, spread=40):
    rng = Random(seed)
    parts = []
    for i in range(count):
        a = rng.random() * 2 * pi
        r = sqrt(rng.random())
        length = size * rng.uniform(0.6, 1.38)
        d = radians(angle + rng.uniform(-spread, spread))
        parts.append(
            f'M{x + r * rx * cos(a):.1f} {y + r * ry * sin(a):.1f}l{length * cos(d):.1f} {length * sin(d):.1f}'
        )
    return line(' '.join(parts), w, c)


def eye(x, y, r=36, dx=0, dy=0, lid=0, close=False, pupil=0.33, skin=SKIN, shine=False):
    """Gaze is normalized. Drop a straight lid for a deadpan, enlarge pupils for a reveal."""
    if close:
        return line(f'M{x - r} {y} q{r} 9 {2 * r} 0')
    radius = pupil * r
    free = max(0, r - radius - 3)
    amp = free / max(1, hypot(dx, dy))
    xx, yy = x + dx * amp, y + dy * amp
    o = dot(x, y, r, WHITE, INK) + dot(xx, yy, radius, INK)
    if shine:
        o += dot(xx + radius * 0.38, yy - radius * 0.46, radius * 0.21, WHITE)
    if lid > 0:
        h = y - r + lid * r
        half = r * sqrt(max(0, 1 - (lid - 1) ** 2)) + 4
        o += box(x - r - 4, y - r - 5, 2 * r + 8, h - y + r + 5, skin, 0, 'none')
        o += line(f'M{x - half} {h} Q{x} {h + 5} {x + half} {h}')
    return o


@lru_cache(64)
def sky(style='rose', cx=540, cy=1200, rays=0.16):
    a, b, c = PALETTES[style]
    bg = (
        f'<defs><linearGradient id="onlySky" gradientUnits="userSpaceOnUse" x1="0" y1="-800" x2="0" y2="2720">'
        f'<stop offset="0" stop-color="{a}"/><stop offset=".38" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>'
        '</linearGradient></defs>' + box(-1600, -1680, 4300, 5500, 'url(#onlySky)', 0, 'none')
    )
    if rays:
        bg += g(
            [g(p('M0 0 L4200 0 L4164 548Z', WHITE, 'none'), r=i * 15) for i in range(24)],
            cx,
            cy,
            opacity=rays,
        )
    return bg


@lru_cache(32)
def meadow(horizon=1310, style='rose', ground=GRASS, far=FAR, seed=42):
    y = horizon
    hills = p(
        f'M-900 {y + 50} Q-380 {y - 338} 286 {y - 54} Q628 {y - 206} 896 {y - 39} Q1310 {y - 203} 2010 {y - 143} V2280 H-900Z',
        far,
    )
    grass = box(-1300, y, 3800, 2130, ground)
    rng = Random(seed)
    marks = []
    for _ in range(23):
        x, yy = rng.randint(-216, 1300), rng.randint(y + 57, 2058)
        marks.append(
            g(
                line('M-12 -14 L0 4 L10 -16 M0 -16 V0', 4.1, GREEN if ground == GRASS else '#b58945'),
                x,
                yy,
                rng.uniform(0.52, 1.23),
            )
        )
    return sky(style, 540, y) + hills + grass + cat(marks)


def camera(content, x=540, y=960, zoom=1, tilt=0):
    return g(g(content, -x, -y), 540, 960, zoom, tilt)


def render(content, width=W):
    height = round(H * width / W)
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 1080 1920" '
        f'stroke-linecap="round" stroke-linejoin="round" stroke-width="5.4">{content}</svg>'
    )
    raw = resvg_py.svg_to_bytes(svg_string=doc)
    im = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 4 and im[:, :, 3].min() != 255:
        raise ValueError('The camera uncovered a transparent edge')
    return Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGRA2RGB))
