"""Draws the notebook half of the README. Run it with: python studio/build.py"""
import math
import random
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from doodle import Hand, boil, flip, flip_css, ink, measure, person, poster, spell  # noqa: E402
from props import (BLUE, GREEN, INK, NIGHT, ORANGE, PAPER, PINK, WHITE, YELLOW, camel, laptop, note, pigeon, pyramid, sauna, sign, smoke, splat,
                   spruce)  # noqa: E402

IMAGES = Path(__file__).parent.parent / "images"
GROUND = 168


def card(name, tag, corner, title, lines, scene=None, frames=(), ms=170, *, bg=PAPER, fg=INK, accent=ORANGE, css="", extra="", alt=""):
    """One small poster: a commit tag, a drawing, and what actually happened."""
    w, h = 265, 244
    seed = sum(map(ord, name)) + len(title)
    for text, size in [(title, 11.2)] + [(line, 8) for line in lines]:
        if measure(text, size) > w - 32:
            print(f"   too wide in {name}: {text} ({measure(text, size):.0f} px)")

    def words(p):
        chip = measure(tag, 10) + 16
        out = ink(p.line([(15, 14), (15 + chip, 13), (16 + chip, 34), (14, 35)], close=True, wob=.9), accent, 2.6, accent)
        out += ink(p.write(tag, 23, 29.4, 10), bg if accent != WHITE else INK, 2.4) + ink(p.write(corner, w - 17, 29, 8.5, "end"), accent, 1.9)
        out += ink(p.line([(16, GROUND), (90, GROUND), (170, GROUND), (w - 16, GROUND)], True, .9), fg, 2.8)
        out += ink(p.write(title, 18, 194, 11.2), fg, 2.5)
        return out + "".join(ink(p.write(line, 18, 212 + k * 15, 8), fg, 1.65) for k, line in enumerate(lines))

    body = boil(lambda p: words(p) + (scene(p) if scene else ""), seed=seed)
    if frames:
        css += flip_css("m", len(frames), ms)
        body += flip("m", [f(Hand(seed * 7 + k)) for k, f in enumerate(frames)])
    return poster(name, w, h, body + extra, css, alt, bg, edge=fg if bg == PAPER else bg, seed=seed, still=",.m0")


# ---------------------------------------------------------------- same guy, drawn by hand

def hello():
    """He lives in Lahti. There is a pyramid. Nobody talks about it."""
    w, h, floor, loop, x0, x1 = 805, 356, 240, 15.0, -60, 870
    soft, path = "#a9c4ea", [(17, 41), (5, 41), (-10, 41), (-17, 37), (-6, 33), (10, 36)]

    def lahti(p):
        out = "".join(spruce(p, x, floor, t, c) for x, t, c in ((52, 60, soft), (24, 82, WHITE), (84, 72, WHITE), (292, 56, soft), (318, 78, WHITE), (490, 74, WHITE),
                                                              (522, 52, soft), (676, 58, soft), (704, 86, WHITE), (742, 62, soft), (776, 78, WHITE)))
        out += sign(p, 146, floor, "LAHTI", WHITE, BLUE, 11) + sauna(p, 214, floor, WHITE, YELLOW) + smoke(p, 252, floor - 50, soft)
        out += pyramid(p, 338, floor, 128, 84, WHITE) + camel(p, 598, floor, WHITE, BLUE, ORANGE)
        out += ink(p.write("RANDOMLY EGYPTIAN", 448, 160, 9.5), YELLOW, 2) + ink(p.line([(444, 158), (432, 162), (424, 172)], True) + p.line([(424, 163), (424, 173), (433, 170)]), YELLOW, 2.4)
        return out + ink(p.line([(6 + k * 66, floor) for k in range(13)], True, .9), WHITE, 3)

    def words(p):
        out = ink(p.write("HI, I'M YAYA", 34, 84, 56), WHITE, 9.5)
        out += ink(p.write("SAME GUY, DRAWN BY HAND. ONE PIGEON PROBLEM.", 36, 122, 15), WHITE, 2.9)
        out += ink("".join(p.line([(0, y), (270, y), (540, y), (w, y)], True, 1) for y in (260, 291, 322)), "#7fa6dc", 2.4)
        lines = (("SOFTWARE + SYSTEMS ENGINEERING @ LUT UNIVERSITY", "DONE IN: 2029"), ("BUILDING ZEYADA.AI, SO AI GETS EVERY DIALECT", "STAGE: CONCEPT"),
                 ("INTO RUNNING, HYROX AND (SOON) DRUMS", "NEIGHBOURS: WARNED"))
        for k, (line, status) in enumerate(lines):
            y = 282 + k * 31
            out += ink(p.write(str(k + 1), 22, y, 13), YELLOW, 2.8) + ink(p.write(line, 48, y, 12.5), WHITE, 2.4) + ink(p.write(status, 782, y, 10, "end"), "#c4d8f4", 2)
        return out

    def bib(p):
        out = ink(p.box(0, 0, 148, 92, 1.6), INK, 3, WHITE) + f'<path d="M2 2h144v19h-144z" fill="{ORANGE}"/>'
        out += ink(p.write("PILOTWAR", 74, 17, 11.5, "middle", 4), WHITE, 2.6) + ink(p.write("81", 74, 80, 48, "middle"), INK, 9)
        for x, y in ((8, 8), (140, 8), (8, 84), (140, 84)):
            out += ink(p.circle(x, y, 2.2, .3), INK, 1.6, WHITE)
        return f'<g transform="translate(630 22) rotate(-4)">{out}</g>'

    def walk(k):
        def draw(p):
            hip = (0, -41 + (1.4 if k % 3 == 0 else 0))
            you = person(p, hip, lean=7, nod=16, feet=(path[k], path[(k + 3) % 6]), hands=((17, 9), (20, 10)), color=WHITE, skin=BLUE, hat=ORANGE, scarf=ORANGE, halo=BLUE)
            return you + laptop(p, 19, -55, WHITE, YELLOW)
        return draw

    css = flip_css("r", 6, 130) + flip_css("f", 2, 130)
    css += f"@keyframes go{{from{{transform:translateX({x0}px)}}to{{transform:translateX({x1}px)}}}}.go{{animation:go {loop}s linear infinite}}"
    drops = ""
    # the pigeon misses. every time.
    for k, (x, y) in enumerate(((146, 180), (252, 190), (402, 155), (628, 176), (704, 152))):
        t, fall, top = (x + 70 - x0) / (x1 - x0) * 100, 2.6, 150 - y
        css += (f"@keyframes d{k}{{0%,{t:.2f}%{{opacity:0;transform:translateY({top}px)}}{t + .01:.2f}%{{opacity:1;transform:translateY({top}px);"
                f"animation-timing-function:ease-in}}{t + fall:.2f}%{{opacity:1;transform:none}}{t + fall + .01:.2f}%,100%{{opacity:0}}}}"
                f".d{k}{{opacity:0;animation:d{k} {loop}s linear infinite}}"
                f"@keyframes s{k}{{0%{{opacity:0}}{t + fall:.2f}%{{opacity:1}}98%,100%{{opacity:0}}}}.s{k}{{opacity:0;animation:s{k} {loop}s step-end infinite}}")
        drops += f'<g class="d{k}">{ink(f"M{x} {y - 9}q3.4 7 0 9q-3.4 -2 0 -9z", WHITE, 2, WHITE)}</g><g class="s{k}">{splat(Hand(k), x, y, WHITE)}</g>'
    css += "@keyframes snow{from{transform:translateY(0)}to{transform:translateY(116px)}}"
    rng, flakes = random.Random(4), ""
    for k in range(3):
        css += f".n{k}{{animation:snow {4.4 + k * 1.4:.1f}s linear infinite}}"
        dots = "".join(f"M{rng.uniform(8, 798):.0f} {126 + i * 5.3:.0f}l.1 .1" for i in range(22))
        flakes += f'<g class="n{k}">' + "".join(f'<path d="{dots}" transform="translate(0 {dy})" stroke="{WHITE}" stroke-width="{2.6 + k * .9:.1f}" stroke-linecap="round"/>' for dy in (0, -116)) + "</g>"
    bird = flip("f", [pigeon(Hand(3), -70, -84, 1, WHITE, BLUE, .95), pigeon(Hand(5), -70, -84, -1, WHITE, BLUE, .95)])
    body = f'<svg x="0" y="126" width="{w}" height="113" viewBox="0 126 {w} 113" opacity=".8">{flakes}</svg>' + boil(lahti, seed=2) + boil(words, seed=5) + boil(bib, seed=8) + drops
    body += f'<g class="go"><g transform="translate(0 {floor})">{bird}{flip("r", [walk(k)(Hand(40 + k)) for k in range(6)])}</g></g>'
    return poster("hello", w, h, body, css, "Hi, I'm Yaya. Same guy, drawn by hand, one pigeon problem. He walks through snowy Lahti typing on his laptop, past spruces, a sauna, "
                  "a random pyramid and a camel in a scarf, while a pigeon drops things on everything except him. Software and systems engineering at LUT University, done in 2029. "
                  "Building Zeyada.ai, so AI gets every dialect, concept stage. Into running, Hyrox and soon drums, neighbours warned.", BLUE, still=",.r0,.f0")


