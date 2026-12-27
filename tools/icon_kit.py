"""The drawing kit of the icons: the same one the game draws its own technologies with.

An icon lies in -1..1 with y down. Everything in one is math; there are no pictures to edit. The game works the shapes out
at the size it shows them, so they are never blurred.
"""
import json
import math


TAU = 2 * math.pi
cos, sin, sqrt, pi = math.cos, math.sin, math.sqrt, math.pi
WHITE, STEEL, DARK, INK, NIGHT = (255, 244, 255), (190, 203, 230), (84, 94, 146), (13, 16, 41), (13, 16, 41)
CRAFT, STATION, ORBITER, INDUSTRY, BIO, RESEARCH, GOLD = (159, 140, 255), (113, 205, 233), (255, 197, 116), (255, 146, 105), (124, 221, 162), (222, 154, 239), (255, 212, 123)
FIRE, SUN, BLUE, CYAN, LEAF, SOIL = (255, 122, 56), (255, 214, 102), (74, 134, 232), (90, 220, 255), (86, 200, 110), (146, 96, 66)
RED, SEA, ROCK, PINK, MAG, SKIN = (226, 74, 74), (32, 92, 148), (120, 112, 128), (240, 150, 170), (216, 90, 244), (240, 200, 170)


def spread(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


class Icon:
    """a list of shapes, and where the next ones go: moved, scaled, turned and perhaps mirrored"""

    def __init__(self, shapes=None, x=0.0, y=0.0, s=1.0, a=0.0, flip=False):
        self.shapes, self.x, self.y, self.s, self.a, self.flip = [] if shapes is None else shapes, x, y, s, a, flip

    def spot(self, x, y):
        x, y = (-x if self.flip else x) * self.s, y * self.s
        return self.x + x * cos(self.a) - y * sin(self.a), self.y + x * sin(self.a) + y * cos(self.a)

    def at(self, x, y, s=1.0, turn=0.0, flip=False):
        x, y = self.spot(x, y)
        a = math.radians(turn)
        return Icon(self.shapes, x, y, self.s * s, self.a + (-a if self.flip else a), self.flip != flip)

    def put(self, part, x=0.0, y=0.0, s=1.0, turn=0.0, *more, flip=False, **named):
        part(self.at(x, y, s, turn, flip), *more, **named)
        return self

    def add(self, form, numbers, color, alpha=1.0, **more):
        n = [float(v) for v in numbers]
        if form in ("disc", "ring", "glow"):
            n = [*self.spot(n[0], n[1]), n[2] * self.s]
        else:
            n = [v for i in range(0, len(n), 2) for v in self.spot(n[i], n[i + 1])]
        if "width" in more:
            more["width"] = more["width"] * self.s
        if "from" in more:
            t = math.degrees(self.a)
            a, b = more["from"], more["to"]
            if self.flip:
                a, b = 180 - b, 180 - a
            more["from"], more["to"] = a + t, b + t
        self.shapes.append((form, n, tuple(color), alpha, more))
        return self

    def disc(self, cx, cy, r, color, alpha=1.0):
        return self.add("disc", (cx, cy, r), color, alpha)

    def glow(self, cx, cy, r, color, power=2.0, peak=1.0):
        return self.add("glow", (cx, cy, r), color, peak, power=power)

    def ring(self, r, w, color):
        return self.add("ring", (0, 0, r), color, width=w)

    def polygon(self, pts, color, alpha=1.0):
        return self.add("polygon", [v for p in pts for v in p], color, alpha)

    def curve(self, pts, w, color, alpha=1.0):
        return self.add("curve", [v for p in pts for v in p], color, alpha, width=w)

    # shorthand for what most icons are made of
    def line(self, x0, y0, x1, y1, w, color, alpha=1.0):
        return self.curve([(x0, y0), (x1, y1)], w, color, alpha)

    def box(self, x0, y0, x1, y1, color, alpha=1.0):
        return self.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, alpha)

    def arc(self, cx, cy, r, w, color, a0=None, a1=None, alpha=1.0):
        return self.add("ring", (cx, cy, r), color, alpha, width=w, **({} if a0 is None else {"from": a0, "to": a1}))

    def oval(self, cx, cy, a, b, color, turn=0.0, alpha=1.0):
        return self.polygon(ell(cx, cy, a, b, math.radians(turn), n=40), color, alpha)

    def loop(self, cx, cy, a, b, w, color, turn=0.0, t0=0.0, t1=TAU):
        return self.curve(ell(cx, cy, a, b, math.radians(turn), t0, t1, 40), w, color)

    def rim(self, color):
        """the edge again, over what reaches past it"""
        return self.arc(0, 0, 1.45, 0.966, INK).ring(0.955, 0.09, color)


