"""Voice the script with edge-tts and export every word's start/end time.

    python voice.py                       # default voice
    python voice.py en-US-BrianNeural +0%  # pick voice and speed
    python voice.py zh-CN-YunxiaNeural +12% +10Hz  # voice the Chinese column

Writes out/voice.wav and out/words.json. Everything else (cuts, actions,
captions, sound effects) is timed from words.json, so regenerate it
whenever the voice or the text changes.
"""
import asyncio, json, os, subprocess, sys, wave
import numpy as np
import edge_tts
from script_example import LINES

VOICE = sys.argv[1] if len(sys.argv) > 1 else 'en-US-BrianNeural'
RATE = sys.argv[2] if len(sys.argv) > 2 else '+0%'
PITCH = sys.argv[3] if len(sys.argv) > 3 else '+0Hz'
SR = 48000
os.makedirs('out', exist_ok=True)


async def say(text):
    audio, words = b'', []
    async for c in edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH, boundary='WordBoundary').stream():
        if c['type'] == 'audio':
            audio += c['data']
        elif c['type'] == 'WordBoundary':
            words.append((c['text'], c['offset'] / 1e7, c['duration'] / 1e7))
    return audio, words


def decode(mp3):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         input=mp3, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


async def main():
    chinese = VOICE.lower().startswith('zh-')
    pieces, t, lines, words = [np.zeros(int(.1 * SR), np.float32)], .1, [], []
    for lid, en, pause, zh in LINES:
        text = zh if chinese else en
        mp3, ws = await say(text)
        if not mp3 or not ws:
            raise ValueError(f"Missing audio or word timings for {lid}")
        x = decode(mp3)
        loud = np.where(np.abs(x) > .02)[0]                      # trim silence around the take
        if not loud.size:
            raise ValueError(f"Silent take for {lid}")
        s0 = max(0, loud[0] - int(.03 * SR))
        x = x[s0:loud[-1] + int(.09 * SR)]
        for w, start, duration in ws:
            offset = t + start - s0 / SR
            words.append(dict(line=lid, w=w, s=round(max(0, offset), 3),
                              e=round(max(0, offset + duration), 3)))
        lines.append(dict(id=lid, s=round(t, 3), e=round(t + len(x) / SR, 3), text=text, zh=zh, en=en))
        pieces += [x, np.zeros(int(pause * SR), np.float32)]
        t += len(x) / SR + pause
    a = np.concatenate(pieces)
    a *= .89 / np.abs(a).max()
    with wave.open('out/voice.wav', 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((a * 32767).astype(np.int16).tobytes())
    json.dump(dict(voice=VOICE, rate=RATE, pitch=PITCH, end=round(t, 3), lines=lines, words=words),
              open('out/words.json', 'w'), ensure_ascii=False, indent=1)
    print(f'out/voice.wav  {t:.1f} s  {len(words)} speech boundaries')


if __name__ == '__main__':
    asyncio.run(main())