# ---------------------------------------------------------------- the CV, in 8 commits

def log():
    w, h = 265, 244
    dots = [(26 + k * 30.5, 212 - (22 if k in (2, 3, 4) else 0)) for k in range(8)]

    def words(p):
        out = "".join(ink(p.write(line, 20, 58 + k * 47, 34), INK, 7) for k, line in enumerate(("MY CV", "IN 8", "COMMITS")))
        rail = p.line([dots[0], dots[1], (117, 212), (178, 212), dots[5], dots[6], dots[7]], True, .8)
        branch = p.line([dots[1], (74, 196), dots[2], dots[3], dots[4], (164, 196), dots[5]], True, .8)
        return out + ink(rail + branch, INK, 4) + "".join(ink(p.circle(*d, 7.5), INK, 4, ORANGE) for d in dots) + ink(p.write("0 ROLLBACKS", 136, 107, 9), WHITE, 2.2)

    pages = ["".join(ink(Hand(k * 9 + i).circle(*d, 7.5), INK, 4, WHITE) for i, d in enumerate(dots[:k + 1])) for k in range(8)]
    return poster("cv-0", w, h, boil(words, seed=77) + flip("m", pages), flip_css("m", 8, 420), "My CV in 8 commits. 0 rollbacks.", ORANGE, seed=20, still=",.m7")


def freelance():
    top, look = (158, 56), dict(color=INK, skin=WHITE)
    moves = [((15, -26), 4, 0, 150), ((22, -8), 14, 3, 134), ((18, 14), 27, 7, 114), ((4, 26), 38, 9, 98), ((18, 8), 22, 5, 116), ((19, -14), 9, 1, 138)]

    def tower(p):
        d = p.line([(158, GROUND), (158, 56)]) + p.line([(144, GROUND), (158, 146), (172, GROUND)]) + p.line([(150, 56), (212, 56)])
        return ink(d, INK, 3.4) + ink(p.circle(158, 56, 5) + p.circle(206, 56, 5), INK, 2.8, WHITE)

    def haul(hands, lean, dip, y):
        def f(p):
            hip = (98, 127 + dip)
            out = person(p, hip, lean=lean, feet=((-7, GROUND - hip[1]), (7, GROUND - hip[1])), hands=(hands, (hands[0] + 3, hands[1] + 2)), hat=ORANGE, **look)
            a = math.radians(lean)
            hx, hy = hip[0] + math.sin(a) * 28 + hands[0], hip[1] - math.cos(a) * 28 + hands[1]
            cords = p.line([(hx, hy), top]) + p.line([(206, 56), (206, y - 20)])
            site = ink(p.box(182, y - 20, 48, 34), INK, 3, WHITE) + ink(p.line([(182, y - 11), (230, y - 11)]), INK, 2.2)
            site += ink(f"M187 {y - 15.5:.1f}l.1 .1M192 {y - 15.5:.1f}l.1 .1M197 {y - 15.5:.1f}l.1 .1", ORANGE, 3.2)
            site += ink(p.write("SHOP", 206, y + 7, 9.5, "middle"), INK, 2)
            return ink(cords, INK, 2.2) + out + site
        return f
    return card("cv-1", "INIT", "2021-2023", "FREELANCE DEV + DESIGNER", ["PULLED LANDING PAGES AND WEB", "SHOPS LIVE FOR REAL CLIENTS."],
                tower, [haul(*m) for m in moves], 150, accent=ORANGE,
                alt="Init: freelance developer and designer, 2021 to 2023. Pulled landing pages and web shops live for real clients.")