def badge(edge):
    return Icon().disc(0, 0, 0.98, NIGHT).ring(0.955, 0.09, edge)


ICONS = {}


def icon(key, edge, rim=False):
    """the icon of the technology with this id"""
    def keep(draw):
        f = badge(edge)
        draw(f)
        if rim:
            f.rim(edge)
        assert key not in ICONS, key
        ICONS[key] = f
        return draw
    return keep


def ell(cx, cy, a, b, turn=0.0, t0=0.0, t1=TAU, n=48):
    return [(cx + a * cos(t) * cos(turn) - b * sin(t) * sin(turn), cy + a * cos(t) * sin(turn) + b * sin(t) * cos(turn)) for t in spread(t0, t1, n)]


def turned(pts, a, cx=0.0, cy=0.0):
    return [(cx + x * cos(a) - y * sin(a), cy + x * sin(a) + y * cos(a)) for x, y in pts]


def outline(half_width, x0, x1, n=28):
    """a shape mirrored about the X axis, from its half width at each x"""
    top = [(x, half_width(x)) for x in (x0 + (x1 - x0) * (1 - cos(pi * i / n)) / 2 for i in range(n + 1))]
    return top + [(x, -y) for x, y in reversed(top) if abs(y) > 1e-6]


def plume(length, width):
    # sqrt(u) opens the bell, (1 - u) closes the tail
    return lambda x: width * 2.6 * sqrt(max(0.0, -x / length)) * max(0.0, 1 + x / length)


def ring(f, cx, cy, r, w, c, a0=None, a1=None):
    return f.arc(cx, cy, r, w, c, a0, a1)


def box(f, x0, y0, x1, y1, c):
    return f.box(x0, y0, x1, y1, c)


def flame(f, cx, top, length, width, outer=FIRE, inner=SUN):
    for k, c in ((1, outer), (0.62, inner)):
        f.polygon([(cx + y * width * k, top - x * length * k) for x, y in outline(plume(1, 1), -1, 0)], c)
    return f


def fan(n, r, w, c, f, start=0.0, inner=0.0):
    for i in range(n):
        a = start + TAU * i / n
        f.curve([(inner * cos(a), inner * sin(a)), (r * cos(a), r * sin(a))], w, c)
    return f


def around(n, r, start=-90.0):
    """n places on a circle, with the way each faces"""
    return [(r * cos(math.radians(start + 360 * i / n)), r * sin(math.radians(start + 360 * i / n)), start + 360 * i / n) for i in range(n)]


# ---------------------------------------------------------------- parts, each about as big as -1..1

def rocket(f, body=STEEL, fins=CRAFT, fire=True, port=BLUE):
    if fire:
        flame(f, 0, 0.55, 0.6, 0.2)
    for s in (-1, 1):
        f.polygon([(s * 0.2, 0.0), (s * 0.56, 0.7), (s * 0.15, 0.5)], fins)
    f.polygon([(y, 0.58 - x) for x, y in outline(lambda x: 0.3 * sqrt(max(0.0, 1 - x / 1.58)) * (0.75 + 0.45 * x), 0, 1.58)], body)
    if port:
        f.disc(0, -0.2, 0.13, port)


def dart(f, c=WHITE):
    """a craft from above, nose along +X"""
    f.polygon([(1, 0), (-0.8, -0.62), (-0.42, 0), (-0.8, 0.62)], c)


def arrow(f, c, w=0.2):
    f.line(-1, 0, 0.5, 0, w, c).polygon([(1, 0), (0.35, -0.42), (0.35, 0.42)], c)


def chevron(f, c, w=0.24):
    f.curve([(-0.6, 0.35), (0, -0.35), (0.6, 0.35)], w, c)


def swing(f, c, a0, a1, r=0.9, w=0.12):
    """an arrow round a circle, clockwise from a0 to a1"""
    f.arc(0, 0, r, w, c, a0, a1)
    a = math.radians(a1)
    f.at(r * cos(a), r * sin(a), 2.4 * w, a1 + 90).polygon([(1, 0), (-0.1, -0.85), (-0.1, 0.85)], c)


