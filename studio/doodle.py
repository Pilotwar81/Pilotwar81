"""A tiny hand-drawing engine. No libraries, just points and a shaky hand.

* write()   draws text with a one-line marker alphabet
* person()  draws a stick figure from a pose
* boil()    draws the same thing three times, slightly different each time,
            and flips between them, so a still drawing looks alive
* flip()    plays a list of drawings like a flipbook
"""
import math
import random
import unicodedata
from html import escape

# Letters live on a grid 10 units tall. Points are "x,y"; ";" lifts the pen; "~" means curvy.
_O = "~3,0 .7,1.5 0,5 .8,8.6 3.1,10 5.5,8.5 6.2,5 5.4,1.4 2.8,0"
_P = "0,10 0,0;~0,0 3.9,.2 5.2,2.7 3.9,5.3 0,5.6"
_S = "~5,1.4 3.2,0 .9,.7 .4,2.7 2.6,4.7 4.9,6.4 5,8.7 2.9,10 .7,9.6 0,8.2"
ALPHABET = {
    "A": "0,10 3.1,0 6.2,10;1.1,6.7 5.2,6.5",
    "B": "0,0 0,10;~0,0 3.4,.1 4.7,2.3 3.3,4.6 0,4.9;~0,4.9 4,5.1 5.4,7.4 3.9,9.8 0,10",
    "C": "~5.6,1.7 3.7,0 1.2,1.1 0,5 1.2,8.9 3.6,10 5.7,8.4",
    "D": "0,0 0,10;~0,0 3.9,.8 5.9,5 3.9,9.3 0,10",
    "E": "5,0 0,0 0,10 5.2,10;0,4.9 4.1,4.8",
    "F": "5,0 0,0 0,10;0,4.9 4,4.8",
    "G": "~5.6,1.7 3.6,0 1.1,1.2 0,5 1.1,8.8 3.4,10 5.4,9 5.8,5.7;3.5,5.6 5.9,5.5",
    "H": "0,0 0,10;5.6,0 5.6,10;0,5 5.6,4.9",
    "I": ".6,0 .6,10",
    "J": "~4.2,0 4.2,7.2 3.2,9.7 1.4,9.9 0,8",
    "K": "0,0 0,10;5.2,0 .1,5.7;1.9,4.1 5.6,10",
    "L": "0,0 0,10 5,10",
    "M": "0,10 .5,0 3.7,6.6 7,0 7.5,10",
    "N": "0,10 0,0 5.7,10 5.7,0",
    "O": _O,
    "P": _P,
    "Q": _O + ";3.8,7.2 6.6,10.6",
    "R": _P + ";2.4,5.6 5.6,10",
    "S": _S,
    "T": "0,0 6,0;3,0 3,10",
    "U": "~0,0 0,6.6 .9,9.3 2.9,10 4.9,9.2 5.7,6.6 5.7,0",
    "V": "0,0 3,10 6,0",
    "W": "0,0 1.9,10 4.2,3 6.5,10 8.4,0",
    "X": "0,0 5.6,10;5.6,0 0,10",
    "Y": "0,0 3,5.1;6,0 3,5.1 2.9,10",
    "Z": "0,0 5.4,0 0,10 5.6,10",
    "0": "~2.7,0 .6,1.6 0,5 .7,8.5 2.7,10 4.7,8.5 5.4,5 4.7,1.5 2.5,0",
    "1": "0,1.9 2.1,0 2.1,10",
    "2": "~.2,2.3 1.3,.3 3.6,.1 4.9,1.9 4.2,4.4 1.8,7.4 0,10;0,10 5.2,10",
    "3": "~.2,.9 2.4,0 4.6,1 4.4,3.6 2,4.8;~2,4.8 4.9,5.6 5,8.6 2.6,10 0,9",
    "4": "3.9,10 3.9,0 0,6.8 5.4,6.8",
    "5": "4.8,0 .7,0 .4,4.6;~.4,4.6 2.8,3.9 5,5.4 4.9,8.4 2.6,10 0,9",
    "6": "~4.4,.3 1.8,2 .2,5.5 .5,8.9 2.6,10 4.8,8.7 4.9,6.2 2.9,4.8 .5,6.2",
    "7": "0,0 5.2,0 1.8,10",
    "8": "~2.6,4.7 .6,3.4 .7,1 2.6,0 4.6,1 4.6,3.3 2.6,4.7 .3,6.6 .4,9 2.7,10 4.9,9 5,6.6 2.6,4.7",
    "9": "~4.7,3.4 2.6,5 .4,3.9 .3,1.4 2.3,0 4.4,.9 4.9,3.6 4.3,7.2 2.4,10",
    ".": "0,9.5 .3,10", ",": ".6,9.2 .7,10.2 0,11.8", "!": ".3,0 .2,6.6;.2,9.5 .4,10",
    "?": "~0,1.9 1.4,.1 3.8,.2 4.9,2.1 3.9,4.3 2.3,5.6 2.2,7;2.2,9.5 2.4,10",
    "'": ".4,0 .1,2.4", '"': "0,0 0,2.3;1.8,0 1.8,2.3", ":": "0,3.5 .2,3.9;0,8.6 .2,9",
    ";": ".4,3.5 .6,3.9;.6,8.6 .7,9.6 0,11", "-": "0,5.2 3.6,5.1", "_": "0,10 5,10",
    "+": "0,5.2 5,5.2;2.5,2.7 2.5,7.8", "=": "0,3.9 4.8,3.9;0,6.5 4.8,6.5",
    "/": "3.8,0 0,10", "\\": "0,0 3.8,10", "|": "0,-.5 0,10.5",
    "(": "~2.2,-.6 .4,2 0,5 .4,8.2 2.2,10.8", ")": "~0,-.6 1.8,2 2.2,5 1.8,8.2 0,10.8",
    "[": "2,-.5 0,-.5 0,10.5 2,10.5", "]": "0,-.5 2,-.5 2,10.5 0,10.5",
    "&": "~6,10 1.2,3.4 1,1.2 2.5,0 3.9,1.2 3.2,3.2 .6,5.9 .1,8.2 1.9,10 4.2,9 5.8,5.6",
    "%": "5.6,0 0,10;~1.3,0 0,1.5 1.3,3 2.6,1.5 1.2,0;~4.7,7 3.4,8.5 4.7,10 6,8.5 4.6,7",
    "#": "1.8,.5 1,9.6;4.4,.5 3.6,9.6;0,3.4 5.6,3.4;0,6.7 5.3,6.7",
    "*": "2.2,1 2.2,5.4;.2,2.2 4.2,4.4;4.2,2.1 .2,4.4", "$": _S + ";2.7,-1 2.6,11",
    "@": "~5,6.4 3.5,6.9 2.6,5.4 3.6,3.6 5,3.9 4.9,6.2 6,6.8 7,4.6 6,1.6 3.4,.6 .9,2.2 0,5.4 1,8.6 3.6,10 5.9,9.2",
    ">": "0,2 4.6,5.2 0,8.4", "<": "4.6,2 0,5.2 4.6,8.4", "~": "~0,5.8 1.3,4.4 2.7,5.2 4.1,6 5.4,4.6",
    "→": "0,5.2 6.6,5.2;4.3,2.7 6.8,5.2 4.3,7.8", "°": "~1.2,0 0,1.2 1.2,2.4 2.4,1.2 1.1,0",
    "×": ".4,3 4.4,7.4;4.4,3 .4,7.4", "·": "0,5 .3,5.3",
    "ح": "~0,3.4 2,2.3 4,3 6,2.4;~6,2.4 2.6,4.6 .9,7.8 2.6,10.9 6.2,10.6",
}
# Accents sit on top of the letter, so "Näin" and "Café" work too.
ACCENTS = {
    "\u0301": "0,-1.4 1.8,-3.2", "\u0300": "0,-3.2 1.8,-1.4", "\u0308": "0,-2.3 .2,-2;2.4,-2.3 2.6,-2",
    "\u030a": "~1.2,-3.6 .3,-2.6 1.2,-1.6 2.1,-2.6 1.1,-3.6", "\u0303": "~-.4,-1.9 .8,-2.8 1.8,-2 3,-2.8",
    "\u0302": "0,-1.4 1.3,-3 2.6,-1.4", "\u030c": "0,-3 1.3,-1.4 2.6,-3", "\u0327": "~1.4,10 2,11 1,12",
}
SWAP = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "…": "...", "•": "·"}