def hack_club():
    steps = [((13, 40), (-36, 38)), ((0, 31), (-19, 40)), ((-36, 38), (13, 40)), ((-19, 40), (0, 31))]

    def f(k):
        def draw(p):
            hop = (0, 1.5, 0, 1.5)[k]
            sled = p.line([(138, 153), (232, 153)]) + p.line([(146, 153), (146, 98)]) + p.line([(222, 153), (222, 118)])
            heads = ""
            for i, (x, y) in enumerate(((164, 142), (184, 142), (204, 142), (174, 124), (194, 124), (184, 106))):
                y += (hop if i % 2 else -hop)
                heads += ink(p.circle(x, y, 9.5), WHITE, 2.8, NIGHT)
                heads += ink(f"M{x - 3} {y - 1:.1f}l.1 .1M{x + 3} {y - 1:.1f}l.1 .1", WHITE, 2.4)
                heads += ink(p.line([(x - 3, y + 3), (x, y + 4.6), (x + 3, y + 3)], True, .2), WHITE, 1.7)
            wheels = "".join(ink(p.circle(x, 161, 6.5), WHITE, 3, NIGHT) + ink(p.line([(x - 4 * math.cos(k * .8), 161 - 4 * math.sin(k * .8)), (x + 4 * math.cos(k * .8), 161 + 4 * math.sin(k * .8))], wob=.2), WHITE, 1.8) for x in (158, 210))
            dash = "".join(p.line([(x - k * 9, GROUND + 6), (x + 14 - k * 9, GROUND + 6)]) for x in (52, 88, 124, 160, 196, 232) if x - k * 9 > 18)
            wind = p.line([(24, 96), (44, 96)]) + p.line([(16, 110), (34, 110)]) if k % 2 else p.line([(18, 102), (40, 102)])
            return ink(sled, WHITE, 3.8) + heads + wheels + ink(dash + wind, "#6d7078", 2.4) + person(
                p, (84, 128 + hop), lean=55, nod=-22, feet=steps[k], hands=((26, 2), (29, -8)), color=WHITE, skin=NIGHT, hat=YELLOW, mouth="ouch")
        return draw
    return card("cv-2", "FEAT", "2024-2026", "HACK CLUB ALEXANDRIA", ["FOUNDED IT. PUSHED 20+ PEOPLE", "INTO CODING, WORKSHOP BY WORKSHOP."],
                None, [f(k) for k in range(4)], 140, bg=NIGHT, fg=WHITE, accent=YELLOW,
                alt="Feat: founder and leader of Hack Club Alexandria, 2024 to 2026. Pushed more than 20 people into coding with hands-on workshops.")


def model_un():
    grip = [((27, 0), (6, 9)), ((17, 5), (16, 4)), ((6, 9), (27, 0)), ((16, 4), (17, 5))]

    def f(k):
        def draw(p):
            slide = -k * 2.5
            hip = (76, 131)
            a = math.radians(-24)
            sx, sy = hip[0] + math.sin(a) * 28, hip[1] - math.cos(a) * 28
            far = max(grip[k], key=lambda g: g[0])
            rope = p.line([(sx + far[0], sy + far[1]), (128, 134), (164 + slide, 156)], True, 1.2) + p.line([(sx + 6, sy + 9), (52, 140), (40, 160), (58, 164)], True, 1)
            x = 164 + slide
            sled = p.line([(x, 160), (x + 78, 160)])
            pc = ink(p.box(x + 10, 98, 56, 42), INK, 3.2, WHITE) + ink(p.line([(x + 38, 140), (x + 38, 152)]) + p.line([(x + 24, 153), (x + 52, 153)]), INK, 3.2)
            face = p.write("X", x + 24, 119, 7) + p.write("X", x + 45, 119, 7) + p.line([(x + 28, 130), (x + 38, 126), (x + 48, 130)], True, .3)
            puff = smoke(p, x + 38, 96, INK) + smoke(p, x + 54, 94, INK)
            return ink(rope, BLUE, 3.4) + ink(sled, INK, 4) + pc + ink(face, INK, 2.2) + puff + person(
                p, hip, lean=-24, nod=20, feet=((26, 37), (10, 37)), hands=grip[k], hat=BLUE, skin=WHITE, color=INK, mouth="ouch", toes=(-20, -10))
        return draw
    return card("cv-3", "FIX", "2025-2026", "IT + MEDIA, IEPMUN", ["DRAGGED A MODEL UN'S TECH THROUGH", "10 COMMITTEE SESSIONS. NOTHING DIED."],
                None, [f(k) for k in range(4)], 170, bg=YELLOW, accent=BLUE,
                alt="Fix: IT and media specialist at the AASTMT IEPMUN Model UN conference, 2025 to 2026. Ran registration and IT through 10 committee sessions with no major disruption.")


