# studio

Everything in the README is drawn by Python, with no libraries.

| File | What it does |
|---|---|
| `doodle.py` | the shaky hand: a marker alphabet, stick figures, wobble, flipbooks |
| `props.py` | the pyramid, the sauna, the camel in a scarf |
| `build.py` | the posters: `python3 studio/build.py` |
| `cards.json` | the words on the CV and project cards, oldest first |
| `songs.py` | finds my most played songs and redraws the record |

## Add a card

The CV and project cards come from `cards.json`, oldest first. Something new goes at the end of its list:

```json
{
  "name": "summer-2027",
  "tag": "SHIP",
  "corner": "JUN 2027",
  "title": "Summer internship",
  "lines": ["What I did, in one line.", "And how it went."],
  "alt": "Ship: summer internship, June 2027"
}
```

Then run `python3 studio/build.py` and push. The README row, the order and the number on the title card follow by themselves. Add a `"link"` if the card should open something.

A new card gets a stock drawing. To give it its own, write a function in `build.py` and list it in `DRAWINGS` under the same `name`.

## Keep the songs fresh

**Apple Music**, on a Mac signed in to git:

```bash
git clone https://github.com/Pilotwar81/Pilotwar81 ~/yaya-readme
~/yaya-readme/studio/install_mac.sh
```

It reads play counts from the Music app every evening and pushes when the top songs change. The first week it only takes notes.

**Spotify**, in GitHub's cloud. Spotify's own API needs Premium, so this goes through [Last.fm](https://www.last.fm), which is free:

1. Make a Last.fm account and connect Spotify in its settings, under Applications.
2. Get a key at [last.fm/api/account/create](https://www.last.fm/api/account/create).
3. In this repo, open Settings, then Secrets and variables, then Actions. Add a variable `LASTFM_USER` and a secret `LASTFM_KEY`.

The `songs` workflow stays asleep until `LASTFM_USER` exists.