def satellite(f, body=STEEL, panel=BLUE):
    for s in (-1, 1):
        f.box(s * 0.3, -0.26, s * 1, 0.26, panel).line(s * 0.65, -0.26, s * 0.65, 0.26, 0.05, INK)
    f.line(-0.34, 0, 0.34, 0, 0.1, STEEL).box(-0.22, -0.32, 0.22, 0.32, body)


def dish(f, c=STEEL, feed=FIRE):
    """a parabola looking along +X, its feed at the focus"""
    bowl = [(0.62 * y * y - 0.5, y) for y in spread(-0.9, 0.9, 24)]
    f.polygon(bowl, mix(c, DARK, 0.4)).curve(bowl, 0.13, c).line(-0.5, 0, 0.25, 0, 0.08, WHITE).disc(0.28, 0, 0.13, feed)


def waves(f, c, n=3, first=0.45, step=0.32, half=38, w=0.12):
    for i in range(n):
        f.arc(0, 0, first + step * i, w, mix(c, INK, 0.2 * i), -half, half)


def globe(f, sea=SEA, land=LEAF, edge=None):
    f.disc(0, 0, 1, sea).polygon(ell(-0.4, -0.35, 0.42, 0.3, 0.5), land).polygon(ell(0.4, 0.25, 0.34, 0.42, 0.4), land).polygon(ell(-0.35, 0.55, 0.2, 0.14), land)
    if edge:
        f.arc(0, 0, 1, 0.1, edge)


def moon(f, c=(178, 176, 190)):
    f.disc(0, 0, 1, c)
    for x, y, r in ((-0.35, -0.3, 0.26), (0.4, 0.05, 0.18), (-0.1, 0.5, 0.2), (0.3, -0.55, 0.13)):
        f.disc(x, y, r, mix(c, INK, 0.28))


def rock(f, c=ROCK, seed=0):
    pts = [((0.86 + 0.14 * sin(2.3 * i + seed) * cos(1.1 * i + 2 * seed)) * cos(TAU * i / 11), (0.8 + 0.2 * cos(3.7 * i + seed)) * sin(TAU * i / 11)) for i in range(11)]
    f.polygon(pts, c).disc(-0.3, -0.2, 0.2, mix(c, INK, 0.35)).disc(0.32, 0.24, 0.15, mix(c, INK, 0.35)).disc(0.2, -0.42, 0.1, mix(c, INK, 0.35))


def sun(f, c=SUN, rays=8):
    fan(rays, 1, 0.14, c, f, 0, 0.75)
    f.disc(0, 0, 0.55, c)


def star(f, c=WHITE, n=4, inner=0.2):
    f.polygon([((1 if i % 2 == 0 else inner) * sin(pi * i / n), -(1 if i % 2 == 0 else inner) * cos(pi * i / n)) for i in range(2 * n)], c)


def gear(f, cx=0.0, cy=0.0, r=1.0, n=9, c=STEEL, turn=0.0, hole=INK):
    pts = []
    for i in range(n):
        for k, q in ((-0.3, 0.8), (-0.17, 1), (0.17, 1), (0.3, 0.8)):
            a = turn + TAU * (i + k) / n
            pts.append((cx + r * q * cos(a), cy + r * q * sin(a)))
    return f.polygon(pts, c).disc(cx, cy, r * 0.4, hole)


def cog(f, c=STEEL, n=9, hole=INK):
    gear(f, 0, 0, 1, n, c, 0.0, hole)


def leaf(f, c=LEAF, vein=True):
    """from its stalk at 0, 0 to its tip at 1, 0"""
    f.polygon([(t, 0.36 * sin(pi * t ** 0.8)) for t in spread(0, 1, 16)] + [(t, -0.36 * sin(pi * t ** 0.8)) for t in spread(1, 0, 16)][1:-1], c)
    if vein:
        f.line(0, 0, 0.8, 0, 0.06, mix(c, INK, 0.4))


def sprout(f, c=LEAF):
    f.curve([(0, 1), (0.04, 0.4), (0, 0)], 0.13, mix(c, INK, 0.2)).put(leaf, 0, 0.1, 1, -40, c).put(leaf, 0, 0.3, 0.9, -145, c)


def wheat(f, c=SUN, stalk=(150, 170, 80)):
    f.line(0, 1, 0, -0.6, 0.09, stalk)
    for i in range(4):
        for s in (-1, 1):
            f.oval(s * 0.2, 0.2 - 0.27 * i, 0.22, 0.1, c, -s * 52)
    f.oval(0, -0.86, 0.1, 0.2, c)