def university():
    books = [("MATHS", ORANGE), ("LINUX", YELLOW), ("PYTHON", WHITE), ("A11Y", PINK), ("SOFTWARE", ORANGE), ("STATS", YELLOW)]

    def book(p, x, y, k, turn=0):
        name, color = books[k]
        return f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn})">' + ink(p.box(-31, -14, 62, 14, .7), INK, 2.6, color) + ink(p.write(name, 0, -3.6, 7, "middle"), INK, 1.8) + "</g>"

    def f(k):
        def draw(p):
            n = min(k + 1, 6)
            out = ""
            if k < 6:
                sway = (0, 0, 1, 2, 4, 9)[k]
                out += person(p, (92, 131), lean=(10, 10, 6, 0, -6, -12)[k], feet=((22, 6), (24, 37)), knees=(-1, -1), hands=((22, 11), (24, 12)) if k < 4 else ((14, -22), (20, -16)),
                              color=WHITE, skin=BLUE, hat=YELLOW, mouth="smile" if k < 3 else "oh", nod=(8, 4, -4, -14, -22, -24)[k])
                out += ink(p.line([(76, 134), (106, 134)]) + p.line([(80, 134), (80, GROUND)]) + p.line([(102, 134), (102, GROUND)]), WHITE, 3)
                out += "".join(book(p, 184 - sway * i * .8, GROUND - 1 - i * 15, i, -sway * i * .35) for i in range(n))
                if k < 4:
                    out += laptop(p, 113, 112, WHITE, YELLOW)
            else:
                spots = [(150, 1, 4), (92, 1, -5), (122, 15, 7), (76, 17, 12), (104, 31, -9), (132, 32, 14)]
                hop = 2 if k == 6 else 0
                out += "".join(book(p, x, GROUND - y - hop * i, i, t) for i, (x, y, t) in enumerate(spots))
                out += ink(p.line([(178, GROUND - 3), (190, GROUND - 5)]), WHITE, 5)
                out += ink(p.line([(98, GROUND - 52), (100, GROUND - 60), (108, GROUND - 64), (116, GROUND - 60), (118, GROUND - 52)], True, .4) + "Z", WHITE, 2.6, YELLOW) + ink(p.circle(108, GROUND - 67, 3, .2), WHITE, 2.4, YELLOW)
                out += ink(p.write("STACK OVERFLOW", 132, 74 if k % 2 else 76, 11, "middle"), YELLOW, 2.6)
            return out
        return draw
    return card("cv-4", "BUILD", "2026-2029", "LUT UNIVERSITY", ["BSC SOFTWARE + SYSTEMS ENGINEERING.", "STUDY, SLEEP, STACK, REPEAT."],
                None, [f(k) for k in range(10)], 420, bg=BLUE, fg=WHITE, accent=YELLOW,
                alt="Build: BSc in software and systems engineering at LUT University, 2026 to 2029. Books on maths, Linux, Python, accessibility, software and statistics stack up until they overflow.")


def hackathon():
    # catch, drive, finish, recover
    beats = [(22, (28, 0), 26), (2, (25, 4), 6), (-20, (9, 10), -26), (2, (22, 7), -8)]

    def f(k):
        def draw(p):
            lean, hands, blade = beats[k]
            crew = ""
            for i, x in enumerate((78, 132)):
                hip = (x, 134)
                a = math.radians(lean)
                hx, hy = hip[0] + math.sin(a) * 28 + hands[0], hip[1] - math.cos(a) * 28 + hands[1]
                crew += person(p, hip, lean=lean, feet=((26, 8), (28, 9)), hands=(hands, hands), color=INK, skin=WHITE, hat=ORANGE if i else None, mouth="ouch" if k == 1 else "smile")
                crew += ink(p.line([(hx, hy), (hx + blade, 170)]), INK, 3.2) + ink(p.line([(hx + blade - 3, 164), (hx + blade + 3, 177)]), ORANGE, 6)
            hull = ink(p.line([(34, 132), (232, 132), (216, 162), (50, 162)], close=True), INK, 3.4, WHITE)
            hull += ink(p.line([(37, 141), (228, 141)]), INK, 2.2) + ink("M46 137l.1 .1M53 137l.1 .1M60 137l.1 .1", ORANGE, 3.6)
            hull += ink(p.write("> PYTHON GAME.PY" + ("_" if k % 2 else ""), 58, 156, 8), INK, 1.8)
            cox = pigeon(p, 212, 124, 0, INK, WHITE, .9, face=-1, beak=ORANGE)
            shout = ink(p.write("PUSH!", 206, 84, 11 if k == 1 else 9, "middle"), ORANGE, 2.6) + ink(p.line([(208, 90), (207, 98)]), ORANGE, 2.4) if k < 2 else ""
            sea = p.line([(16 + n * 9, 171 + (4 if (n + k) % 2 else -2)) for n in range(27)], True, .5)
            return crew + hull + cox + shout + ink(sea, BLUE, 3)
        return draw
    return card("cv-5", "PUSH", "OCT 2026", "B.A.L.L.S. HACKATHON", ["PYTHON TERMINAL GAME IN 48 HOURS.", "TEAM OF 2, SAME BOAT, 1 LOUD PIGEON."],
                None, [f(k) for k in range(4)], 230, accent=ORANGE,
                alt="Push: a Python arcade game for the terminal, built in 48 hours by a team of 2 at the B.A.L.L.S. hackathon, October 2026. A pigeon shouts push.")


def survey():
    path = [(17, 41), (5, 41), (-10, 41), (-17, 37), (-6, 33), (10, 36)]

    def works(p):
        out = ink(p.box(190, 118, 54, 50), INK, 3.2, WHITE) + ink(p.line([(190, 118), (203, 106), (203, 118), (217, 106), (217, 118), (231, 106), (231, 118)]), INK, 3)
        out += ink(p.box(196, 78, 11, 32, .8) + p.box(214, 84, 11, 26, .8), INK, 3, WHITE)
        out += ink(p.box(180, 130, 72, 19), GREEN, 3, WHITE) + ink(p.write("100% ECO", 216, 144, 8.6, "middle"), GREEN, 2)
        return out + smoke(p, 201, 74, INK) + smoke(p, 220, 80, INK)

    def f(k):
        def draw(p):
            hip = (96, 127 + (1.5 if k % 3 == 0 else 0))
            load = ""
            for x, bars in ((-25, (8, 14, 11)), (25, (6, 11, 17))):
                x, y = hip[0] + x, hip[1] + 6
                load += ink(p.line([(x - 5, y + 5), (x, y - 4), (x + 5, y + 5)], True, .4), INK, 2.8) + ink(p.box(x - 14, y + 5, 28, 25, .8), INK, 3, WHITE)
                for i, tall in enumerate(bars):
                    load += ink(p.line([(x - 8 + i * 8, y + 26), (x - 8 + i * 8, y + 26 - tall)], wob=.3), GREEN if i == 2 else INK, 4.4)
            return person(p, hip, lean=3, feet=(path[k], path[(k + 3) % 6]), hands=((-25, 27), (25, 27)), color=INK, skin=WHITE, hat=GREEN, mouth="flat") + load
        return draw
    return card("cv-6", "TEST", "RESEARCH", "GREENWASHING SURVEY", ["CARRIED ANSWERS FROM ACROSS EGYPT", "TO PYTHON. WHO CAN SPOT FAKE GREEN?"],
                works, [f(k) for k in range(6)], 150, accent=GREEN,
                alt="Test: a greenwashing and renewable energy survey. Analysed answers from across Egypt in Python to see who can spot greenwashing, and charted the misinformation.")