def _strokes(spec):
    for part in spec.split(";"):
        curvy = part.startswith("~")
        yield curvy, [tuple(float(n) for n in p.split(",")) for p in part.lstrip("~").split()]


GLYPHS = {c: list(_strokes(s)) for c, s in ALPHABET.items()}
MARKS = {c: list(_strokes(s)) for c, s in ACCENTS.items()}


def _width(ch):
    return 1.2 if ch == "I" else max(x for _, pts in GLYPHS[ch] for x, _ in pts)


def _gap(size):
    """Small letters need more air between them: the pen gets fat compared to the letter."""
    return 2.1 + .8 * min(1, max(0, (22 - size) / 10))


def spell(text):
    """Text -> list of (letter, accents). None if the marker does not know the script."""
    out = []
    for ch in "".join(SWAP.get(c, c) for c in str(text)).upper():
        base, *marks = unicodedata.normalize("NFKD", ch)
        if base != " " and base not in GLYPHS:
            return None
        out.append((base, [m for m in marks if m in MARKS]))
    return out


def measure(text, size, gap=None):
    """How wide a line of marker text will be, in pixels."""
    letters, gap = spell(text) or [], gap or _gap(size)
    width = sum(3.6 if c == " " else _width(c) + gap for c, _ in letters)
    return max(0, width - gap) * size / 10


