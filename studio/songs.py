"""Finds my most played songs and redraws the record in the README.

One Arabic, one English, one without lyrics.

    python3 studio/songs.py           look, and redraw if something changed
    python3 studio/songs.py --push    the same, then commit and push

Apple Music: play counts come from the Music app on this Mac. The script remembers old counts in
~/.yaya-songs and ranks what I played in the last weeks, so the first week it only takes notes.

Spotify: its own API is for Premium accounts, so plays come from Last.fm, which is free.
Connect Spotify at last.fm/settings/applications, then set LASTFM_USER and LASTFM_KEY.
"""
import json
import os
import re
import subprocess
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).parent))
from build import save, songs  # noqa: E402

ROOT = Path(__file__).parent.parent
DATA = Path(__file__).with_name("songs.json")
MEMORY = Path.home() / ".yaya-songs"
KINDS = ("arabic", "english", "no lyrics")

ARABIC = re.compile(r"[\u0600-\u06ff]")
# 3ala, ma3koos, el sa7: digits standing in for Arabic letters
FRANCO = re.compile(r"[a-z][235789][a-z]|\b[37][a-z]{2}|[a-z]{2}[37]\b", re.I)
ENGLISH = re.compile(r"\b(the|you|and|my|me|it|is|to|that|don't|i'm|your|we|of)\b", re.I)

MUSIC_APP = """
const tracks = Application("Music").libraryPlaylists[0].tracks;
const names = tracks.name(), artists = tracks.artist(), plays = tracks.playedCount();
JSON.stringify(names.map((n, i) => [n, artists[i], plays[i]]).filter(row => row[2] > 0));
"""


def ask(url, **params):
    """GET some JSON. Any failure is just None: the README can wait until tomorrow."""
    try:
        request = Request(f"{url}?{urlencode(params)}", headers={"User-Agent": "yaya-readme (github.com/Pilotwar81)"})
        with urlopen(request, timeout=20) as reply:
            return json.load(reply)
    except (OSError, ValueError) as problem:
        print(f"   {url.split('/')[2]}: {problem}")
        return None


# ---------------------------------------------------------------- what did I play?

def apple():
    """[(title, artist, plays)] from the Music app, most played lately first."""
    if sys.platform != "darwin":
        return []
    try:
        done = subprocess.run(["osascript", "-l", "JavaScript", "-e", MUSIC_APP], capture_output=True, text=True, timeout=240)
    except (OSError, subprocess.TimeoutExpired) as problem:
        print(f"   Music app: {problem}")
        return []
    if done.returncode:
        print(f"   Music app: {done.stderr.strip()}")
        return []
    now = {f"{title}\t{artist}": plays for title, artist, plays in json.loads(done.stdout)}

    MEMORY.mkdir(exist_ok=True)
    today = date.today()
    old = {f: (today - date.fromisoformat(f.stem)).days for f in sorted(MEMORY.glob("20*.json"))}
    for f, age in old.items():
        if age > 35:
            f.unlink()
    recent = [f for f, age in old.items() if 7 <= age <= 35]
    before = json.loads(recent[0].read_text(encoding="utf-8")) if recent else {}
    if not any(age < 7 for age in old.values()):
        (MEMORY / f"{today}.json").write_text(json.dumps(now, ensure_ascii=False), encoding="utf-8")

    if not before:
        print(f"   Music app answered: {len(now)} songs with plays. I'll compare in a week and rank what's new.")
        return []
    gained = {song: plays - before.get(song, 0) for song, plays in now.items()}
    return [(*song.split("\t"), n) for song, n in sorted(gained.items(), key=lambda row: -row[1]) if n > 0]


def spotify():
    """The same, for the last month, from Last.fm."""
    user, key = os.environ.get("LASTFM_USER"), os.environ.get("LASTFM_KEY")
    if not (user and key):
        return []
    found = ask("https://ws.audioscrobbler.com/2.0/", method="user.gettoptracks", user=user, api_key=key,
                period="1month", limit=200, format="json") or {}
    return [(t["name"], t["artist"]["name"], int(t["playcount"])) for t in found.get("toptracks", {}).get("track", [])]


# ---------------------------------------------------------------- what kind of song is it?

def bare(text):
    """'Way Too Self Aware (Remix)' -> 'Way Too Self Aware'"""
    return re.sub(r"\s*[(\[].*?[)\]]|\s+-\s+.*$|\s+(feat|ft)\.? .*$", "", text, flags=re.I).strip() or text


