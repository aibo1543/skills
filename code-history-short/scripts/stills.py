"""Export publication stills from the final video, with the true decoded timestamps."""

import argparse
import csv
from pathlib import Path

import cv2
from PIL import Image


def extract(path, times):
    cap = cv2.VideoCapture(str(path))
    try:
        if not cap.isOpened():
            raise OSError(f'Cannot open video: {path}')
        fps = cap.get(cv2.CAP_PROP_FPS)
        count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        previous = set()
        for t in times:
            if not 0 <= t < count / fps:
                raise ValueError(f'Time {t} outside {count / fps:.3f} s')
            n = min(round(t * fps), count - 1)
            if n in previous:
                raise ValueError(f'Two times map to frame {n}')
            previous.add(n)
            if not cap.set(cv2.CAP_PROP_POS_FRAMES, n):
                raise RuntimeError(f'Cannot seek to frame {n}')
            ok, bgr = cap.read()
            if not ok:
                raise ValueError(f'Cannot decode frame {n}')
            yield n, n / fps, Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    finally:
        cap.release()


def board(images, cols, width, gap=6):
    cols = min(len(images), cols)
    if not images or cols < 1 or width < 1:
        raise ValueError('Provide frames, a positive column count and a positive width')
    h = round(width * images[0].height / images[0].width)
    rows = (len(images) + cols - 1) // cols
    out = Image.new('RGB', (cols * (width + gap) - gap, rows * (h + gap) - gap), '#fff7ea')
    for i, img in enumerate(images):
        out.paste(
            img.resize((width, h), Image.Resampling.LANCZOS),
            (i % cols * (width + gap), i // cols * (h + gap)),
        )
    return out


def export(video, times, folder, cols=3, width=270, names=None):
    frames = list(extract(video, times))
    gallery = board([im for _, _, im in frames], cols, width)
    folder.mkdir(exist_ok=True, parents=True)
    with (folder / 'frames.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['file', 'frame', 'seconds'])
        for i, (n, actual, still) in enumerate(frames):
            suffix = names[i] if names else f'frame_{n:04d}'
            filename = f'{i + 1:02}-{suffix}.png'
            still.save(folder / filename)
            writer.writerow([filename, n, f'{actual:.4f}'])
    gallery.save(folder / 'contact.jpg', quality=96, subsampling=0)
    return [im for _, _, im in frames]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('--times', type=float, nargs='+', required=True)
    parser.add_argument('--folder', type=Path, required=True)
    parser.add_argument('--cols', type=int, default=3)
    parser.add_argument('--width', type=int, default=270)
    args = parser.parse_args()
    export(**vars(args))
    print(args.folder / 'contact.jpg')