def tree(f, c=LEAF):
    f.line(0, 1, 0, 0.1, 0.18, SOIL).disc(0, -0.35, 0.6, c).disc(-0.38, 0.0, 0.36, c).disc(0.38, 0.0, 0.36, c).disc(-0.15, -0.5, 0.2, mix(c, WHITE, 0.25))


def helix(f, a=CYAN, b=PINK, turns=1.5, w=0.13):
    ys = spread(-1, 1, 40)
    x = lambda y: 0.38 * sin(turns * pi * (y + 1))
    for i in range(2, 39, 4):
        f.line(x(ys[i]), ys[i], -x(ys[i]), ys[i], 0.07, DARK)
    f.curve([(x(y), y) for y in ys], w, a).curve([(-x(y), y) for y in ys], w, b)


def flask(f, liquid=CYAN, glass=STEEL):
    side = lambda y: 0.2 if y < -0.35 else 0.2 + 0.6 * (y + 0.35) / 1.2
    f.polygon([(-side(0.15) + 0.03, 0.15), (side(0.15) - 0.03, 0.15), (side(0.85) - 0.03, 0.85), (-side(0.85) + 0.03, 0.85)], liquid)
    f.curve([(-0.2, -0.9), (-0.2, -0.35), (-0.8, 0.85), (0.8, 0.85), (0.2, -0.35), (0.2, -0.9)], 0.12, glass).line(-0.32, -0.9, 0.32, -0.9, 0.12, glass)
    f.disc(-0.15, 0.5, 0.1, WHITE, 0.8).disc(0.2, 0.62, 0.07, WHITE, 0.8).disc(0.05, 0.3, 0.06, WHITE, 0.8)


def tube(f, liquid=CYAN, glass=STEEL):
    f.line(0, 0.1, 0, 0.68, 0.42, liquid).curve([(-0.27, -0.9), (-0.27, 0.68)] + ell(0, 0.68, 0.27, 0.27, 0, pi, 0, 12) + [(0.27, 0.68), (0.27, -0.9)], 0.11, glass).line(-0.4, -0.9, 0.4, -0.9, 0.12, glass)


def book(f, c=RESEARCH, page=WHITE):
    for s in (-1, 1):
        f.polygon([(0, 0.62), (s * 1, 0.42), (s * 1, -0.62), (0, -0.42)], c).polygon([(0, 0.48), (s * 0.88, 0.28), (s * 0.88, -0.62), (0, -0.42)], page)
        for i in range(3):
            f.line(s * 0.18, -0.2 + 0.2 * i, s * 0.7, -0.33 + 0.2 * i, 0.06, DARK)
    f.line(0, -0.42, 0, 0.6, 0.07, c)


def paper(f, c=WHITE, ink=DARK, lines=4):
    f.polygon([(-0.7, -0.95), (0.35, -0.95), (0.7, -0.6), (0.7, 0.95), (-0.7, 0.95)], c).polygon([(0.35, -0.95), (0.35, -0.6), (0.7, -0.6)], mix(c, ink, 0.45))
    for i in range(lines):
        f.line(-0.45, -0.4 + 0.3 * i, 0.45 if i % 3 != 2 else 0.1, -0.4 + 0.3 * i, 0.09, ink)


def chip(f, c=DARK, core=CYAN, pins=4, pin=STEEL):
    for i in range(pins):
        q = -0.5 + i / (pins - 1)
        f.line(q, -1, q, 1, 0.09, pin).line(-1, q, 1, q, 0.09, pin)
    f.box(-0.74, -0.74, 0.74, 0.74, c)
    if core:
        f.box(-0.4, -0.4, 0.4, 0.4, core)


def coin(f, c=SUN):
    f.disc(0, 0, 1, mix(c, FIRE, 0.45)).disc(0, 0, 0.8, c).put(star, 0, 0, 0.5, 0, mix(c, FIRE, 0.6), 4, 0.35)


def coins(f, n=3, c=SUN):
    for i in range(n):
        y = 0.6 - 0.38 * i
        f.oval(0, y + 0.18, 0.9, 0.34, mix(c, FIRE, 0.55)).oval(0, y, 0.9, 0.34, c)


def person(f, c=WHITE):
    f.disc(0, -0.52, 0.36, c).polygon(ell(0, 0.95, 0.72, 0.98, 0, pi, TAU, 20), c)


def house(f, c=STEEL, roof=INDUSTRY, lit=SUN):
    f.box(-0.65, -0.1, 0.65, 0.85, c).polygon([(-0.95, -0.05), (0, -0.9), (0.95, -0.05)], roof).box(-0.17, 0.3, 0.17, 0.85, DARK)
    f.box(-0.52, 0.12, -0.28, 0.38, lit).box(0.28, 0.12, 0.52, 0.38, lit)