def kind(title, artist):
    """arabic, english, no lyrics, or None when nobody knows. Lyrics are only looked at, never kept."""
    if ARABIC.search(title + artist):
        return "arabic"
    lead = re.split(r",| & | x |/", artist)[0].strip()
    hits = ask("https://lrclib.net/api/search", track_name=bare(title), artist_name=lead) or []
    words = " ".join(hit.get("plainLyrics") or "" for hit in hits[:5])
    if ARABIC.search(words):
        return "arabic"
    if len(ENGLISH.findall(words)) >= 6:
        return "english"
    if not words.strip() and any(hit.get("instrumental") for hit in hits):
        return "no lyrics"
    return "arabic" if FRANCO.search(title) else None


def pick(ranking, known):
    """Walk down the ranking until there is one song of each kind."""
    found = {}
    for title, artist, plays in ranking[:150]:
        key = f"{title}\t{artist}"
        if key not in known:
            known[key] = kind(title, artist)
            time.sleep(.2)
        if known[key] and known[key] not in found:
            found[known[key]] = {"title": title, "artist": artist, "plays": plays}
        if len(found) == len(KINDS):
            break
    return found


def link(song, source):
    text = f"{song['title']} {song['artist']}"
    if source == "spotify":
        return f"https://open.spotify.com/search/{quote(text)}"
    for hit in (ask("https://itunes.apple.com/search", term=text, entity="song", limit=50, country="fi") or {}).get("results", []):
        if hit.get("trackName", "").lower() == song["title"].lower() and hit.get("artistName", "").lower()[:5] == song["artist"].lower()[:5]:
            return hit["trackViewUrl"].split("&uo=")[0]
    return f"https://music.apple.com/fi/search?term={quote(text)}"


# ---------------------------------------------------------------- put it in the README

def winners(data):
    """For each kind, the song with the most plays, whichever app it came from."""
    best = {}
    for source in ("apple", "spotify"):
        for name, song in data.get(source, {}).items():
            if name in KINDS and song["plays"] > best.get(name, {"plays": -1})["plays"]:
                best[name] = song
    return [(name, best[name]) for name in KINDS if name in best]


def redraw(data):
    rows = winners(data)
    save("songs", songs([(name.upper(), s["title"], s["artist"], s["plays"]) for name, s in rows]))
    safe = lambda text: re.sub(r"([\\[\]*_`<>|])", r"\\\1", text)  # noqa: E731
    links = " · ".join(f"{name.capitalize()}: [{safe(s['title'])}, {safe(s['artist'])}]({s['link']})" for name, s in rows)
    alt = "On repeat. " + ". ".join(f"{name.capitalize()}: {s['title']} by {s['artist']}" for name, s in rows).replace('"', "'")
    block = f'<!-- songs:start -->\n<img src="images/songs.svg" width="805" alt="{alt}" />\n\n{links}\n<!-- songs:end -->'
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    new = re.sub(r"<!-- songs:start -->.*?<!-- songs:end -->", lambda _: block, old, flags=re.S)
    if new != old:
        readme.write_text(new, encoding="utf-8")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout.strip()


def main():
    push = "--push" in sys.argv
    if push:
        git("pull", "--rebase", "--autostash", "--quiet")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    MEMORY.mkdir(exist_ok=True)
    notes = MEMORY / "kinds.json"
    known = json.loads(notes.read_text(encoding="utf-8")) if notes.exists() else {}
    for source, look in (("apple", apple), ("spotify", spotify)):
        found = pick(look(), known)
        for name, song in found.items():
            song["link"] = link(song, source)
            print(f"{source:8}{name:10}{song['title']}, {song['artist']} ({song['plays']} plays)")
        if found:
            data[source] = {**data.get(source, {}), **found}
    notes.write_text(json.dumps({k: v for k, v in known.items() if v}, ensure_ascii=False), encoding="utf-8")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    redraw(data)
    if push:
        git("add", "README.md", "images/songs.svg", "studio/songs.json")
        if git("status", "--porcelain", "--untracked-files=no"):
            git("commit", "--quiet", "-m", "New song on repeat")
            git("push", "--quiet")
            print("Pushed. The pigeon has a new favourite.")
        else:
            print("Same songs as last time.")


if __name__ == "__main__":
    main()
