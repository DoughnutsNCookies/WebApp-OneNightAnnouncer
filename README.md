# One Night Announcer

A phone-friendly narrator for the board game *One Night Ultimate Werewolf*, made for a game night at home. Tap the cards in play, press **Start night**, and a recorded voice wakes each role in the rulebook's order, gives them time to act, and tells them to close their eyes. An optional discussion timer ends with a "three, two, one, vote!" countdown.

- `public/` is the whole app: one `index.html`, no build step. Open it through any static web server (opening the file directly works too, minus saved settings in some browsers).
- Voice lines are pre-recorded with [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) in five voices (`public/audio/<voice>/<hash>.mp3`). If a clip is missing, the browser's own voice reads the line.
- To re-record after changing a line: run `allLines()` in the page's console, save the result as `lines.json`, then `python make_voice.py` (Python 3.12, `pip install kokoro soundfile`).

Base game roles only. *One Night Ultimate Werewolf* and its card art belong to Bezier Games; this is a fan-made, non-commercial helper and needs a copy of the game to play.