def tower(f, w, h, c=STEEL, lit=SUN):
    """stands on y = 0"""
    f.box(-w, -h, w, 0, c)
    n = max(1, round(h / 0.24) - 1)
    for i in range(n):
        for s in (-1, 1):
            f.box(s * w * 0.5 - w * 0.22, -h + 0.1 + 0.24 * i, s * w * 0.5 + w * 0.22, -h + 0.21 + 0.24 * i, lit if (i * 3 + s) % 4 else DARK)


def skyline(f, c=STEEL, lit=SUN):
    for x, w, h in ((-0.72, 0.2, 0.7), (0.72, 0.2, 0.85), (-0.28, 0.22, 1.2), (0.26, 0.24, 1.55)):
        tower(f.at(x, 0), w, h, mix(c, DARK, 0.35) if abs(x) > 0.5 else c, lit)


def dome(f, c=CYAN, edge=BIO):
    """stands on y = 0"""
    f.add("polygon", [v for p in ell(0, 0, 1, 1, 0, pi, TAU, 32) for v in p], c, 0.28)
    f.curve(ell(0, 0, 1, 1, 0, pi, TAU, 32), 0.09, edge).loop(0, 0, 0.42, 1, 0.045, edge, 0, pi, TAU).line(-0.84, -0.52, 0.84, -0.52, 0.045, edge).line(-1.08, 0, 1.08, 0, 0.1, edge)


def lens(f, c=STEEL, glass=CYAN):
    """a magnifier; what it looks at goes at 0, 0"""
    f.line(0.62, 0.62, 1.15, 1.15, 0.28, c).disc(0, 0, 0.8, glass, 0.18).arc(0, 0, 0.8, 0.16, c)


def shield(f, c=BLUE, edge=STEEL):
    pts = [(0, -1), (0.42, -0.8), (0.85, -0.74), (0.85, 0.05), (0.68, 0.45), (0.38, 0.78), (0, 1)]
    pts += [(-x, y) for x, y in reversed(pts[1:-1])]
    f.polygon(pts, c)
    if edge:
        f.curve(pts + pts[:1], 0.13, edge)


def crate(f, c=INDUSTRY):
    f.box(-0.8, -0.8, 0.8, 0.8, c).curve([(-0.72, -0.72), (0.72, -0.72), (0.72, 0.72), (-0.72, 0.72), (-0.72, -0.72)], 0.14, mix(c, INK, 0.35)).line(-0.65, 0.65, 0.65, -0.65, 0.13, mix(c, INK, 0.35))


def bolt(f, c=SUN):
    f.polygon([(0.25, -1), (-0.6, 0.15), (-0.05, 0.15), (-0.25, 1), (0.6, -0.2), (0.05, -0.2)], c)


def flake(f, c=WHITE, w=0.11):
    for i in range(6):
        g = f.at(0, 0, 1, 60 * i)
        g.line(0, 0, 0.95, 0, w, c).curve([(0.85, -0.28), (0.58, 0), (0.85, 0.28)], w, c)


def eye(f, c=WHITE, iris=CYAN):
    lid = [(x, 0.62 * (1 - x * x)) for x in spread(-1, 1, 24)]
    f.polygon(lid + [(x, -y) for x, y in reversed(lid[1:-1])], c).disc(0, 0, 0.42, iris).disc(0, 0, 0.2, INK).disc(-0.12, -0.14, 0.08, WHITE)


def drop(f, c=CYAN):
    """its point up"""
    f.polygon([(0.66 * sin(t) * sin(t / 2), -cos(t)) for t in spread(0, TAU, 40)][:-1], c).arc(0, 0.3, 0.34, 0.1, mix(c, WHITE, 0.6), 60, 140)


def heart(f, c=RED):
    f.polygon([(0.062 * 16 * sin(t) ** 3, -0.062 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))) for t in spread(0, TAU, 48)][:-1], c)


def ripple(f, c=CYAN, w=0.14, n=2, phase=0.0):
    """one line of sea"""
    f.curve([(x, 0.16 * sin(n * pi * x + phase)) for x in spread(-1, 1, 36)], w, c)