class Hand:
    """One take of a drawing. A new seed is a new take, with new wobbles."""

    def __init__(self, seed=0, shake=1.0):
        self.rng = random.Random(seed)
        self.shake = shake

    def jit(self, amount):
        return self.rng.uniform(-amount, amount) * self.shake

    def line(self, pts, curvy=False, wob=.7, close=False):
        """Points -> an SVG path that looks drawn, not computed."""
        pts = [(x + self.jit(wob), y + self.jit(wob)) for x, y in pts]
        if close:
            pts.append((pts[0][0] + self.jit(wob), pts[0][1] + self.jit(wob)))
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
        if curvy and len(pts) > 2:
            for i in range(len(pts) - 1):
                p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
                p3 = pts[min(i + 2, len(pts) - 1)]
                d += (f"C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} "
                      f"{p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} "
                      f"{p2[0]:.1f} {p2[1]:.1f}")
            return d
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            bow = min(math.hypot(x1 - x0, y1 - y0) * .02, 2.2) + .15
            d += f"Q{(x0 + x1) / 2 + self.jit(bow):.1f} {(y0 + y1) / 2 + self.jit(bow):.1f} {x1:.1f} {y1:.1f}"
        return d

    def circle(self, x, y, r, wob=None, n=9, squash=1.0):
        start = self.rng.uniform(0, 6.28)
        pts = [(x + r * math.cos(start + 6.6 * i / n), y + r * squash * math.sin(start + 6.6 * i / n))
               for i in range(n + 1)]
        return self.line(pts, curvy=True, wob=r * .035 + .2 if wob is None else wob)

    def box(self, x, y, w, h, wob=1.2):
        return self.line([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], close=True, wob=wob)

    def write(self, text, x, y, size, anchor="start", gap=None, tilt=0.0):
        """Marker text. (x, y) is the baseline. Returns one path."""
        letters, s, gap = spell(text) or [], size / 10, gap or _gap(size)
        x -= measure(text, size, gap) * {"start": 0, "middle": .5, "end": 1}[anchor]
        d, x0 = "", x
        for ch, marks in letters:
            if ch == " ":
                x += 3.6 * s
                continue
            lift = self.jit(.28) * s + (x - x0) * tilt
            todo = [(c, p, 0) for c, p in GLYPHS[ch]]
            for m in marks:
                todo += [(c, p, _width(ch) / 2 - 1.2) for c, p in MARKS[m]]
            for curvy, pts, dx in todo:
                d += self.line([(x + (px + dx) * s, y + (py - 10) * s + lift) for px, py in pts],
                               curvy, wob=.2 * s)
            x += (_width(ch) + gap) * s
        return d


