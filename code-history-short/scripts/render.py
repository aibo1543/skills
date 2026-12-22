"""Render the sample officer using out/words.json and out/voice.wav.

Replace the demo staging when adapting to a story. Cues follow the actual
recording, including scripts with different words or a single line.
"""
import json
from math import ceil
from pathlib import Path
import subprocess
import tempfile

from captions import captions, draw_caption
from cover import draw_title
from draw import lineup, reaction, salute
from storybook import W, H, render
from script_example import TITLES

FPS = 24


def frame(t, shots, cues, title):
    start, stop, index = next(s for s in shots if s[0] <= t < s[1])
    u = (t - start) / (stop - start)
    if index == 0:
        scene = salute(t)
    elif index == 1:
        scene = reaction(t, t - start)
    else:
        scene = lineup(t, u)
    image = render(scene)
    reserved = draw_title(image, t, title, top=.066, tilt=2.4, accent='#ffd43b',
                          avoid=[(145, 495, 1022, 1500)])
    if t > 0:
        draw_caption(image, t, cues, y=.845, avoid=reserved)
    return image


def main():
    data = json.loads(Path('out/words.json').read_text(encoding='utf-8'))
    title = TITLES['zh' if data['voice'].lower().startswith('zh-') else 'en']
    cues = captions(data)
    duration = data['end'] + .6
    starts = [0.0]
    for line in data['lines'][1:3]:
        word = next(w for w in data['words'] if w['line'] == line['id'])
        # Let a short first sentence finish under the title in the same setup.
        if word['s'] >= 1.8 and word['s'] > starts[-1]:
            starts.append(word['s'])
    shots = [(a, b, i) for i, (a, b) in enumerate(zip(starts, starts[1:] + [duration]))]
    with tempfile.TemporaryDirectory(dir='out') as temp:
        movie = Path(temp) / 'demo.mp4'
        options = ['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                   '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'out/voice.wav',
                   '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                   '-af', 'apad', '-shortest', '-c:a', 'aac', '-b:a', '192k', str(movie)]
        with subprocess.Popen(options, stdin=subprocess.PIPE) as encoder:
            for i in range(ceil(duration * FPS)):
                encoder.stdin.write(frame(i / FPS, shots, cues, title).tobytes())
            encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError('ffmpeg failed')
        movie.replace('out/demo.mp4')
    print('out/demo.mp4', 'cuts:', starts)


if __name__ == '__main__':
    main()
