# One Night Announcer

A phone-friendly narrator for the board game *One Night Ultimate Werewolf*, made for a game night at home. Tap the cards in play, press **Start night**, and a recorded voice wakes each role in the rulebook's order, shows that role's card, gives them time to act, and tells them to close their eyes. Before everyone wakes up, it asks all players to give their card a little shake so nobody can tell which cards were moved. An optional discussion timer ends with a "three, two, one, vote!" countdown.

- **English or Chinese narration.** Chinese (中文) keeps the role names in English on screen; the voice says them as Chinese sounds (Seer → 西儿).
- `public/` is the whole app: one `index.html`, no build step. Serve it from any static web server.
- Voice lines are pre-recorded with [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M): five English voices and four Mandarin voices, in `public/audio/<voice>/<hash>.mp3`. If a clip is missing, the browser's own voice reads the line.
- To re-record after changing a line: in the page's console, save `allLines()` as `lines.json` and `allLines().map(zh)` as `lines_zh.json`, delete the clips you want redone, then run `python make_voice.py` (Python 3.12, `pip install kokoro soundfile "misaki[zh]"`). The Chinese name sounds are in `SAY_ZH` in `make_voice.py`.

Base game roles only. *One Night Ultimate Werewolf* and its card art belong to Bezier Games; this is a fan-made, non-commercial helper and needs a copy of the game to play.