def guild():
    beats = [(127, ((-6, 41), (6, 41))), (137, ((25, 31), (-22, 31))), (147, ((27, 21), (-30, 20))), (147, ((27, 21), (-30, 20))), (137, ((25, 31), (-22, 31)))]

    def f(k):
        def draw(p):
            y, feet = beats[k]
            cy = y - 79
            ball = ink(p.circle(132, cy, 19), WHITE, 3.2, NIGHT)
            for g in (-11, 0, 11):
                r = math.sqrt(19 ** 2 - g * g)
                ball += ink(p.line([(132 - r, cy + g), (132, cy + g + 2.5), (132 + r, cy + g)], True, .4) + p.line([(132 + g, cy - r), (132 + g * 1.25, cy), (132 + g, cy + r)], True, .4), "#8b8f99", 2)
            for i in range(8):
                a = i * .785 + (k % 2) * .39
                if math.sin(a) < .75:
                    ball += ink(p.line([(132 + math.cos(a) * 25, cy + math.sin(a) * 25), (132 + math.cos(a) * 32, cy + math.sin(a) * 32)]), (PINK, YELLOW)[i % 2], 3)
            crowd = ""
            for i, x in enumerate((38, 66, 200, 230)):
                hop = 5 * ((i + k) % 2)
                crowd += person(p, (x, GROUND - 20 - hop), feet=((-6, 38), (6, 38)), hands=((-12, -24 + hop), (12, -24 - hop)), color=(PINK, YELLOW)[i % 2], skin=NIGHT, s=.5, face=1 if x < 132 else -1, width=4.6)
            tune = note(p, 26 + k * 2, 82 - k * 2, YELLOW, .8) + note(p, 228 - k * 2, 74 + k * 2, PINK, .8)
            return crowd + tune + person(p, (132, y), feet=feet, hands=((-15, -23), (15, -23)), color=WHITE, skin=NIGHT, mouth="ouch" if k in (2, 3) else "smile") + ball
        return draw
    return card("cv-7", "MERGE", "DEC 2026-NOW", "SOSA GUILD", ["EVENTS MANAGER. CARRIES THE PARTY", "FOR SOFTWARE ENGINEERING STUDENTS."],
                None, [f(k) for k in range(5)], 200, bg=NIGHT, fg=WHITE, accent=PINK,
                alt="Merge: events manager at SOSA, the LUT student guild, since December 2026. Plans and runs academic and social events for software and systems engineering students.")


def zeyada():
    beats = [(147, 6, (22, 6), (102, 128)), (135, 3, (22, 0), (102, 110)), (127, 2, (17, -25), (100, 72)), (127, 2, (17, -25), (134, 66)),
             (127, 2, (18, -22), (164, 86)), (127, 2, (20, -14), (134, 82)), (135, 3, (22, -4), (104, 104))]

    def robot(p):
        out = ink(p.line([(212, GROUND), (212, 128)]) + p.line([(194, GROUND), (230, GROUND)]), INK, 3.6)
        out += ink(p.line([(212, 80), (212, 72)]), INK, 3) + ink(p.circle(212, 69, 3.4), INK, 2.6, WHITE)
        return out + ink(p.box(180, 80, 64, 48, 1.6), INK, 3.6, WHITE)

    def f(k):
        def draw(p):
            y, lean, hands, (bx, by) = beats[k]
            spread = 12 if k == 0 else 7
            hit = "".join(p.line([(168 + dx, 86 + dy), (168 + dx * 1.9, 86 + dy * 1.9)]) for dx, dy in ((-2, -10), (-9, 5), (-10, -5), (0, 11))) if k == 4 else ""
            ball = ink(p.circle(bx, by, 11), INK, 3, YELLOW) + ink(p.write("7", bx, by + 5.6, 11, "middle"), INK, 2.8)
            return person(p, (76, y), lean=lean, feet=((-spread, GROUND - y), (spread, GROUND - y)), hands=(hands, (hands[0] + 4, hands[1] + 3)), color=INK, skin=WHITE, hat=WHITE) + ball + ink(hit, INK, 2.8)
        return draw

    def says(text, happy):
        def draw(p):
            w = measure(text, 9) + 16
            out = ink(p.box(238 - w, 44, w, 20, 1), INK, 2.6, WHITE) + ink(p.write(text, 238 - w / 2, 58.6, 9, "middle"), INK, 2.1)
            eyes = p.line([(194, 102), (199, 95), (204, 102)], True, .3) + p.line([(220, 102), (225, 95), (230, 102)], True, .3) if happy else p.circle(199, 98, 4, .2) + p.circle(225, 100, 3, .2)
            mouth = p.line([(199, 111), (212, 119), (225, 111)], True, .4) if happy else p.line([(202, 115), (209, 112), (216, 116), (223, 113)], True, .3)
            return out + ink(eyes + mouth, INK, 3)
        return draw
    css = ("@keyframes no{0%{opacity:1}58%,100%{opacity:0}}@keyframes ya{0%{opacity:0}58%,100%{opacity:1}}"
           ".no{animation:no 4.76s step-end infinite}.ya{opacity:0;animation:ya 4.76s step-end infinite}")
    face = f'<g class="no">{boil(says("SEVEN?", False), seed=3)}</g><g class="ya">{boil(says("7ABIBI!", True), seed=4)}</g>'
    return card("cv-8", "WIP", "2026-NOW", "FOUNDER, ZEYADA.AI", ["TEACHING AI LANGUAGE, DIALECT AND", "CULTURE. STEP 1: 7 IS A LETTER (ح)."],
                robot, [f(k) for k in range(7)], 170, bg=ORANGE, accent=WHITE, css=css, extra=face,
                alt="Work in progress: founder of Zeyada.ai since 2026, concept stage. A context layer that helps AI adapt to the language, dialect and culture a person chooses, starting with Arabic. The robot learns that 7 is a letter, as in 7abibi.")


# ---------------------------------------------------------------- things on this GitHub