def ink(d, color, width, fill="none", extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


# ---------------------------------------------------------------- movement

def flip_css(name, n, ms, loop="infinite"):
    """CSS for a flipbook with n pages, ms milliseconds each."""
    # each page stays up 3 ms too long, so there is never a blank frame between two pages
    css = f"@keyframes {name}{{0%{{visibility:visible}}{100 * (ms + 3) / (n * ms):.3f}%,100%{{visibility:hidden}}}}"
    css += f".{name}{{visibility:hidden;animation:{name} {n * ms}ms step-end {loop}}}"
    # start a third of the way into page 0, so the very first paint shows exactly one page
    return css + "".join(f".{name}{k}{{animation-delay:{(k - n - .3) * ms:.0f}ms}}" for k in range(n))


def flip(name, pages):
    return "".join(f'<g class="{name} {name}{k}">{page}</g>' for k, page in enumerate(pages))


def boil(draw, name="b", takes=3, seed=1, shake=1.0):
    """draw(hand) three times over, one page each."""
    return flip(name, [draw(Hand(seed * 101 + k * 7919, shake)) for k in range(takes)])


BOIL = flip_css("b", 3, 170)


# ---------------------------------------------------------------- people

def joint(a, b, l1, l2, bend):
    """Two bones from a towards b. Returns (knee, foot) or (elbow, hand)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    dist = math.hypot(dx, dy) or .01
    reach = min(max(dist, abs(l1 - l2) + .5), (l1 + l2) * .998)
    angle = math.atan2(dy, dx)
    k = math.acos(max(-1, min(1, (l1 * l1 + reach * reach - l2 * l2) / (2 * l1 * reach))))
    mid = (a[0] + l1 * math.cos(angle + bend * k), a[1] + l1 * math.sin(angle + bend * k))
    return mid, (a[0] + reach * math.cos(angle), a[1] + reach * math.sin(angle))


def person(hand, hip, lean=0, feet=((-8, 40), (8, 40)), hands=((-10, 26), (10, 26)), *, color="#111",
           skin="#fff", s=1.0, face=1, knees=None, elbows=None, width=3.4, hat=None, scarf=None,
           toes=(0, 0), nod=0, look=0, mouth="smile", halo=None):
    """A stick figure.

    hip: (x, y). feet and hands are offsets from the hip and from the shoulder, before scaling.
    lean: body angle in degrees. face: 1 looks right, -1 looks left.
    """
    def at(o, p):
        return o[0] + p[0] * s, o[1] + p[1] * s

    a = math.radians(lean)
    up = (math.sin(a), -math.cos(a))
    neck = hip[0] + up[0] * 31 * s, hip[1] + up[1] * 31 * s
    b = math.radians(lean + nod)
    head = neck[0] + math.sin(b) * 12.5 * s, neck[1] - math.cos(b) * 12.5 * s
    shoulder = hip[0] + up[0] * 28 * s, hip[1] + up[1] * 28 * s
    bones, shoes = [[hip, neck]], []
    for i, f in enumerate(feet):
        bend = -face if knees is None else knees[i]
        knee, foot = joint(hip, at(hip, f), 21 * s, 21 * s, bend)
        t = math.radians(toes[i])
        bones.append([hip, knee, foot])
        shoes.append([foot, (foot[0] + face * 7.5 * s * math.cos(t), foot[1] + 7.5 * s * math.sin(t))])
    for i, h in enumerate(hands):
        bend = face if elbows is None else elbows[i]
        elbow, wrist = joint(shoulder, at(shoulder, h), 15.5 * s, 15.5 * s, bend)
        bones.append([shoulder, elbow, wrist])
    d = "".join(hand.line(p, wob=.55 * s) for p in bones)
    shoe = "".join(hand.line(p, wob=.3 * s) for p in shoes)
    skull = hand.circle(*head, 9.2 * s)
    out = ""
    if halo:
        out += ink(d + shoe + skull, halo, width * s + 6)
    out += ink(d, color, width * s) + ink(shoe, color, (width + 2) * s) + ink(skull, color, width * .85 * s, skin)
    ex, ey = head[0] + face * (3.6 + look) * s, head[1] - 1.2 * s
    dots = f"M{ex:.1f} {ey:.1f}l.1 .1"
    if face and look == 0:
        dots += f"M{ex - face * 4.6 * s:.1f} {ey:.1f}l.1 .1"
    grin = {"smile": [(-1.5, 3), (1.5, 4.6), (4.8, 2.6)], "oh": None, "flat": [(0, 4), (4.5, 3.8)],
            "ouch": [(-1, 4.6), (1.6, 3), (4.4, 4.8)]}[mouth]
    out += ink(dots, color, 2.7 * s)
    if grin:
        out += ink(hand.line([(head[0] + face * x * s, head[1] + y * s) for x, y in grin], True, .15 * s), color, 1.9 * s)
    else:
        out += ink(hand.circle(head[0] + face * 2.4 * s, head[1] + 4 * s, 1.7 * s, .1), color, 1.6 * s)
    if hat:
        px, py = math.cos(b), math.sin(b)

        def h(x, y):
            return head[0] + (x * px - y * py * -1 * -1) * s, head[1] + (x * py + y * px) * s
        cap = hand.line([h(-10, -3.6), h(-8.6, -9.6), h(0, -13.4), h(8.6, -9.6), h(10, -3.6)], True, .4 * s)
        out += ink(cap + "Z", color, 2.4 * s, hat) + ink(hand.line([h(-10.6, -3.4), h(10.6, -3.4)], wob=.4 * s), color, 4.2 * s)
        out += ink(hand.circle(*h(0, -15.6), 2.9 * s, .3), color, 2 * s, hat)
    if scarf:
        tail = [(neck[0], neck[1]), (neck[0] - face * 11 * s, neck[1] + (2 + hand.jit(3)) * s),
                (neck[0] - face * 23 * s, neck[1] + (-2 + hand.jit(5)) * s)]
        out += ink(hand.line([(neck[0] - 5 * s, neck[1] - .5 * s), (neck[0] + 6 * s, neck[1] + .5 * s)]), scarf, 6 * s)
        out += ink(hand.line(tail, True), scarf, 5.4 * s)
    return out


def run_pose(phase, stride=1.0):
    """Feet, hands, bounce for one moment of a run (phase 0 to 1)."""
    path = [(13, 38), (3, 41), (-9, 40), (-20, 34), (-26, 20), (-15, 11), (5, 13), (18, 25)]

    def foot(p):
        p = (p % 1) * 8
        i, f = int(p) % 8, p - int(p)
        (x0, y0), (x1, y1) = path[i], path[(i + 1) % 8]
        return (x0 + (x1 - x0) * f) * stride, y0 + (y1 - y0) * f

    swing = math.cos(phase * 2 * math.pi)
    hands = ((-13 * swing + 2, 15 - 7 * max(0, -swing) - 2 * max(0, swing)),
             (13 * swing + 2, 15 - 7 * max(0, swing) - 2 * max(0, -swing)))
    toe = [35 if .28 < (phase + o) % 1 < .62 else -12 if (phase + o) % 1 > .8 else 0 for o in (0, .5)]
    return dict(feet=(foot(phase), foot(phase + .5)), hands=hands, toes=toe), 2.6 * math.cos(phase * 4 * math.pi - .8)


# ---------------------------------------------------------------- posters

def poster(name, w, h, body, css="", alt="", bg="#fff", edge=None, tape=None, seed=3, still=""):
    """Wrap a drawing in a paper sheet and give back a finished SVG."""
    hand = Hand(seed)
    m = 5
    top = [(m + (w - 2 * m) * i / 6, m) for i in range(7)]
    right = [(w - m, m + (h - 2 * m) * i / 4) for i in range(1, 5)]
    sheet = hand.line(top + right + [(w - x, h - y) for x, y in top[1:]] + [(m, h - m - (h - 2 * m) * i / 4) for i in range(1, 4)],
                      close=True, wob=1.3)
    paper = f'<path d="{sheet}Z" fill="{bg}" stroke="{edge or bg}" stroke-width="2" stroke-linejoin="round"/>'
    strips = "".join(f'<path d="M{x - 24} {y - 7}l48 {t}l-1 13l-48 {-t}z" fill="{tape}" opacity=".85"/>'
                     for x, y, t in ([(w * .5, 8, 2)] if w < 300 else [(w * .12, 8, -4), (w * .88, 8, 5)])) if tape else ""
    calm = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.b0" + still + "{visibility:visible!important}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{escape(alt, quote=True)}"><title>{escape(alt)}</title><style>{BOIL}{css}{calm}</style>'
            f'<clipPath id="sheet"><path d="{sheet}Z"/></clipPath>{paper}<g clip-path="url(#sheet)">{body}</g>{strips}</svg>')
