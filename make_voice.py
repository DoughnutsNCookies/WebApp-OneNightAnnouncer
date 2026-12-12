"""Record every announcer line with Kokoro TTS.

lines.json is the list of lines (from allLines() in index.html's console);
lines_zh.json the Chinese versions (allLines().map(zh)), used for the z* voices.
Writes public/audio/<voice>/<fnv1a(text)>.mp3, the names index.html looks for.
Run: .venv\\Scripts\\python make_voice.py   (skips clips that already exist)
"""
import json, os, sys
import numpy as np
import soundfile as sf
from kokoro import KPipeline

VOICES = ['bm_george', 'bm_fable', 'bf_emma', 'am_michael', 'af_heart',
          'zm_yunxi', 'zm_yunjian', 'zf_xiaoxiao', 'zf_xiaobei']
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 24000

# Chinese voices say the English role names as Chinese sounds (the screen still shows English).
# Longest names first so 'Troublemaker' is never split.
SAY_ZH = {
    'Doppelganger': '多佩尔甘格',
    'Troublemaker': '抽伯梅克',
    'Insomniac': '因索米亚克',
    'Werewolf': '威尔伍夫',
    'Minion': '米尼恩',
    'Robber': '罗伯',
    'Mason': '梅森',
    'Drunk': '德朗克',
    'Seer': '西儿',
}


def spoken_zh(text):
    for en, zh in SAY_ZH.items():
        text = text.replace(' ' + en + ' ', zh).replace(' ' + en, zh).replace(en + ' ', zh).replace(en, zh)
    return text


def fnv(s):
    h = 0x811c9dc5
    for ch in s:
        h ^= ord(ch)
        h = (h * 0x01000193) & 0xffffffff
    return f'{h:08x}'


def main():
    load = lambda name: json.load(open(os.path.join(HERE, name), encoding='utf-8'))
    voices = sys.argv[1:] or VOICES
    pipes = {}
    for v in voices:
        lang = v[0]  # 'a' = US English, 'b' = UK English, 'z' = Mandarin
        lines = load('lines_zh.json' if lang == 'z' else 'lines.json')
        if lang not in pipes:
            if lang == 'z':
                # English role names inside Chinese lines are read by the US English G2P
                en = pipes.setdefault('a', KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'))
                pipes['z'] = KPipeline(lang_code='z', repo_id='hexgrad/Kokoro-82M',
                                       en_callable=lambda t: en.g2p(t)[0])
            else:
                pipes[lang] = KPipeline(lang_code=lang, repo_id='hexgrad/Kokoro-82M')
        pipe = pipes[lang]
        out = os.path.join(HERE, 'public', 'audio', v)
        os.makedirs(out, exist_ok=True)
        for text in lines:
            path = os.path.join(out, fnv(text) + '.mp3')
            if os.path.exists(path):
                continue
            # one chunk per line so there are no pauses inside a sentence pair
            chunks = [a.numpy() if hasattr(a, 'numpy') else a
                      for _, _, a in pipe(spoken_zh(text) if lang == 'z' else text, voice=v, split_pattern=None)]
            audio = np.concatenate(chunks)
            audio = np.concatenate([np.zeros(int(SR * 0.05)), audio, np.zeros(int(SR * 0.15))])
            sf.write(path, audio, SR, format='MP3')
        print(v, 'done')


if __name__ == '__main__':
    main()