def troll():
    cell, ox, oy = 37, 40, 50

    def spot(c, r):
        return ox + c * cell + cell / 2, oy + r * cell + cell / 2

    def gem(p, c, r, color):
        x, y = spot(c, r)
        return ink(p.line([(x, y - 11), (x + 10, y), (x, y + 11), (x - 10, y)], close=True, wob=.8), INK, 2.8, color)

    def gate(p, c, r, open_=False):
        x, y = spot(c, r)
        d = "".join(p.line([(x + i, y - 14), (x + i, y - 6 if open_ else y + 14)]) for i in (-10, 0, 10))
        return ink(d + p.line([(x - 15, y - 13), (x + 15, y - 13)]) + ("" if open_ else p.line([(x - 15, y + 10), (x + 15, y + 10)])), INK, 3)

    def f(k):
        spots = [(0, 1), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1)]

        def draw(p):
            if k in (6, 7):
                return ink(p.write("TROLLED!", 132, 124 + k % 2 * 3, 30, "middle"), INK, 7)
            c, r = spots[min(k, 5)] if k < 6 else spots[0]
            x, y = spot(c, r)
            opened = k > 3
            out = gem(p, 4, 2, GREEN) + gate(p, 3, 1) + gate(p, 4, 1, opened) + gate(p, 2, 1) + gate(p, 0, 2) + gate(p, 2, 2) + gate(p, 0, 0)
            out += gem(p, 2, 0, ORANGE) if k < 3 else ""
            out += ink(p.circle(x, y, 12.5), INK, 3, WHITE) + ink(f"M{x - 4} {y - 2}l.1 .1M{x + 4} {y - 2}l.1 .1", INK, 3.2)
            return out + ink(p.line([(x - 4, y + 4), (x, y + 6), (x + 4, y + 4)], True, .2), INK, 2)
        return draw
    return card("repo-troll", "GAME", "JAVASCRIPT", "TROLL GAME", ["10 LEVELS. SOME GATES OPEN. SOME", "SAY 'TROLLED!' AND RESET YOU."],
                None, [f(k) for k in range(9)], 380, bg=YELLOW, accent=INK,
                alt="Troll game, JavaScript: 10 small puzzle levels. Some gates open. Some say trolled and reset you.")


def store():
    def shoe(p, squeeze):
        def q(x, y):
            return 132 + x * squeeze, 122 + y
        body = [q(-46, -30), q(-30, -34), q(-22, -24), q(2, -14), q(28, -8), q(46, 0), q(48, 12), q(-46, 12)]
        out = ink(p.line(body, True, .8, True), INK, 3.4, WHITE) + ink(p.line([q(-48, 12), q(0, 14), q(50, 12), q(48, 20), q(-46, 20)], True, .6, True), INK, 3.2, ORANGE)
        for i in range(4):
            out += ink(p.line([q(-16 + i * 11, -18 + i * 4), q(-8 + i * 11, -26 + i * 4)], wob=.4), INK, 3)
        return out + ink(p.line([q(-40, 0), q(-10, 4), q(20, 0)], True, .8), ORANGE, 4.4)

    def f(k):
        def draw(p):
            squeeze = (1, .8, .42, -.42, -.8, -1, -.8, -.42, .42, .8)[k]
            stand = ink(p.line([(84, 146), (180, 146), (172, GROUND), (92, GROUND)], close=True), INK, 3.2, WHITE) + ink(p.write("0 LEFT", 132, 161.5, 9, "middle"), INK, 2.1)
            shine = "".join(p.line([(132 + math.cos(a) * 62, 104 + math.sin(a) * 50), (132 + math.cos(a) * 74, 104 + math.sin(a) * 60)]) for a in (3.5, 4.1, 4.71, 5.3, 5.9)) if k % 2 else ""
            return shoe(p, squeeze) + stand + ink(shine, BLUE, 3)
        return draw
    return card("repo-kay", "DEMO", "HTML + CSS", "KAY STORE", ["A WHOLE ONLINE SHOE SHOP WITH", "NO SHOES. PLEASE DON'T PAY."],
                None, [f(k) for k in range(10)], 150, accent=BLUE,
                alt="KAY Store, HTML and CSS: a whole online shoe shop demo with no shoes. Please don't pay.")


def meta():
    code = [(0, 30), (8, 38), (8, 24), (16, 40), (8, 18), (0, 12)]

    def f(k):
        def draw(p):
            out = ink(p.box(50, 62, 112, 78, 1.4), WHITE, 3.4, BLUE) + ink(p.line([(38, 150), (50, 140), (162, 140), (176, 150)], close=True), WHITE, 3.4, BLUE)
            for i, (x, long) in enumerate(code[:k + 1]):
                out += ink(p.line([(62 + x, 76 + i * 10.5), (62 + x + long, 76 + i * 10.5)], wob=.5), (YELLOW, WHITE, PINK)[i % 3], 3.4)
            if k > 3:
                out += person(p, (138, 112), s=.5, feet=((-8, 38), (8, 38)), hands=((-14, -20), (14, -20)) if k % 2 else ((-16, 10), (16, 10)), color=WHITE, skin=BLUE, width=4.4)
            dip = 7 if k % 2 else 0
            return out + pigeon(p, 208, 148 + dip * .4, 0, WHITE, BLUE, 1.15, face=-1) + ink("".join(p.line([(172 + dx, 138), (170 + dx * 1.8, 130)]) for dx in (-6, 2)) if dip else "", YELLOW, 2.6)
        return draw
    return card("repo-this", "META", "PYTHON", "THIS README", ["PYTHON DREW EVERY LINE OF IT.", "THE PIGEON WORKS FOR CRUMBS."],
                None, [f(k) for k in range(8)], 300, bg=BLUE, fg=WHITE, accent=YELLOW,
                alt="This README, Python: every drawing here is made by Python. The pigeon works for crumbs.")


# ---------------------------------------------------------------- things I'm into