def arm(f, c=INDUSTRY, joint=DARK):
    """a robot's arm: its foot at 0, 1 and its hand at 0.8, -0.1"""
    f.box(-0.4, 0.8, 0.4, 1, STEEL).line(0, 0.8, -0.3, -0.1, 0.26, c).line(-0.3, -0.1, 0.45, -0.6, 0.22, c).line(0.45, -0.6, 0.72, -0.3, 0.16, STEEL)
    f.curve([(0.5, -0.12), (0.62, -0.32), (0.84, -0.28), (0.92, -0.06)], 0.1, STEEL)
    for x, y in ((0, 0.78), (-0.3, -0.1), (0.45, -0.6)):
        f.disc(x, y, 0.15, joint)


def brain(f, c=PINK, fold=(178, 84, 112)):
    f.polygon([((0.8 + 0.09 * abs(sin(3.5 * t))) * sin(t), -(0.78 + 0.09 * abs(sin(3.5 * t))) * cos(t)) for t in spread(0, TAU, 80)][:-1], c).line(0, -0.72, 0, 0.72, 0.07, fold)
    for s in (-1, 1):
        for y, w in ((-0.4, 0.4), (0, 0.55), (0.4, 0.42)):
            f.curve([(s * (0.14 + w * t), y + 0.08 * sin(9 * t)) for t in spread(0, 1, 16)], 0.07, fold)


def station(f, c=STEEL, panel=BLUE):
    for s in (-1, 1):
        for y in (-0.42, 0.42):
            f.box(s * 0.45, y - 0.2, s * 1, y + 0.2, panel)
        f.line(s * 0.72, -0.42, s * 0.72, 0.42, 0.07, c)
    f.line(-0.72, 0, 0.72, 0, 0.12, c).line(0, -0.62, 0, 0.62, 0.36, c).disc(0, -0.4, 0.09, SUN).disc(0, 0.4, 0.09, SUN).line(-0.18, 0, 0.18, 0, 0.09, DARK)


def tick(f, c=LEAF, w=0.24):
    f.curve([(-0.62, 0.05), (-0.18, 0.5), (0.68, -0.48)], w, c)


def clock(f, face=WHITE, edge=STEEL, hand=INK):
    f.disc(0, 0, 0.92, face).arc(0, 0, 0.92, 0.15, edge).line(0, 0, 0, -0.58, 0.12, hand).line(0, 0, 0.38, 0.2, 0.12, hand).disc(0, 0, 0.1, hand)


def gem(f, c=MAG):
    f.polygon([(-0.55, -0.7), (0.55, -0.7), (1, -0.15), (0, 0.95), (-1, -0.15)], c).polygon([(-0.55, -0.7), (0.55, -0.7), (0.36, -0.15), (-0.36, -0.15)], mix(c, WHITE, 0.55))
    f.polygon([(-0.36, -0.15), (0.36, -0.15), (0, 0.95)], mix(c, WHITE, 0.25)).polygon([(0.36, -0.15), (1, -0.15), (0, 0.95)], mix(c, INK, 0.25))


def crystal(f, c=MAG):
    for x, h, a in ((-0.35, 0.8, -24), (0.38, 0.9, 22), (0, 1.5, 0)):
        g = f.at(x * 0.6, 0.8, 1, a)
        g.polygon([(-0.24, 0), (-0.24, -h + 0.2), (0, -h - 0.1), (0.24, -h + 0.2), (0.24, 0)], c).polygon([(0, 0), (0, -h - 0.1), (0.24, -h + 0.2), (0.24, 0)], mix(c, INK, 0.3))


def atom(f, c=CYAN, core=FIRE, w=0.08):
    for a in (0, 60, 120):
        f.loop(0, 0, 0.95, 0.34, w, c, a)
    f.disc(0, 0, 0.18, core).disc(0.95, 0, 0.1, WHITE).disc(-0.475, 0.823, 0.1, WHITE).disc(-0.475, -0.823, 0.1, WHITE)


def cloud(f, c=STEEL):
    f.disc(-0.5, 0.12, 0.36, c).disc(0.5, 0.14, 0.34, c).disc(-0.08, -0.16, 0.5, c).box(-0.5, 0.1, 0.5, 0.48, c)


def bulb(f, c=SUN):
    f.disc(0, -0.25, 0.68, c).polygon([(-0.42, 0.2), (0.42, 0.2), (0.3, 0.55), (-0.3, 0.55)], c).line(-0.24, 0.66, 0.24, 0.66, 0.13, STEEL).line(-0.16, 0.85, 0.16, 0.85, 0.13, STEEL).curve([(-0.2, 0.5), (-0.24, -0.1), (0, 0.08), (0.24, -0.1), (0.2, 0.5)], 0.07, mix(c, FIRE, 0.7))


