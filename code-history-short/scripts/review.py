"""Check an encoded film and inspect shot boundaries and action frames in context."""
import argparse
import json
import subprocess
from fractions import Fraction
from math import ceil
from pathlib import Path

import cv2
from PIL import Image, ImageDraw, ImageFont


def sample_indices(count, fps, cuts, events):
    def index(t):
        if t < 0 or t >= count / fps:
            raise ValueError(f"Time outside the film: {t}")
        return min(count - 1, round(t * fps))

    starts = sorted({0, *(index(t) for t in cuts)})
    frames = set()
    for start, stop in zip(starts, starts[1:] + [count]):
        frames.update((start, (start + stop - 1) // 2, stop - 1))
    for t in events:
        frame = index(t)
        frames.update(range(max(0, frame - 2), min(count, frame + 3)))
    return sorted(frames)


def review(video, cuts=(), events=(), folder=None, title_end=None):
    video = Path(video)
    folder = Path(folder or video.parent / 'out' / video.stem)
    folder.mkdir(exist_ok=True, parents=True)
    info = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(video)]))
    streams = info['streams']
    v = next(s for s in streams if s['codec_type'] == 'video')
    audio = next((s for s in streams if s['codec_type'] == 'audio'), None)
    fps = float(Fraction(v['avg_frame_rate']))
    if (v['width'], v['height'], fps, v['codec_name'], v['pix_fmt']) != (1080, 1920, 24, 'h264', 'yuv420p'):
        raise ValueError('Expected 1080x1920 24 fps H.264 yuv420p')
    if not audio or audio['codec_name'] != 'aac':
        raise ValueError('Expected AAC audio')
    if abs(float(v['duration']) - float(audio['duration'])) > .08:
        raise ValueError('Audio and video differ by more than 80 ms')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(video),
                    '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], check=True)
    count = int(v['nb_frames'])
    frames = sample_indices(count, fps, cuts, events)
    if title_end is not None:
        clear = ceil(title_end * fps)
        if not 0 < clear < count:
            raise ValueError('Title must clear before the end of the opening')
        exit_frames = range(max(0, clear - 2), min(count, clear + 3))
        frames = sorted({*frames, clear // 2, *exit_frames})
    cap = cv2.VideoCapture(str(video))
    label = ImageFont.load_default(size=16)
    try:
        for i, frame in enumerate(frames):
            pos = i % 16
            if pos == 0:
                rows = (min(16, len(frames) - i) + 3) // 4
                sheet = Image.new('RGB', (4 * 276, rows * 510), '#141624')
                draw = ImageDraw.Draw(sheet)
            if not cap.set(cv2.CAP_PROP_POS_FRAMES, frame):
                raise RuntimeError(f'Cannot seek to frame {frame}')
            ok, rgb = cap.read()
            if not ok:
                raise RuntimeError(f'Cannot decode frame {frame}')
            if frame == 0:
                cover = Image.fromarray(cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB))
                cover.save(folder / 'frame_0000.png')
                cover.resize((270, 480), Image.Resampling.LANCZOS).save(folder / 'thumbnail.png')
            x, y = pos % 4 * 276, pos // 4 * 510
            small = cv2.resize(rgb, (270, 480), interpolation=cv2.INTER_AREA)
            sheet.paste(Image.fromarray(cv2.cvtColor(small, cv2.COLOR_BGR2RGB)), (x, y))
            draw.text((x + 4, y + 485), f'{frame / fps:.3f}s    #{frame}', font=label)
            if pos == 15 or i == len(frames) - 1:
                sheet.save(folder / f'qc_{i // 16 + 1:02}.jpg', quality=94)
    finally:
        cap.release()
    print(f'{video.name}: {count} frames, {count / fps:.3f}s, {len(frames)} samples in {folder}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('--cuts', type=float, nargs='*', default=[])
    parser.add_argument('--events', type=float, nargs='*', default=[])
    parser.add_argument('--folder', type=Path)
    parser.add_argument('--title-end', type=float, help='First second without the opening headline')
    review(**vars(parser.parse_args()))