def into():
    w, h, hold = 400, 300, 2.3
    signs = [("THINGS I'M", "INTO:"), ("AI THAT LEAVES", "NOBODY OUT"), ("HOW PEOPLE", "THINK"), ("RUNNING", "+ HYROX"), ("DRUMS", "(VERY SOON)"),
             ("ROPES, HOOKS", "+ CAMPING"), ("PIGEONS,", "APPARENTLY")]
    piles = [(-128, 172, -9), (120, 178, 8), (-70, 186, 5), (142, 164, -12), (-146, 160, 14), (78, 188, -4), (0, 0, 0)]
    loop = hold * len(signs)

    def sheet(k):
        p = Hand(300 + k)
        top, low = signs[k]
        size = min(25, 25 * 262 / max(measure(top, 25), measure(low, 25)))
        out = ink(p.box(54, 22, 292, 98, 1.8), INK, 3.4, WHITE)
        return out + ink(p.write(top, 200, 64, size, "middle") + p.write(low, 200, 104, size, "middle"), INK, size * .2)

    def me(p):
        s = 1.55
        out = person(p, (200, 221), s=s, feet=((-13, 39), (13, 39)), hands=((-27, -17), (27, -17)), elbows=(-1, 1), color=INK, skin=WHITE, hat=YELLOW, width=3.2)
        return out + ink(p.line([(18 + k * 45.5, 284) for k in range(9)], True, .8), INK, 3)

    css = ""
    pages = ""
    for k in reversed(range(len(signs))):
        if k < len(signs) - 1:
            t = (k + 1) * hold / loop * 100
            x, y, turn = piles[k]
            css += (f"@keyframes q{k}{{0%,{t:.2f}%{{transform:none;animation-timing-function:cubic-bezier(.5,0,.9,.6)}}{t + 3.4:.2f}%,100%{{transform:translate({x}px,{y}px) rotate({turn}deg) scale(.3)}}}}"
                    f".q{k}{{transform-origin:200px 71px;animation:q{k} {loop:.1f}s infinite}}")
        pages += f'<g class="q{k}">{sheet(k)}</g>'
    return poster("into", w, h, pages + boil(me, seed=61), css, "Things I'm into, on paper signs: AI that leaves nobody out, how people think, running and Hyrox, drums very soon, "
                  "ropes, hooks and camping, and pigeons, apparently.", ORANGE, seed=9)


def drums():
    w, h, step = 400, 300, 135
    dark, lit, glow = "#232a33", "#26a641", "#7ff08f"
    rows = [("HI-HAT", range(0, 16, 2)), ("SNARE", (4, 12)), ("KICK", (0, 8, 10)), ("NEIGHBOUR", (14, 15))]
    gx, gy, dx, dy, size = 88, 202, 18.7, 21, 14.5

    def words(p):
        out = ink(p.write("NEXT HOBBY: DRUMS", 20, 40, 18), WHITE, 3.8) + ink(p.write("STEP 1 OF 16: BUY DRUMS", 21, 58, 8.6), YELLOW, 1.8)
        for r, (name, hits) in enumerate(rows):
            out += ink(p.write(name, gx - 9, gy + r * dy + 11, 7.6, "end"), ORANGE if r == 3 else WHITE, 1.6)
            for c in range(16):
                color = dark if c not in hits else (ORANGE if r == 3 else lit)
                out += f'<rect x="{gx + c * dx + p.jit(.4):.1f}" y="{gy + r * dy + p.jit(.4):.1f}" width="{size}" height="{size}" rx="3" fill="{color}"/>'
        return out + ink(p.line([(306, 70), (306, 128), (307, 188)], True, .8), WHITE, 3.4) + ink(p.line([(20, 188), (150, 188), (306, 188), (382, 188)], True, .8), WHITE, 3)

    def beat(k):
        def draw(p):
            out = ink(p.box(gx + k * dx - 2.4, gy - 4, size + 5, dy * 4, .6), WHITE, 2)
            for r, (_, hits) in enumerate(rows):
                if k in hits:
                    out += f'<rect x="{gx + k * dx - 1:.1f}" y="{gy + r * dy - 1:.1f}" width="{size + 2}" height="{size + 2}" rx="3" fill="{"#ffb199" if r == 3 else glow}"/>'
            hat, snare, kick = k in rows[0][1], k in rows[1][1], k in rows[2][1]
            x, y = 150, 150
            right = ((27, 4) if hat else (24, -8))
            left = (-24, 9) if snare else ((-22, -16) if k in (3, 11) else (-23, 0))
            you = person(p, (x, y), lean=2, nod=8 if k % 4 == 0 else 0, feet=((-14, 30), (14, 30)), hands=(left, right), elbows=(-1, 1), color=WHITE, skin=NIGHT, hat=YELLOW, mouth="oh" if snare else "smile")
            lx, ly, rx, ry = x + left[0], y - 28 + left[1], x + right[0], y - 28 + right[1]
            sticks = p.line([(lx, ly), (lx - 13, ly + (9 if snare else -7))]) + p.line([(rx, ry), (rx + 14, ry + (6 if hat else -8))])
            kit = ink(p.circle(x, 165, 21), WHITE, 3.2, NIGHT) + ink(p.circle(x, 165, 13 if kick else 15, .3), glow if kick else "#6d7078", 2.4)
            kit += ink(p.line([(98, 142), (128, 142), (126, 156), (100, 156)], close=True), WHITE, 3, NIGHT) + ink(p.line([(106, 156), (100, 186)]) + p.line([(120, 156), (126, 186)]), WHITE, 2.6)
            tilt = 2.5 if hat else 0
            kit += ink(p.line([(180, 134 + tilt), (208, 130 - tilt)]) + p.line([(194, 132), (194, 186)]) + p.line([(184, 187), (194, 176), (204, 187)]), YELLOW, 3)
            if kick:
                kit += ink("".join(p.line([(x + a, 165 + b), (x + a * 1.35, 165 + b * 1.35)]) for a, b in ((-27, 8), (-24, -12), (24, -12), (27, 8))), glow, 3)
            if snare:
                kit += ink("".join(p.line([(113 + a, 136 + b), (113 + a * 1.7, 136 + b * 1.7)]) for a, b in ((-12, -4), (-6, -10), (4, -10))), glow, 3)
            angry = k in rows[3][1]
            nx = 350
            out += you + ink(sticks, YELLOW, 3.2) + kit
            out += person(p, (nx, 151), face=-1, lean=-14 if angry else 4, feet=((-7, 36), (7, 36)), hands=((-26, -6 if k == 14 else -14), (-24, 6)) if angry else ((-12, -14), (12, -14)),
                          elbows=None if angry else (1, -1), color=ORANGE, skin=NIGHT, s=.92, mouth="ouch")
            if angry:
                out += ink(p.write("BAM", 330, 98 - (k - 14) * 5, 12, "middle"), ORANGE, 3) + ink("".join(p.line([(312, 118 + a), (320, 116 + a * 1.4)]) for a in (-8, 0, 8)), ORANGE, 3)
            return out
        return draw
    return poster("drums", w, h, boil(words, seed=31) + flip("p", [beat(k)(Hand(700 + k)) for k in range(16)]), flip_css("p", 16, step),
                  "Next hobby: drums. Step 1 of 16: buy drums. A drum machine made of contribution squares plays hi-hat, snare and kick, and the neighbour bangs on the wall in time.",
                  NIGHT, seed=12, still=",.p0")