def bars(f, c=LEAF, n=4):
    for i in range(n):
        x = -0.75 + 1.5 * i / (n - 1)
        f.box(x - 0.17, 0.8 - 0.35 - 0.36 * i, x + 0.17, 0.8, mix(c, INK, 0.35 - 0.35 * i / (n - 1)))


def tank(f, c=STEEL, band=CYAN):
    f.line(0, -0.45, 0, 0.45, 1.0, c).line(-0.44, -0.3, 0.44, -0.3, 0.1, band).line(-0.44, 0.3, 0.44, 0.3, 0.1, band).line(-0.22, -0.55, -0.22, 0.5, 0.1, mix(c, WHITE, 0.6))


def fish(f, c=CYAN):
    f.polygon(ell(0.1, 0, 0.72, 0.4), c).polygon([(-0.5, 0), (-1, -0.42), (-0.85, 0), (-1, 0.42)], c).disc(0.5, -0.08, 0.08, INK).arc(0.2, 0, 0.3, 0.07, mix(c, INK, 0.4), -60, 60)


def mushroom(f, c=RED, stem=(236, 224, 204)):
    f.polygon([(-0.2, 0.05), (0.2, 0.05), (0.28, 0.95), (-0.28, 0.95)], stem).polygon(ell(0, 0.1, 0.95, 1, 0, pi, TAU, 30), c)
    for x, y, r in ((-0.45, -0.25, 0.15), (0.1, -0.55, 0.17), (0.5, -0.18, 0.13)):
        f.disc(x, y, r, WHITE)


def cross(f, c=WHITE):
    f.box(-0.28, -0.85, 0.28, 0.85, c).box(-0.85, -0.28, 0.85, 0.28, c)


def ringed(f, c=(214, 178, 128), band=ORBITER):
    f.loop(0, 0, 1.0, 0.27, 0.13, band, -18, pi, TAU).disc(0, 0, 0.56, c).line(-0.5, -0.12, 0.5, -0.24, 0.1, mix(c, INK, 0.25)).loop(0, 0, 1.0, 0.27, 0.13, band, -18, 0, pi)


def hole(f, c=FIRE):
    """a black hole with its disc"""
    f.glow(0, 0, 1, c, 1.3, 0.7).oval(0, 0, 1, 0.24, mix(c, SUN, 0.5)).disc(0, 0, 0.44, INK).arc(0, 0, 0.46, 0.08, SUN).polygon(ell(0, 0.02, 0.95, 0.2, 0, 0, pi, 24) + ell(0, 0.02, 0.6, 0.06, 0, pi, 0, 16), mix(c, SUN, 0.7))


def freighter(f, c=STEEL, load=INDUSTRY):
    """nose along +X"""
    f.line(-0.8, 0, 0.6, 0, 0.14, c).polygon([(0.55, -0.26), (0.8, -0.2), (1, 0), (0.8, 0.2), (0.55, 0.26)], c).box(-1, -0.24, -0.72, 0.24, c)
    for i in range(3):
        f.box(-0.62 + 0.38 * i, -0.34, -0.3 + 0.38 * i, 0.34, load if i % 2 == 0 else mix(load, WHITE, 0.4))


def warship(f, c=STEEL, trim=RED):
    f.polygon([(1, 0), (0.2, -0.22), (-0.35, -0.24), (-0.75, -0.6), (-0.85, -0.2), (-0.85, 0.2), (-0.75, 0.6), (-0.35, 0.24), (0.2, 0.22)], c).line(-0.6, 0, 0.55, 0, 0.12, trim).disc(-0.1, -0.13, 0.08, DARK).disc(-0.1, 0.13, 0.08, DARK).glow(-1, 0, 0.35, CYAN, 1.2)


def pickaxe(f, c=STEEL):
    f.line(0, -0.6, 0, 1, 0.16, SOIL).polygon(ell(0, 0.25, 1, 1.05, 0, pi + 0.35, TAU - 0.35, 20) + ell(0, 0.1, 1, 0.68, 0, TAU - 0.5, pi + 0.5, 20), c)


def cable(f, x0, y0, x1, y1, sag, w, c):
    f.curve([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)) for t in spread(0, 1, 16)], w, c)


def ground(f, y, c, depth=None):
    """everything under y, inside the edge"""
    a = math.asin(max(-1, min(1, y / 0.9)))
    f.polygon(ell(0, 0, 0.9, 0.9, 0, a, pi - a, 32), c)


