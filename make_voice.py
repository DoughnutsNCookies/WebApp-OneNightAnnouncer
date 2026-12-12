"""Record every announcer line with Kokoro TTS.

lines.json is the list of lines (from allLines() in index.html's console).
Writes public/audio/<voice>/<fnv1a(text)>.mp3, the names index.html looks for.
Run: .venv\\Scripts\\python make_voice.py   (skips clips that already exist)
"""
import json, os, sys
import numpy as np
import soundfile as sf
from kokoro import KPipeline

VOICES = ['bm_george', 'bm_fable', 'bf_emma', 'am_michael', 'af_heart']
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 24000


def fnv(s):
    h = 0x811c9dc5
    for ch in s:
        h ^= ord(ch)
        h = (h * 0x01000193) & 0xffffffff
    return f'{h:08x}'


def main():
    lines = json.load(open(os.path.join(HERE, 'lines.json'), encoding='utf-8'))
    voices = sys.argv[1:] or VOICES
    pipes = {}
    for v in voices:
        lang = v[0]  # 'a' = US English, 'b' = UK English
        pipe = pipes.setdefault(lang, KPipeline(lang_code=lang, repo_id='hexgrad/Kokoro-82M'))
        out = os.path.join(HERE, 'public', 'audio', v)
        os.makedirs(out, exist_ok=True)
        for text in lines:
            path = os.path.join(out, fnv(text) + '.mp3')
            if os.path.exists(path):
                continue
            # one chunk per line so there are no pauses inside a sentence pair
            chunks = [a.numpy() if hasattr(a, 'numpy') else a
                      for _, _, a in pipe(text, voice=v, split_pattern=None)]
            audio = np.concatenate(chunks)
            audio = np.concatenate([np.zeros(int(SR * 0.05)), audio, np.zeros(int(SR * 0.15))])
            sf.write(path, audio, SR, format='MP3')
        print(v, 'done')


if __name__ == '__main__':
    main()