# ---------------------------------------------------------------- on repeat

def fit(p, text, x, y, size, room, color):
    """Marker text that shrinks to fit. Returns (drawing, width). Scripts the marker can't write use the reader's own font."""
    if spell(text) is not None:
        size = min(size, size * room / max(measure(text, size), 1))
        return ink(p.write(text, x, y, size), color, round(size * .19, 1)), measure(text, size)
    size = min(size * 1.4, room / len(text) / .5)
    font = "'Marker Felt','Geeza Pro','Segoe UI',Tahoma,sans-serif"
    return (f'<text x="{x}" y="{y}" font-size="{size:.0f}" font-weight="700" fill="{color}" font-family="{font}" '
            f'textLength="{len(text) * size * .46:.0f}" lengthAdjust="spacingAndGlyphs">{escape(text)}</text>'), len(text) * size * .46


def songs(picks):
    """picks: [(label, title, artist, plays)] with up to three rows."""
    w, h, cx, cy, r = 805, 286, 148, 168, 92
    colors = (ORANGE, BLUE, GREEN)

    def record(p):
        out = ink(p.circle(cx, cy, r, 1), INK, 4, INK)
        for k, ring in enumerate((78, 62, 46)):
            out += ink(p.circle(cx, cy, ring, .8), colors[k], 5)
        out += "".join(ink(p.circle(cx, cy, ring, .5), "#3a3a3a", 1.4) for ring in (86, 70, 54))
        out += ink(p.circle(cx, cy, 31, .6), INK, 3, YELLOW) + ink(p.write("YAYA", cx, cy - 8, 11, "middle"), INK, 2.6) + ink(p.write("FM", cx, cy + 22, 8, "middle"), INK, 2)
        shine = p.line([(cx - 74, cy - 40), (cx - 62, cy - 56), (cx - 46, cy - 70)], True, .5) + p.line([(cx + 74, cy + 40), (cx + 62, cy + 56), (cx + 46, cy + 70)], True, .5)
        return out + ink(shine, WHITE, 3) + ink(f"M{cx} {cy}l.1 .1", INK, 8)

    def words(p):
        out = ink(p.write("ON REPEAT", 300, 58, 27), INK, 5.6)
        out += ink(p.line([(212, 88), (246, 84), (252, 96), (232, 128), (214, 146)], True, .7), INK, 4.4) + ink(p.circle(246, 86, 7), INK, 3, WHITE)
        for k, (label, title, artist, plays) in enumerate(picks[:3]):
            y = 94 + k * 56
            chip = measure(label, 9) + 16
            out += ink(p.line([(300, y - 12), (300 + chip, y - 13), (301 + chip, y + 7), (299, y + 8)], close=True, wob=.8), colors[k], 2.4, colors[k]) + ink(p.write(label, 308, y + 2.4, 9), WHITE, 2.2)
            name, wide = fit(p, title, 300, y + 31, 16.5, 330, INK)
            out += name + fit(p, "- " + artist if spell(artist) is not None else artist, 312 + wide, y + 31, 10.5, 468 - wide, "#6a665c")[0]
            if plays:
                out += ink(p.write(f"{plays} PLAYS", 780, y + 3, 9, "end"), colors[k], 2)
        return out + ink(p.write("PICKED BY A PYTHON SCRIPT, NOT BY MY EGO", 300, 268, 8.4), "#6a665c", 1.7)

    def dj(k):
        def draw(p):
            nod = (0, 3, 5, 3)[k]
            x, y = 148, 66 + nod * .5
            out = pigeon(p, x, y, 0, INK, WHITE, 1.35, beak=ORANGE, nod=nod)
            hx, hy = x + 11 * 1.35, y - 9 * 1.35 + nod
            out += ink(p.line([(hx - 8, hy + 1), (hx - 7, hy - 10), (hx + 3, hy - 13), (hx + 10, hy - 6)], True, .3), INK, 3.6) + ink(p.circle(hx - 2, hy + 2, 5, .2), INK, 2.6, ORANGE)
            out += ink(p.line([(x - 4, y + 9), (x - 5, y + 13)]) + p.line([(x + 4, y + 9), (x + 6, y + 13)]), ORANGE, 3)
            return out + note(p, 50 + k * 2, 66 - k * 5, ORANGE, .9) + note(p, 226 - k, 60 - ((k + 2) % 4) * 5, BLUE, .8)
        return draw
    css = f"@keyframes spin{{to{{transform:rotate(360deg)}}}}.v{{transform-origin:{cx}px {cy}px;animation:spin 5s linear infinite}}" + flip_css("m", 4, 160)
    said = "; ".join(f"{label.lower()}: {title} by {artist}" + (f", {plays} plays" if plays else "") for label, title, artist, plays in picks)
    return poster("songs", w, h, f'<g class="v">{record(Hand(44))}</g>' + boil(words, seed=46) + flip("m", [dj(k)(Hand(90 + k)) for k in range(4)]), css,
                  f"On repeat. {said}. Picked by a Python script.", PAPER, edge=INK, still=",.m0")


POSTERS = {"hello": hello, "cv-0": log, "cv-1": freelance, "cv-2": hack_club, "cv-3": model_un, "cv-4": university, "cv-5": hackathon,
           "cv-6": survey, "cv-7": guild, "cv-8": zeyada, "repo-troll": troll, "repo-kay": store, "repo-this": meta, "into": into, "drums": drums}


def save(name, svg):
    IMAGES.mkdir(exist_ok=True)
    (IMAGES / f"{name}.svg").write_text(svg, encoding="utf-8")
    print(f"{name:11}{len(svg) / 1000:5.0f} kB")


if __name__ == "__main__":
    for name, draw in POSTERS.items():
        save(name, draw())
