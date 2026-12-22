"""Fit timed, language-aware captions inside the chosen shot's clear space."""
from collections import defaultdict
from functools import lru_cache
import re
import unicodedata
from PIL import ImageDraw, ImageFont

CJK = re.compile(r"[\u3400-\u9fff]")


def plain(text):
    return ''.join(c for c in unicodedata.normalize('NFKC', text).lower() if c.isalnum())


def chunks(line, tokens):
    """Group spoken words, respecting punctuation in the original script."""
    source = line['text']
    chinese = CJK.search(source)
    positions = [i for i, c in enumerate(source) if c.isalnum()]
    aligned = plain(source) == ''.join(plain(w['w']) for w in tokens)
    group = []
    cursor = 0
    for word in tokens:
        text = word['w'].strip()
        if aligned:
            start = 0 if not cursor else positions[cursor]
            cursor += len(plain(text))
            stop = positions[cursor] if cursor < len(positions) else len(source)
            text = source[start:stop].strip()
        if group and ((chinese and len(''.join(group) + text) > 9)
                      or (not chinese and len(group) >= 3)):
            yield ('' if chinese else ' ').join(group)
            group = []
        group.append(text)
        if re.search(r'[，。？！、：,.!?:；;…—]', text):
            yield ('' if chinese else ' ').join(group)
            group = []
    if group:
        yield ('' if chinese else ' ').join(group)


def captions(data, phrases=None):
    """Optional {line_id: ['手一滑', ...]} must match the spoken characters in order."""
    by_line = defaultdict(list)
    for word in data['words']:
        if plain(word['w']):
            by_line[word['line']].append(word)
    result = []
    for line in data['lines']:
        lid = line['id']
        tokens = by_line[lid]
        if not tokens:
            raise ValueError(f"Missing WordBoundary data for line {lid}")
        parts = (phrases or {}).get(lid) or list(chunks(line, tokens))
        letters = []
        for word in tokens:
            length = len(plain(word['w']))
            step = (word['e'] - word['s']) / length
            for i in range(length):
                letters.append((word['s'] + i * step, word['s'] + (i + 1) * step))
        if ''.join(map(plain, parts)) != ''.join(plain(w['w']) for w in tokens):
            raise ValueError(f"Check subtitle text against spoken words on line {lid}")
        cursor = 0
        for text in parts:
            if not plain(text):
                raise ValueError(f"Empty phrase on line {lid}")
            start = max(0, letters[cursor][0])
            cursor += len(plain(text))
            end = letters[cursor - 1][1] + .14
            result.append((start, end, text))
    return [(s, min(e, following[0]), text)
            for (s, e, text), following in zip(result, result[1:] + [(data['end'],)])]


@lru_cache(maxsize=96)
def font(size, chinese):
    if chinese:
        paths = ['/System/Library/Fonts/STHeiti Medium.ttc',
                 '/System/Library/Fonts/Hiragino Sans GB.ttc',
                 'C:/Windows/Fonts/msyhbd.ttc',
                 '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']
    else:
        paths = ['/System/Library/Fonts/Supplemental/Arial Black.ttf',
                 '/System/Library/Fonts/Supplemental/Futura.ttc',
                 'C:/Windows/Fonts/ariblk.ttf',
                 '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    raise OSError(f"Install a suitable font from {paths}")


def draw_caption(image, t, cues, y=.80, avoid=()):
    """avoid contains screen-space (left, top, right, bottom) boxes at output size."""
    cue = next((c for c in cues if c[0] <= t < c[1]), None)
    if not cue:
        return
    start, _, text = cue
    chinese = bool(CJK.search(text))
    w, h = image.size
    draw = ImageDraw.Draw(image)
    stroke = max(1, round(w * 11 / 1080))
    pop = 1 + .11 * max(0, 1 - (t - start) / .11)
    sizes = (110, 98, 88, 78) + tuple(range(76, 44, -2)) if chinese else range(89, 44, -2)
    for size in sizes:
        biggest = font(round(size * 1.11 * w / 1080), chinese)
        if biggest.getlength(text) + 2 * stroke <= .88 * w:
            break
    else:
        raise ValueError(f"Split this phrase into shorter captions: {text}")
    for row in (y, .70, .19):
        pos = (w / 2, round(h * row))
        left, top, right, bottom = draw.textbbox(pos, text, font=biggest, anchor='mm', stroke_width=stroke)
        if any(left < r and right > l and top < b and bottom > a for l, a, r, b in avoid):
            continue
        face = font(round(size * pop * w / 1080), chinese)
        draw.text(pos, text, font=face, anchor='mm', fill='#ffd43b',
                  stroke_width=stroke, stroke_fill='#1d1b2e')
        return
    raise ValueError(f"No clear caption position at {t:.3f}s for {text}")
