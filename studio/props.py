"""Things that live in the drawings: a pigeon, a laptop, and a paint box."""
from doodle import ink, measure

INK, PAPER, WHITE = "#141414", "#f6f1e6", "#ffffff"
BLUE, ORANGE, YELLOW, NIGHT = "#2360ac", "#f4511e", "#ffc832", "#17181c"
GREEN, PINK = "#2a8a4a", "#ff7ab6"


def smoke(h, x, y, c, thick=2.6):
    return ink(h.line([(x, y), (x - 5, y - 9), (x + 4, y - 17), (x - 3, y - 27), (x + 5, y - 36)], True, 1.6), c, thick)


def pigeon(h, x, y, wing, c, bg, s=1.0, thick=3, face=1, beak="#ffc832", nod=0):
    """wing: 1 is up, -1 is down, 0 is folded."""
    def p(a, b):
        return x + a * s * face, y + b * s + (nod if a > 8 else 0)
    body = h.line([p(-17, -3), p(-8, 6), p(6, 7), p(14, -1), p(15, -9), p(10, -14), p(5, -9), p(-4, -6)], True, .5 * s, True)
    out = ink(h.line([p(-15, -2), p(-27, -5), p(-26, 1), p(-14, 2)], wob=.6 * s), c, thick, bg) + ink(body, c, thick, bg)
    tip = {1: (-9, -27), -1: (-9, 19), 0: (-14, 1)}[wing]
    out += ink(h.line([p(4, -4), p(tip[0] * .3 + 2, tip[1] * .7), p(*tip), p(-7, -2 if wing >= 0 else 2)], True, .6 * s, True), c, thick, bg)
    out += ink(h.line([p(15, -9), p(22, -7), p(15, -6)], wob=.3), beak, 2.4 * s, beak)
    ex, ey = p(11, -10)
    return out + ink(f"M{ex:.1f} {ey:.1f}l.1 .1", c, 3 * s)


def splat(h, x, y, c, s=1.0, fill=None):
    pts = [(-9, 0), (-5, -3), (0, -2), (4, -4), (9, 0), (5, 2), (0, 1.4), (-5, 2.4)]
    d = h.line([(x + a * s, y + b * s) for a, b in pts], True, .6, True)
    return ink(d, c, 2.5 * s, fill or c) + ink(f"M{x - 14 * s:.1f} {y - 3 * s:.1f}l.1 .1M{x + 14 * s:.1f} {y - 2 * s:.1f}l.1 .1", c, 3.4 * s)


def note(h, x, y, c, s=1.0, thick=3):
    d = h.line([(x + 5 * s, y), (x + 5 * s, y - 20 * s), (x + 14 * s, y - 16 * s)], wob=.5)
    return ink(d, c, thick * s) + ink(h.circle(x, y, 4.2 * s, .3, squash=.8), c, 2 * s, c)


def laptop(h, x, y, c, glow):
    """An open laptop seen from the side, held at (x, y)."""
    return ink(h.line([(x - 5, y + 3), (x + 15, y + 1)], wob=.4), c, 4.4) + ink(h.line([(x + 16, y), (x + 25, y - 16)], wob=.4), glow, 4.4)


def pyramid(h, x, y, w, tall, c, thick=3):
    top = (x + w * .5, y - tall)
    d = h.line([(x, y), top, (x + w, y)]) + h.line([top, (x + w * .7, y)], wob=1)
    for f, g in ((.42, .3), (.55, .12), (.62, .46), (.78, .24), (.86, .5)):
        yy, xx = y - tall * (1 - f), x + w * .5 * (1 - f) + w * g * f
        d += h.line([(xx, yy), (xx + w * .12, yy)], wob=.6)
    return ink(d, c, thick)


def spruce(h, x, y, tall, c, thick=3):
    d = h.line([(x, y), (x, y - tall * .2)])
    for k in range(3):
        w, a, b = tall * (.3 - k * .07), y - tall * (.18 + k * .25), y - tall * (.52 + k * .24)
        d += h.line([(x - w, a), (x, b), (x + w, a)], close=True, wob=1)
    return ink(d, c, thick)


def sauna(h, x, y, c, glow, thick=3):
    d = h.box(x, y - 27, 42, 27) + h.line([(x - 6, y - 26), (x + 21, y - 45), (x + 48, y - 26)])
    d += h.line([(x + 34, y - 36), (x + 34, y - 48), (x + 40, y - 48), (x + 40, y - 32)])
    for k in (9, 18):
        d += h.line([(x + 2, y - 27 + k), (x + 40, y - 27 + k)], wob=.5)
    return ink(h.box(x + 6, y - 21, 10, 21, .5), c, 2.4, glow) + ink(d, c, thick)


def sign(h, x, y, text, c, bg, size=9, tall=34, thick=2.8):
    w = measure(text, size) + 16
    return (ink(h.line([(x, y), (x + 1, y - tall)]), c, thick) + ink(h.box(x - w / 2, y - tall - size - 13, w, size + 14), c, thick, bg)
            + ink(h.write(text, x, y - tall - 6, size, "middle"), c, size * .19))


def camel(h, x, y, c, bg, scarf):
    """Side view, looking right. Dressed for the weather."""
    def p(a, b):
        return x + a, y + b
    d = h.line([p(-21, -20), p(-28, -10)], wob=.5) + "".join(h.line([p(a, -18), p(a + 1, 0)], wob=.5) for a in (-17, -11, 11, 17))
    body = [p(-22, -17), p(-20, -29), p(-10, -31), p(-3, -44), p(5, -31), p(15, -29), p(22, -34), p(25, -50), p(33, -53),
            p(42, -47), p(35, -43), p(31, -28), p(19, -17), p(0, -16)]
    ex, ey = p(33, -49)
    out = ink(d, c, 3) + ink(h.line(body, True, .6, True), c, 3, bg) + ink(f"M{ex:.1f} {ey:.1f}l.1 .1", c, 3)
    out += ink(h.line([p(21, -38), p(33, -36)], wob=.4), scarf, 5.4) + ink(h.line([p(23, -37), p(15, -31), p(10, -34)], True, .8), scarf, 4.6)
    return out + ink(h.line([p(24, -54), p(26, -61), p(32, -64), p(37, -56)], True, .3) + "Z", c, 2.4, scarf)
