"""Small cast rehearsal. Replace the cast and the story-specific prop together."""
from pathlib import Path
from math import sin, pi
from PIL import Image
from company import officer, emu, emu_head
from motion import ease, tween
from storybook import W, H, sky, meadow, put, render


def salute(t):
    # The actor's eyes, the displaced prop and the bird's hand make a triangle.
    lift = tween(t, (0, 1), (.68, 1), (.97, .85), (1.37, .85), (1.63, 1.03), (1.71, 1))
    bird = emu(t, gaze=(-.51, .22), blink=.62 < t < .72, cap=True,
               salute=lift, angle=-5 + 3 * ease(t, 1.18, 1.74))
    man = officer(t, 'fear' if t > 1.55 else 'shock', gaze=(.84, -.52),
                  sweat=.22 + .78 * ease(t, 0, 1.3), hat_on=False,
                  tilt=-9 - 6 * ease(t, 1.35, 1.61))
    return sky('rose', 536, 1171) + put(bird, 623, 963, 1.14) + put(man, 380, 1300, .807)


def reaction(t, elapsed):
    # Keep the set and eyes still. Only the jaw and stalk move on the beat.
    chew = ease(elapsed, .18, .28) * (1 - ease(elapsed, .81, .90))
    bird = emu(t, sprout=True, gaze=(-.22, .10), chew=chew, angle=-5 * chew)
    return meadow(1240) + put(bird, 535, 763, 1.41)


def lineup(t, u):
    parts = [sky('rose')]
    for side in (-1, 1):
        soldier = officer(t, 'dead', rank='troop', gaze=(-side * .5, 0))
        x = 540 + side * (865 - 459 * ease(u, .24, .49))
        parts.append(put(soldier, x, 870, .67))
    hero = officer(t, 'smug', gaze=(.17, 0), flash=sin(pi * ease(u, .09, .24)))
    parts.append(put(hero, 540, 691, 1.03))
    return ''.join(parts)


def studies():
    """Check personality, negative space and the change of scale without narration."""
    faces = [lineup(0, .8), reaction(.45, .45),
             sky('lemon') + put(emu_head(0, 'wide', dilate=1, sprout=True), 458, 862, 2.19),
             sky('dusk') + put(officer(0, 'fear', tilt=-7, sweat=1), 540, 851, 1.38)]
    folder = Path('out')
    folder.mkdir(exist_ok=True)
    render(faces[0]).save(folder / 'character.png')
    sheet = Image.new('RGB', (4 * 270, 480))
    for i, scene in enumerate(faces):
        sheet.paste(render(scene, 270), (i * 270, 0))
    sheet.save(folder / 'studies.png')
    print('out/character.png, out/studies.png')


if __name__ == '__main__':
    studies()