def limb(f, c=SEA, edge=CYAN, y=1.35, r=0.85, w=0.05):
    """the edge of a world below"""
    f.disc(0, y, r, c).arc(0, y, r, w, edge)


def hexes(rings, r):
    out = []
    for q in range(-rings, rings + 1):
        for s in range(max(-rings, -q - rings), min(rings, -q + rings) + 1):
            out.append((r * 1.5 * q, r * sqrt(3) * (s + q / 2)))
    return out


def hexagon(x, y, r, turn=0.0):
    return [(x + r * cos(TAU * i / 6 + turn), y + r * sin(TAU * i / 6 + turn)) for i in range(6)]


def bell(f, c=STEEL, deep=DARK):
    """an engine's bell, its throat at 0, -1 and its mouth at y = 1"""
    side = [(0.22 + 0.5 * sqrt(t), -1 + 2 * t) for t in spread(0, 1, 14)]
    f.polygon(side + [(-x, y) for x, y in reversed(side)], c)
    for t in (0.35, 0.65):
        w = 0.22 + 0.5 * sqrt(t)
        f.line(-w, -1 + 2 * t, w, -1 + 2 * t, 0.07, deep)


# ---------------------------------------------------------------- writing them down

def hexa(c, alpha=1.0):
    a = round(255 * alpha)
    return "#" + ("" if a == 255 else "%02X" % a) + "%02X%02X%02X" % c


def shapes_of(f):
    return [{form: [round(v, 3) + 0.0 for v in n], "color": hexa(c, alpha), **{k: round(v, 3) for k, v in more.items()}} for form, n, c, alpha, more in f.shapes]


def as_json(namespace):
    lines = ["  " + json.dumps({"type": "icon", "target": namespace + ":" + key, "shapes": shapes_of(f)}) for key, f in ICONS.items()]
    return '{"visuals": [\n' + ",\n".join(lines) + "\n]}\n"


def picture(f, size, ground=(0, 0, 0, 0)):
    """an icon as a picture, about as the game draws it"""
    from PIL import Image, ImageDraw
    n = size * 4
    out = Image.new("RGBA", (n, n), ground)
    u = lambda v: (v + 1.02) / 2.04 * n
    k = n / 2.04
    for form, p, c, alpha, more in f.shapes:
        layer = Image.new("RGBA", (n, n), (*c, 0))
        d = ImageDraw.Draw(layer)
        ink = (*c, round(255 * alpha))
        if form == "disc":
            d.ellipse([u(p[0] - p[2]), u(p[1] - p[2]), u(p[0] + p[2]), u(p[1] + p[2])], fill=ink)
        elif form == "glow":
            for i in range(24, 0, -1):
                r = p[2] * i / 24
                d.ellipse([u(p[0] - r), u(p[1] - r), u(p[0] + r), u(p[1] + r)], fill=(*c, round(255 * alpha * (1 - i / 24) ** more["power"])))
        elif form == "polygon":
            d.polygon([(u(p[i]), u(p[i + 1])) for i in range(0, len(p), 2)], fill=ink)
        else:
            w = more["width"]
            if form == "ring":
                a0, a1 = math.radians(more.get("from", 0)), math.radians(more.get("to", 360))
                p = [v for t in spread(a0, a1, 90) for v in (p[0] + p[2] * cos(t), p[1] + p[2] * sin(t))]
            pts = [(u(p[i]), u(p[i + 1])) for i in range(0, len(p), 2)]
            r = w * k / 2
            for x, y in pts:
                d.ellipse([x - r, y - r, x + r, y + r], fill=ink)
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                q = math.hypot(x1 - x0, y1 - y0) or 1
                nx, ny = -(y1 - y0) / q * r, (x1 - x0) / q * r
                d.polygon([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], fill=ink)
        out = Image.alpha_composite(out, layer)
    return out.resize((size, size), Image.LANCZOS)


def sheet(path, names, columns=10, size=128):
    """all icons with their names on one page"""
    from PIL import Image, ImageDraw
    rows = (len(names) + columns - 1) // columns
    page = Image.new("RGB", (columns * (size + 24), rows * (size + 40)), (16, 18, 30))
    d = ImageDraw.Draw(page)
    for i, key in enumerate(names):
        x, y = i % columns * (size + 24) + 12, i // columns * (size + 40) + 8
        one = picture(ICONS[key], size)
        page.paste(one, (x, y), one)
        d.text((x + size / 2, y + size + 6), key.replace("_", " "), fill=(230, 230, 240), anchor="mt")
    page.save(path)
