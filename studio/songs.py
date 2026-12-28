"""Draws the record and writes the song links in the README, from songs.json.

    python3 studio/songs.py

Once a week Claude looks at my Apple Music and my Spotify and saves the top Arabic song, the top English
song and the top one without lyrics in songs.json. GitHub then runs this file.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import save, songs  # noqa: E402

KINDS = ("arabic", "english", "no lyrics")


def main():
    data = json.loads(Path(__file__).with_name("songs.json").read_text(encoding="utf-8"))
    rows = [(kind, data[kind]) for kind in KINDS if kind in data]
    save("songs", songs([(kind.upper(), s["title"], s["artist"], s.get("count", "")) for kind, s in rows]))

    def safe(text):
        return re.sub(r"([\\[\]*_`<>|])", r"\\\1", text)
    links = " · ".join(f"{kind.capitalize()}: [{safe(s['title'])}, {safe(s['artist'])}]({s['link']})" for kind, s in rows)
    alt = "On repeat. " + ". ".join(f"{kind.capitalize()}: {s['title']} by {s['artist']}" for kind, s in rows).replace('"', "'")
    block = f'<!-- songs:start -->\n<img src="images/songs.svg" width="805" alt="{alt}" />\n\n{links}\n<!-- songs:end -->'
    readme = Path(__file__).parent.parent / "README.md"
    text = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"<!-- songs:start -->.*?<!-- songs:end -->", lambda _: block, text, flags=re.S), encoding="utf-8")


if __name__ == "__main__":
    main()
