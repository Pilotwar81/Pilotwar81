# studio

Everything in the README is drawn by Python, with no libraries.

| File | What it does |
|---|---|
| `doodle.py` | the shaky hand: a marker alphabet, stick figures, wobble, flipbooks |
| `props.py` | the pyramid, the sauna, the camel in a scarf |
| `build.py` | the posters: `python3 studio/build.py` |
| `cards.json` | the words on the CV and project cards, oldest first |
| `songs.py` | draws the record from `songs.json`: `python3 studio/songs.py` |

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

Commit it on GitHub and the rest follows by itself: the drawing, the README row, the order and the number on the title card. On your own machine, run `python3 studio/build.py` and push. Add a `"link"` if the card should open something.

A new card gets a stock drawing. To give it its own, write a function in `build.py` and list it in `DRAWINGS` under the same `name`.

## The songs

`songs.json` holds three songs: the top Arabic one, the top English one and the top one without lyrics. Once a week Claude looks at my Apple Music and my Spotify and updates it.

When `songs.json` or `cards.json` changes on GitHub, the `draw` workflow draws the pictures again and updates the README. So editing them on github.com is enough.
