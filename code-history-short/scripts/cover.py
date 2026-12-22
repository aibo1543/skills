"""A complete headline on frame zero. Draw the actual story underneath it."""
from functools import lru_cache
from PIL import Image, ImageDraw
from captions import CJK, font


@lru_cache(maxsize=16)
def _lettering(width, lines, accent, tilt):
    # Use ink bounds including punctuation, outline and shadow, at full resolution.
    scale = width / 1080
    rows = []
    ink = '#18152c'
    for i, text in enumerate(lines):
        chinese = bool(CJK.search(text))
        # The second line carries the punch. Keep the first compact.
        cap = 145 if len(lines) == 2 and i == 0 else 195
        for size in range(cap, 84, -2):
            face = font(max(1, round(size * scale)), chinese)
            stroke = max(2, round(size * scale * .088))
            depth = max(1, round(stroke * .72))
            x, y, right, bottom = face.getbbox(text, stroke_width=stroke)
            if right - x + depth <= width * .84:
                break
        else:
            raise ValueError(f'Shorten or rebreak the headline: {text}')
        row = Image.new('RGBA', (right - x + depth, bottom - y + depth))
        draw = ImageDraw.Draw(row)
        color = accent if i == len(lines) - 1 else '#fff8de'
        draw.text((depth-x, depth-y), text, font=face, fill=ink, stroke_width=stroke)
        draw.text((-x, -y), text, font=face, fill=color, stroke_width=stroke, stroke_fill=ink)
        if chinese:
            draw.text((-x, -y), text, font=face, fill=color, stroke_width=round(size*scale*.019))
        rows.append(row.crop(row.getbbox()))
    gap = round(10 * scale)
    art = Image.new('RGBA', (max(r.width for r in rows),
                             sum(r.height for r in rows) + gap * (len(rows)-1)))
    y = 0
    for row in rows:
        art.alpha_composite(row, ((art.width - row.width)//2, y))
        y += row.height + gap
    art = art.rotate(tilt, expand=True, resample=Image.Resampling.BICUBIC)
    return art.crop(art.getbbox())


def draw_title(image, t, lines, *, hold=1.6, fade=.2, top=.075, tilt=3,
               accent='#ffce30', avoid=()):
    """Paint the title in screen space. Pass returned boxes to draw_caption."""
    if hold <= 0 or fade < 0:
        raise ValueError('Set a positive title hold and a nonnegative exit duration')
    if t >= hold + fade:
        return ()
    if isinstance(lines, str):
        lines = (lines,)
    lines = tuple(line.strip() for line in lines)
    if not 1 <= len(lines) <= 2 or any(not s or '\n' in s or not any(c.isalnum() for c in s) for s in lines):
        raise ValueError('Provide one or two nonempty headline lines')
    w, h = image.size
    art = _lettering(w, lines, accent, tilt)
    x, y = (w-art.width)//2, round(h*top)
    right, bottom = x+art.width, y+art.height
    if x < .055*w or y < .04*h or bottom > .88*h:
        raise ValueError('Move the headline inside the safe area')
    if any(x < r and right > l and y < b and bottom > a for l, a, r, b in avoid):
        raise ValueError('Recompose the shot to clear the title')
    alpha = art.getchannel('A')
    if t > hold:
        alpha = alpha.point(lambda px: px * (1-(t-hold)/fade))
    image.paste(art, (x, y), alpha)
    return ((x, y, right, bottom),)
