"""The icons of the first five ages: stone, copper, bronze, iron and the ancient world."""
from icon_kit import *

FLINT, BONE, HIDE, OCHRE, MUD, WOOD = (150, 154, 170), (238, 226, 200), (176, 122, 78), (206, 104, 58), (190, 140, 92), (134, 88, 56)
COPPER, BRONZE, IRON, MARBLE, CLAY, WATER = (226, 130, 84), (222, 170, 84), (164, 176, 198), (240, 232, 214), (204, 118, 76), (70, 160, 220)
STONE_AGE, COPPER_AGE, BRONZE_AGE, IRON_AGE, ANCIENT_AGE = (214, 160, 104), (236, 138, 92), (232, 180, 92), (172, 190, 216), (244, 222, 156)


# ---------------------------------------------------------------- parts that history needs and space doesn't

def spear(f, tip=FLINT, shaft=WOOD):
    """upright, about as tall as the icon"""
    f.line(0, 0.95, 0, -0.55, 0.1, shaft).polygon([(0, -1), (0.2, -0.55), (0.08, -0.4), (-0.08, -0.4), (-0.2, -0.55)], tip)


def sword(f, blade=IRON, hilt=BRONZE):
    f.polygon([(-0.12, 0.35), (-0.12, -0.75), (0, -1), (0.12, -0.75), (0.12, 0.35)], blade).line(0, 0.3, 0, -0.75, 0.04, mix(blade, INK, 0.35))
    f.line(-0.34, 0.4, 0.34, 0.4, 0.13, hilt).line(0, 0.45, 0, 0.8, 0.13, WOOD).disc(0, 0.88, 0.11, hilt)


def hammer(f, head=IRON):
    f.line(0, 1, 0, -0.4, 0.15, WOOD).box(-0.5, -0.8, 0.5, -0.3, head).box(-0.5, -0.8, 0.5, -0.66, mix(head, WHITE, 0.4))


def pot(f, c=CLAY, band=BONE):
    """a jar with its mouth at y = -0.8"""
    side = [(0.3 + 0.42 * sin(pi * t ** 0.8), -0.62 + 1.42 * t) for t in spread(0, 1, 18)]
    f.polygon(side + [(-x, y) for x, y in reversed(side)], c).line(-0.36, -0.7, 0.36, -0.7, 0.17, c)
    for y, w in ((-0.2, 0.62), (0.16, 0.68)):
        f.line(-w, y, w, y, 0.08, band)


def zigzag(f, x0, x1, y, h, n, w, c):
    f.curve([(x0 + (x1 - x0) * i / (2 * n), y + (h if i % 2 else -h)) for i in range(2 * n + 1)], w, c)


def bull(f, c=OCHRE):
    """as it was painted on a cave's wall, looking to the right"""
    f.polygon([(-0.85, -0.15), (-0.4, -0.35), (0.2, -0.5), (0.5, -0.42), (0.95, -0.12), (0.8, 0.1), (0.5, 0.05), (0.35, 0.25), (-0.6, 0.22), (-0.85, 0.1)], c)
    for x, dx in ((-0.7, -0.06), (-0.5, 0.05), (0.15, -0.05), (0.32, 0.07)):
        f.line(x, 0.15, x + dx, 0.62, 0.1, c)
    f.curve([(0.55, -0.38), (0.6, -0.68), (0.82, -0.72)], 0.08, c).curve([(-0.84, -0.1), (-1.0, 0.1), (-0.95, 0.3)], 0.06, c)


def column(f, c=MARBLE):
    """from y = -1 to 1"""
    f.box(-0.26, -0.8, 0.26, 0.8, c).box(-0.42, -1, 0.42, -0.78, c).box(-0.42, 0.78, 0.42, 1, c)
    for x in (-0.13, 0, 0.13):
        f.line(x, -0.72, x, 0.72, 0.045, mix(c, INK, 0.3))


def temple(f, c=MARBLE, dark=NIGHT):
    f.polygon([(-0.95, -0.35), (0, -0.85), (0.95, -0.35)], c).polygon([(-0.55, -0.42), (0, -0.7), (0.55, -0.42)], mix(c, INK, 0.3)).box(-0.85, -0.33, 0.85, -0.2, c)
    for x in spread(-0.68, 0.68, 4):
        f.box(x - 0.1, -0.2, x + 0.1, 0.55, c)
    f.box(-0.9, 0.55, 0.9, 0.7, c).box(-1, 0.7, 1, 0.85, mix(c, INK, 0.2))


def bricks(f, x0, y0, x1, y1, c, rows=4, wide=0.42):
    f.box(x0, y0, x1, y1, mix(c, INK, 0.45))
    h = (y1 - y0) / rows
    for i in range(rows):
        x = x0 - (wide / 2 if i % 2 else 0)
        while x < x1 - 0.04:
            a, b = max(x0, x), min(x1, x + wide - 0.05)
            if b > a:
                f.box(a, y0 + h * i, b, y0 + h * (i + 1) - 0.05, mix(c, WHITE, 0.12 if (i * 5 + round(x * 9)) % 3 == 0 else 0))
            x += wide


def boat(f, hull=WOOD, sail=None, stripe=None):
    f.polygon([(-1, 0.25), (-0.8, 0.3), (0.8, 0.3), (1, 0.18), (0.72, 0.65), (-0.72, 0.65)], hull)
    if sail:
        f.line(0, 0.3, 0, -0.95, 0.08, mix(hull, INK, 0.2)).polygon([(-0.6, -0.8), (0.6, -0.8), (0.72, 0.1), (-0.72, 0.1)], sail)
        if stripe:
            f.box(-0.26, -0.8, 0.26, 0.1, stripe)


def horse(f, c=(150, 98, 64), mane=DARK):
    """its head and neck, looking to the right"""
    f.polygon([(-0.75, 1), (-0.55, 0.1), (-0.2, -0.55), (0.02, -0.98), (0.18, -0.62), (0.45, -0.45), (0.9, 0.05), (0.82, 0.3), (0.55, 0.3), (0.2, 0.06), (0.1, 0.4), (0.3, 1)], c)
    f.curve([(-0.02, -0.75), (-0.34, -0.35), (-0.6, 0.2), (-0.78, 0.85)], 0.2, mane).disc(0.3, -0.25, 0.07, INK)


def tablet(f, c=CLAY):
    f.polygon([(-0.62, -0.85), (0.62, -0.85), (0.7, 0.8), (-0.7, 0.8)], c)


def wedge(f, c=INK):
    """a mark pressed into clay"""
    f.polygon([(-0.5, -0.6), (0.5, -0.6), (0, 0)], c).line(0, -0.1, 0, 0.9, 0.14, c)


def ear(f, x, y, s, c=SUN):
    f.put(wheat, x, y, s, 0, c)


def field(f, y=0.25, soil=SOIL):
    ground(f, y, soil)
    for x in (-0.75, -0.4, 0, 0.4, 0.75):
        f.line(x * 0.45, y + 0.04, x * 1.05, 0.84 - 0.32 * abs(x), 0.06, mix(soil, INK, 0.35))


def bubbles(f, c, *spots):
    for x, y, r in spots:
        f.disc(x, y, r, c)


# ---------------------------------------------------------------- the Stone Age

@icon("stone_tools", STONE_AGE)
def _(f):
    g = f.at(-0.05, 0.02, 0.8, 28)
    g.line(0, 0.95, 0, -0.55, 0.17, WOOD).polygon([(-0.62, -0.72), (-0.1, -0.95), (0.5, -0.8), (0.72, -0.45), (0.45, -0.22), (-0.1, -0.2), (-0.58, -0.38)], FLINT)
    g.polygon([(-0.1, -0.95), (0.5, -0.8), (0.72, -0.45), (0.2, -0.6)], mix(FLINT, WHITE, 0.45)).polygon([(-0.62, -0.72), (-0.1, -0.95), (0.2, -0.6), (-0.1, -0.2)], mix(FLINT, INK, 0.2))
    g.curve([(-0.16, -0.42), (0.16, -0.24), (-0.16, -0.24), (0.16, -0.42)], 0.07, HIDE)


@icon("fire", STONE_AGE)
def _(f):
    f.glow(0, 0.05, 0.85, FIRE, 1.4, 0.75)
    for a in (-24, 24):
        f.at(0, 0.55, 1, a).line(-0.58, 0, 0.58, 0, 0.17, WOOD)
    for x, y, w, h, c in ((0, 0.5, 0.42, 1.15, FIRE), (-0.24, 0.5, 0.22, 0.7, FIRE), (0.25, 0.5, 0.22, 0.78, FIRE), (0.02, 0.5, 0.24, 0.7, SUN), (0, 0.5, 0.11, 0.36, WHITE)):
        f.at(x, y).polygon([(w * sin(pi * t) * (1 - 0.55 * t), -h * t) for t in spread(0, 1, 16)] + [(-w * sin(pi * t) * (1 - 0.35 * t), -h * t) for t in spread(1, 0, 16)][1:-1], c)


@icon("language", STONE_AGE)
def _(f):
    f.put(person, -0.42, 0.34, 0.5, 0, HIDE).put(person, 0.46, 0.42, 0.44, 0, OCHRE)
    f.oval(0.02, -0.45, 0.56, 0.29, BONE).polygon([(-0.3, -0.3), (-0.05, -0.22), (-0.32, -0.02)], BONE)
    bubbles(f, STONE_AGE, (-0.26, -0.45, 0.08), (0.02, -0.45, 0.08), (0.3, -0.45, 0.08))


@icon("throwing_spears", STONE_AGE)
def _(f):
    f.put(bull, 0.12, 0.42, 0.55, 0, mix(HIDE, INK, 0.15))
    for x, y in ((-0.3, -0.18), (0.12, -0.3)):
        f.put(spear, x, y, 0.55, 118, FLINT)
    for y in (-0.62, -0.02):
        f.line(-0.88 + 0.2 * abs(y), y - 0.1, -0.6 + 0.2 * abs(y), y, 0.05, STONE_AGE)


@icon("warm_clothing", STONE_AGE)
def _(f):
    f.polygon([(-0.22, -0.6), (0.22, -0.6), (0.44, -0.48), (0.78, 0.12), (0.52, 0.27), (0.4, 0.08), (0.48, 0.72), (-0.48, 0.72), (-0.4, 0.08), (-0.52, 0.27), (-0.78, 0.12), (-0.44, -0.48)], HIDE)
    f.curve([(-0.5, 0.7), (-0.25, 0.75), (0, 0.7), (0.25, 0.75), (0.5, 0.7)], 0.14, BONE).curve([(-0.27, -0.56), (0, -0.36), (0.27, -0.56)], 0.17, BONE)
    f.line(0, -0.3, 0, 0.62, 0.045, mix(HIDE, INK, 0.5))
    for y in (-0.12, 0.12, 0.36):
        f.line(-0.1, y - 0.05, 0.1, y + 0.05, 0.05, BONE)


@icon("shelters", STONE_AGE)
def _(f):
    ground(f, 0.5, mix(SOIL, INK, 0.25))
    for x in (-0.12, 0.12):
        f.line(x, -0.78, -x * 0.7, -0.5, 0.07, WOOD)
    f.polygon([(0, -0.62), (0.72, 0.58), (-0.72, 0.58)], HIDE).polygon([(0, -0.62), (0.72, 0.58), (0.3, 0.58)], mix(HIDE, INK, 0.25))
    f.polygon([(-0.04, -0.02), (0.2, 0.58), (-0.28, 0.58)], INK).glow(-0.04, 0.48, 0.28, FIRE, 1.2)
    zigzag(f, -0.36, 0.34, -0.06, 0.05, 4, 0.05, BONE)


@icon("cave_painting", STONE_AGE)
def _(f):
    f.disc(0, 0, 0.9, (120, 88, 66)).disc(-0.35, -0.45, 0.4, (132, 98, 74)).disc(0.4, 0.4, 0.42, (108, 78, 58))
    f.put(bull, 0.08, -0.12, 0.66, 0, (84, 36, 28))
    for x, y in ((-0.42, 0.52), (0.08, 0.6)):
        g = f.at(x, y, 0.24, -8 if x < 0 else 10)
        g.oval(0, 0.25, 0.42, 0.46, OCHRE)
        for i, a in enumerate((-62, -26, -4, 18, 44)):
            g.at(0, 0.2, 1, a).line(0, -0.3, 0, -0.75 if i == 0 else -1.02 + 0.06 * abs(i - 2.5), 0.17, OCHRE)
    f.ring(0.955, 0.09, STONE_AGE)


@icon("healing_herbs", STONE_AGE)
def _(f):
    f.polygon(ell(0, 0.18, 0.66, 0.56, 0, 0, pi, 24), FLINT).line(-0.7, 0.2, 0.7, 0.2, 0.13, mix(FLINT, WHITE, 0.3)).box(-0.28, 0.7, 0.28, 0.8, mix(FLINT, INK, 0.3))
    f.at(0.18, 0.1, 1, 24).line(0, 0, 0, -0.75, 0.17, BONE)
    for x, a, c in ((-0.05, -120, LEAF), (-0.2, -95, mix(LEAF, SUN, 0.35)), (-0.3, -150, mix(LEAF, INK, 0.15))):
        f.put(leaf, x, 0.12, 0.66, a, c)
    bubbles(f, PINK, (-0.62, -0.32, 0.08), (-0.5, -0.42, 0.08), (-0.6, -0.5, 0.08))


@icon("dugout_boats", STONE_AGE)
def _(f):
    ground(f, 0.32, SEA)
    f.put(person, -0.12, -0.12, 0.42, 0, OCHRE)
    f.polygon([(-0.8, 0.05), (0.8, 0.05), (0.62, 0.42), (-0.6, 0.42)], WOOD).oval(0, 0.07, 0.72, 0.09, mix(WOOD, INK, 0.45))
    f.line(0.05, -0.2, 0.5, 0.55, 0.07, BONE).oval(0.54, 0.62, 0.09, 0.16, BONE, -30)
    f.put(ripple, -0.05, 0.6, 0.66, 0, CYAN).put(ripple, 0.05, 0.78, 0.4, 0, CYAN, phase=1.5)


@icon("ancestor_rites", STONE_AGE)
def _(f):
    f.disc(0.0, -0.18, 0.3, SUN).glow(0, -0.18, 0.62, SUN, 1.6, 0.7)
    ground(f, 0.5, mix(LEAF, INK, 0.55))
    for x0, x1 in ((-0.62, -0.38), (0.38, 0.62)):
        f.polygon([(x0, 0.6), (x0 + 0.03, -0.28), (x1 - 0.02, -0.28), (x1, 0.6)], FLINT).box(x1 - 0.09, -0.28, x1 - 0.02, 0.6, mix(FLINT, INK, 0.3))
    f.polygon([(-0.76, -0.5), (0.74, -0.53), (0.78, -0.27), (-0.74, -0.25)], mix(FLINT, WHITE, 0.2))
    for x, h in ((-0.18, 0.2), (0.16, 0.26)):
        f.polygon([(x - 0.08, 0.6), (x - 0.06, 0.6 - h), (x + 0.07, 0.58 - h), (x + 0.09, 0.6)], mix(FLINT, INK, 0.25))


@icon("herding", STONE_AGE)
def _(f):
    ground(f, 0.4, mix(LEAF, INK, 0.3))
    for x, y, s in ((-0.34, 0.12, 0.62), (0.4, 0.36, 0.7)):
        g = f.at(x, y, s)
        for lx in (-0.3, -0.12, 0.16, 0.32):
            g.line(lx, 0.25, lx, 0.62, 0.1, DARK)
        bubbles(g, BONE, (-0.32, 0.02, 0.26), (0, -0.1, 0.32), (0.3, 0.02, 0.26), (0, 0.16, 0.32), (-0.26, 0.2, 0.2), (0.26, 0.2, 0.2))
        g.oval(0.58, -0.08, 0.2, 0.15, DARK, 20).oval(0.46, -0.16, 0.12, 0.06, DARK, -30).disc(0.62, -0.12, 0.035, WHITE)
    f.curve([(-0.62, 0.5), (-0.62, -0.45), (-0.55, -0.62), (-0.38, -0.62), (-0.32, -0.46)], 0.07, WOOD)


@icon("farming", STONE_AGE)
def _(f):
    f.disc(0.42, -0.42, 0.2, SUN)
    field(f, 0.3)
    for x, s in ((-0.44, 0.5), (0.0, 0.62), (0.44, 0.5)):
        ear(f, x, 0.42 - s * 0.55, s)


# ---------------------------------------------------------------- the Copper Age

@icon("pottery", COPPER_AGE)
def _(f):
    f.put(pot, 0, 0.02, 0.8, 0, CLAY, BONE)
    zigzag(f, -0.5, 0.5, -0.02, 0.06, 6, 0.05, INK)


@icon("weaving", COPPER_AGE)
def _(f):
    for x in (-0.6, 0.6):
        f.line(x, -0.62, x, 0.66, 0.12, WOOD)
    f.line(-0.72, -0.55, 0.72, -0.55, 0.13, WOOD)
    for x in spread(-0.42, 0.42, 8):
        f.line(x, -0.5, x, 0.58, 0.035, BONE)
    for i, c in enumerate((OCHRE, BONE, BLUE, BONE, OCHRE)):
        f.box(-0.46, -0.42 + 0.13 * i, 0.46, -0.31 + 0.13 * i, c)
    zigzag(f, -0.44, 0.44, -0.1, 0.04, 6, 0.045, SUN)
    for x in spread(-0.42, 0.42, 4):
        f.disc(x, 0.62, 0.09, CLAY)
    f.at(0.1, 0.3, 1, -14).polygon([(-0.36, 0), (0, -0.09), (0.36, 0), (0, 0.09)], COPPER)


@icon("mud_brick", COPPER_AGE)
def _(f):
    bricks(f, -0.64, -0.15, 0.64, 0.62, MUD, 5, 0.34)
    f.box(-0.74, -0.33, 0.74, -0.15, mix(MUD, WHITE, 0.25)).box(-0.17, 0.12, 0.17, 0.62, INK)
    for x in (-0.5, -0.2, 0.2, 0.5):
        f.disc(x, -0.24, 0.05, WOOD)
    f.box(-0.3, -0.62, 0.42, -0.33, mix(MUD, INK, 0.12)).line(-0.62, 0.62, -0.42, -0.4, 0.06, WOOD).line(-0.44, 0.62, -0.26, -0.4, 0.06, WOOD)
    for t in (0.2, 0.4, 0.6, 0.8):
        f.line(-0.62 + 0.2 * t, 0.62 - 1.02 * t, -0.44 + 0.18 * t, 0.62 - 1.02 * t, 0.045, WOOD)


@icon("village_council", COPPER_AGE)
def _(f):
    f.glow(0, 0.18, 0.5, FIRE, 1.3)
    for x, y, a in around(5, 0.56, -90):
        f.put(person, x, y * 0.72 + 0.0, 0.29, 0, (BONE, HIDE, OCHRE, COPPER, MUD)[round((a + 90) / 72)])
    f.put(flame, 0, 0.28, 1, 180, 0, 0, 0.46, 0.13)
    f.line(-0.17, 0.32, 0.17, 0.26, 0.07, WOOD).line(-0.17, 0.26, 0.17, 0.32, 0.07, WOOD)


@icon("copper_smelting", COPPER_AGE)
def _(f):
    f.glow(0, 0.3, 0.7, FIRE, 1.4, 0.8)
    f.polygon([(-0.55, 0.62), (-0.42, -0.2), (-0.2, -0.5), (0.2, -0.5), (0.42, -0.2), (0.55, 0.62)], mix(CLAY, INK, 0.3)).polygon(ell(0, 0.62, 0.27, 0.42, 0, pi, TAU, 20), SUN)
    f.oval(0, -0.5, 0.2, 0.07, FIRE)
    f.curve([(0, 0.58), (0.25, 0.68), (0.5, 0.7), (0.62, 0.76)], 0.12, COPPER)
    bubbles(f, STEEL, (0.06, -0.66, 0.09), (0.2, -0.78, 0.07))
    bubbles(f, (84, 178, 140), (-0.6, 0.46, 0.13), (-0.68, 0.24, 0.1))


@icon("shore_sleds", COPPER_AGE)
def _(f):
    ground(f, 0.46, MUD)
    f.polygon([(-1, 0.46), (-0.48, 0.46), (-0.58, 1), (-1, 1)], SEA)
    # Curved wooden/reed sled runners with copper bindings
    f.curve([(-0.78, 0.44), (-0.6, 0.5), (0.58, 0.5), (0.82, 0.28)], 0.1, WOOD)
    f.line(-0.5, 0.3, 0.5, 0.3, 0.09, WOOD)
    for x in (-0.36, 0.32):
        f.line(x, 0.3, x, 0.48, 0.08, COPPER)
    # Water-filled brine hide bladder lashed onto the sled
    f.oval(-0.04, 0.02, 0.5, 0.28, HIDE)
    f.oval(-0.06, -0.02, 0.38, 0.16, mix(WATER, CYAN, 0.35))
    for x in (-0.28, 0.2):
        f.line(x, -0.24, x, 0.3, 0.06, COPPER)
    # Trailing water drops & copper ore nugget
    bubbles(f, CYAN, (-0.64, 0.22, 0.08), (-0.48, 0.12, 0.06), (0.46, 0.16, 0.06))
    f.polygon([(0.48, 0.3), (0.64, 0.1), (0.78, 0.26), (0.66, 0.42)], COPPER)


@icon("barter", COPPER_AGE)
def _(f):
    f.put(pot, -0.42, -0.2, 0.36, 0, CLAY, BONE)
    g = f.at(0.44, 0.24, 0.36)
    g.polygon([(-0.95, -0.55), (0.7, -0.8), (0.95, 0.5), (-0.7, 0.8)], COPPER).line(-0.7, 0.45, 0.8, 0.2, 0.09, mix(COPPER, INK, 0.35)).line(-0.8, -0.1, 0.72, -0.35, 0.09, mix(COPPER, INK, 0.35))
    f.at(0, 0.02).put(swing, 0, 0, 0.78, 0, BONE, -78, -12, 0.85, 0.12).put(swing, 0, 0, 0.78, 0, BONE, 102, 168, 0.85, 0.12)


@icon("irrigation", COPPER_AGE)
def _(f):
    f.disc(0, 0, 0.9, mix(LEAF, SOIL, 0.45))
    for i, y in enumerate((-0.42, 0.05, 0.52)):
        for x0, x1 in ((-0.76 if i == 1 else -0.58, -0.2), (0.26, 0.76 if i == 1 else 0.58)):
            f.line(x0, y - 0.13, x1, y - 0.13, 0.1, SUN).line(x0, y + 0.0, x1, y + 0.0, 0.1, LEAF)
    f.curve([(0.0, -0.95), (0.1, -0.5), (-0.02, 0), (0.08, 0.5), (0, 0.95)], 0.24, WATER)
    for y in (-0.24, 0.24):
        f.line(-0.74, y, 0.74, y, 0.09, WATER)
    f.rim(COPPER_AGE)


@icon("brewing", COPPER_AGE)
def _(f):
    f.box(-0.46, -0.22, 0.32, 0.62, mix(CLAY, WOOD, 0.3)).arc(0.36, 0.2, 0.25, 0.12, mix(CLAY, WOOD, 0.3), -90, 90)
    f.line(-0.46, 0.44, 0.32, 0.44, 0.07, COPPER).line(-0.46, 0.0, 0.32, 0.0, 0.07, COPPER)
    bubbles(f, WHITE, (-0.4, -0.3, 0.16), (-0.18, -0.38, 0.2), (0.08, -0.36, 0.18), (0.28, -0.28, 0.14), (-0.46, -0.1, 0.09))
    bubbles(f, BONE, (-0.2, -0.66, 0.06), (0.05, -0.74, 0.05), (0.18, -0.62, 0.045))
    ear(f, 0.68, 0.0, 0.3)


@icon("the_wheel", COPPER_AGE)
def _(f):
    f.disc(0, 0, 0.7, WOOD).disc(0, 0, 0.58, mix(WOOD, WHITE, 0.18))
    for y in (-0.3, 0.3):
        f.line(-0.5, y, 0.5, y, 0.05, mix(WOOD, INK, 0.45))
    f.line(-0.24, -0.5, -0.24, 0.5, 0.1, WOOD).line(0.24, -0.5, 0.24, 0.5, 0.1, WOOD).arc(0, 0, 0.7, 0.12, COPPER).disc(0, 0, 0.18, COPPER).disc(0, 0, 0.08, INK)


@icon("sailing", COPPER_AGE)
def _(f):
    ground(f, 0.4, SEA)
    f.put(boat, 0, 0.0, 0.76, 0, WOOD, BONE, OCHRE)
    f.put(ripple, 0, 0.56, 0.7, 0, CYAN).put(ripple, 0, 0.76, 0.4, 0, CYAN, phase=1.2)


@icon("calendar", COPPER_AGE)
def _(f):
    f.disc(0, 0, 0.74, mix(CLAY, INK, 0.2)).arc(0, 0, 0.74, 0.07, BONE)
    for i, (x, y, _a) in enumerate(around(12, 0.57)):
        f.disc(x, y, 0.085, BONE if i % 3 else SUN)
    f.put(sun, -0.12, 0, 0.3).disc(0.23, 0, 0.17, BONE).disc(0.3, -0.03, 0.14, mix(CLAY, INK, 0.2))


# ---------------------------------------------------------------- the Bronze Age

@icon("bronze_casting", BRONZE_AGE)
def _(f):
    f.polygon([(-0.52, -0.62), (0.12, -0.74), (0.2, -0.32), (-0.02, -0.1), (-0.32, -0.06), (-0.52, -0.26)], DARK).oval(-0.2, -0.67, 0.32, 0.08, FIRE, -10)
    f.curve([(0.14, -0.66), (0.28, -0.5), (0.26, 0.0), (0.24, 0.22)], 0.11, SUN).glow(0.24, 0.2, 0.4, FIRE, 1.3)
    f.box(-0.56, 0.2, 0.7, 0.62, mix(CLAY, INK, 0.25)).polygon([(-0.44, 0.33), (0.4, 0.29), (0.6, 0.41), (0.4, 0.53), (-0.44, 0.49)], BRONZE)
    f.line(-0.5, -0.4, -0.85, -0.22, 0.09, STEEL)


@icon("writing", BRONZE_AGE)
def _(f):
    f.put(tablet, -0.08, 0.04, 0.8)
    for i, (x, y, a) in enumerate(((-0.38, -0.36, 0), (-0.12, -0.36, 90), (0.18, -0.36, 0), (-0.36, 0.04, -35), (-0.06, 0.04, 0), (0.2, 0.06, 35), (-0.34, 0.42, 90), (0.02, 0.42, 0))):
        f.put(wedge, x, y, 0.19, a, mix(CLAY, INK, 0.65))
    f.at(0.5, 0.18, 1, 28).polygon([(-0.07, -0.72), (0.07, -0.72), (0.07, 0.32), (0, 0.46), (-0.07, 0.32)], BONE)


@icon("plough", BRONZE_AGE)
def _(f):
    field(f, 0.42)
    f.curve([(0.82, -0.18), (0.2, -0.05), (-0.18, 0.16), (-0.36, 0.42)], 0.13, WOOD).curve([(-0.24, 0.24), (-0.5, -0.2), (-0.72, -0.44)], 0.12, WOOD)
    f.polygon([(-0.5, 0.36), (-0.14, 0.28), (0.12, 0.58), (-0.3, 0.6)], BRONZE).line(0.76, -0.42, 0.8, 0.06, 0.1, WOOD)
    f.curve([(-0.2, 0.62), (-0.45, 0.5), (-0.66, 0.56)], 0.12, mix(SOIL, WHITE, 0.2))


@icon("kingship", BRONZE_AGE)
def _(f):
    f.polygon([(-0.66, 0.36), (-0.74, -0.36), (-0.36, 0.0), (0, -0.62), (0.36, 0.0), (0.74, -0.36), (0.66, 0.36)], SUN).box(-0.68, 0.36, 0.68, 0.58, mix(SUN, FIRE, 0.35))
    bubbles(f, SUN, (-0.74, -0.42, 0.1), (0, -0.68, 0.11), (0.74, -0.42, 0.1))
    f.put(gem, 0, 0.14, 0.17, 0, RED)
    bubbles(f, CYAN, (-0.4, 0.47, 0.07), (0.4, 0.47, 0.07))
    f.disc(0, 0.47, 0.07, WHITE)


@icon("city_walls", BRONZE_AGE)
def _(f):
    bricks(f, -0.78, -0.02, 0.78, 0.5, MUD, 4, 0.36)
    for x in (-0.44, 0.44):
        bricks(f, x - 0.22, -0.4, x + 0.22, 0.5, mix(MUD, WHITE, 0.15), 6, 0.3)
        for dx in (-0.17, 0, 0.17):
            f.box(x + dx - 0.055, -0.54, x + dx + 0.055, -0.38, mix(MUD, WHITE, 0.15))
    f.box(-0.18, 0.18, 0.18, 0.5, WOOD).polygon(ell(0, 0.18, 0.18, 0.18, 0, pi, TAU, 16), WOOD).line(0, 0.02, 0, 0.5, 0.04, INK).box(-0.72, 0.5, 0.72, 0.58, mix(MUD, INK, 0.45))
    f.line(-0.44, -0.54, -0.44, -0.8, 0.04, WOOD).polygon([(-0.44, -0.8), (-0.16, -0.72), (-0.44, -0.62)], RED)


@icon("mathematics", BRONZE_AGE)
def _(f):
    f.polygon([(-0.38, 0.34), (0.42, 0.34), (-0.38, -0.3)], BRONZE, 0.55).curve([(-0.38, 0.34), (0.42, 0.34), (-0.38, -0.3), (-0.38, 0.34)], 0.06, BONE)
    f.box(-0.38, 0.34, 0.42, 0.7, CYAN, 0.35).box(-0.7, -0.3, -0.38, 0.34, PINK, 0.35)
    f.at(-0.38, -0.3, 1, 38.7).box(0, -0.42, 1.02, 0, SUN, 0.35)
    f.curve([(-0.38, 0.2), (-0.24, 0.2), (-0.24, 0.34)], 0.045, BONE)


@icon("horse_riding", BRONZE_AGE)
def _(f):
    f.put(horse, -0.02, 0.06, 0.78)
    f.curve([(0.34, -0.02), (0.24, 0.12), (0.1, 0.0), (0.12, -0.36)], 0.05, BRONZE).curve([(0.24, 0.12), (-0.1, 0.42), (-0.3, 0.62)], 0.05, BRONZE)


@icon("storehouses", BRONZE_AGE)
def _(f):
    f.box(-0.62, -0.12, 0.62, 0.6, MUD).polygon([(-0.78, -0.1), (-0.5, -0.5), (0.5, -0.5), (0.78, -0.1)], WOOD)
    for x in (-0.36, 0.0, 0.36):
        f.put(pot, x, 0.32, 0.24, 0, (CLAY, BRONZE, CLAY)[round(x / 0.36) + 1], BONE)
    f.put(coin, 0.52, 0.52, 0.24).line(-0.5, -0.02, 0.5, -0.02, 0.05, mix(MUD, INK, 0.45))


@icon("code_of_laws", BRONZE_AGE)
def _(f):
    f.box(-0.42, -0.4, 0.42, 0.66, DARK).polygon(ell(0, -0.4, 0.42, 0.34, 0, pi, TAU, 24), DARK).arc(0, -0.4, 0.3, 0.05, BRONZE, 180, 360)
    f.put(star, 0, -0.46, 0.16, 0, SUN, 8, 0.45)
    for i in range(6):
        f.line(-0.3, -0.2 + 0.14 * i, 0.3 if i % 2 == 0 else 0.12, -0.2 + 0.14 * i, 0.055, BONE)
    f.box(-0.58, 0.62, 0.58, 0.76, mix(DARK, WHITE, 0.25))


@icon("star_charts", BRONZE_AGE)
def _(f):
    f.disc(0, 0, 0.72, (34, 78, 92)).arc(0, 0, 0.72, 0.08, BRONZE).disc(-0.3, -0.05, 0.22, SUN).disc(0.32, -0.06, 0.22, BONE).disc(0.43, -0.12, 0.2, (34, 78, 92))
    for x, y in ((0.02, -0.42), (0.12, -0.32), (-0.02, -0.3), (0.05, -0.22), (0.16, -0.46), (-0.3, -0.5), (0.45, 0.32), (-0.45, 0.35), (0.0, 0.18), (-0.1, -0.56)):
        f.disc(x, y, 0.045, SUN)
    f.arc(0, 0.86, 0.5, 0.08, BRONZE, 215, 325)


@icon("sea_trade", BRONZE_AGE)
def _(f):
    ground(f, 0.38, SEA)
    f.put(boat, 0, -0.04, 0.76, 0, mix(WOOD, RED, 0.2), (150, 70, 140), SUN)
    for x in (-0.38, -0.13, 0.13, 0.38):
        f.put(pot, x, 0.14, 0.14, 0, CLAY, BONE)
    f.disc(0.66, 0.2, 0.05, WHITE).put(ripple, 0, 0.56, 0.7, 0, CYAN).put(ripple, 0, 0.75, 0.42, 0, CYAN, phase=1)


# ---------------------------------------------------------------- the Iron Age

@icon("iron_smelting", IRON_AGE)
def _(f):
    f.polygon([(-0.62, 0.12), (0.72, 0.12), (0.5, 0.32), (0.2, 0.38), (0.24, 0.56), (0.42, 0.7), (-0.42, 0.7), (-0.24, 0.56), (-0.2, 0.38), (-0.42, 0.3)], IRON).line(-0.6, 0.14, 0.68, 0.14, 0.06, WHITE)
    f.box(-0.34, 0.0, 0.42, 0.11, FIRE).glow(0.04, 0.02, 0.45, FIRE, 1.4)
    f.put(hammer, 0.22, -0.34, 0.5, -52, mix(IRON, INK, 0.2))
    for x, y in ((-0.52, -0.2), (-0.62, -0.02), (-0.4, -0.36), (0.66, -0.1)):
        f.disc(x, y, 0.045, SUN)


@icon("alphabet", IRON_AGE)
def _(f):
    # an A on its side, as it was when it still was an ox, and what became of it
    g = f.at(-0.36, 0.02, 0.36, -90)
    g.line(-0.7, 0.9, 0, -0.9, 0.22, BRONZE).line(0.7, 0.9, 0, -0.9, 0.22, BRONZE).line(-0.75, 0.25, 0.75, 0.25, 0.2, BRONZE)
    h = f.at(0.38, 0.02, 0.4)
    h.line(-0.6, 0.9, 0, -0.9, 0.22, MARBLE).line(0.6, 0.9, 0, -0.9, 0.22, MARBLE).line(-0.38, 0.3, 0.38, 0.3, 0.18, MARBLE)
    f.line(-0.12, 0.62, 0.12, 0.62, 0.07, IRON_AGE).line(-0.62, 0.62, 0.72, 0.62, 0.05, IRON_AGE)


@icon("iron_ploughs", IRON_AGE)
def _(f):
    field(f, 0.38, mix(SOIL, INK, 0.25))
    f.polygon([(-0.56, 0.3), (0.08, -0.12), (0.34, 0.02), (0.16, 0.52), (-0.24, 0.6)], IRON).polygon([(-0.56, 0.3), (0.08, -0.12), (-0.02, 0.2)], mix(IRON, WHITE, 0.5))
    f.curve([(0.12, 0.05), (0.42, -0.36), (0.8, -0.44)], 0.12, WOOD).line(-0.06, -0.06, -0.3, -0.62, 0.11, WOOD)
    ear(f, -0.62, 0.02, 0.3)


@icon("coinage", IRON_AGE)
def _(f):
    f.put(coins, 0.36, 0.34, 0.4, 0, 3)
    f.disc(-0.16, -0.1, 0.5, mix(SUN, FIRE, 0.45)).disc(-0.16, -0.1, 0.42, SUN)
    g = f.at(-0.16, -0.08, 0.36)
    g.polygon([(-0.35, 0.95), (-0.3, 0.45), (-0.55, 0.0), (-0.45, -0.6), (0.05, -0.85), (0.4, -0.55), (0.42, -0.2), (0.62, 0.05), (0.42, 0.14), (0.42, 0.42), (0.1, 0.5), (0.2, 0.95)], mix(SUN, FIRE, 0.65))
    for a in (200, 230, 260, 290):
        g.disc(0.72 * cos(math.radians(a)), 0.05 + 0.8 * sin(math.radians(a)), 0.11, WHITE)


@icon("paved_roads", IRON_AGE)
def _(f):
    ground(f, -0.1, mix(LEAF, INK, 0.45))
    f.polygon([(-0.08, -0.1), (0.1, -0.1), (0.56, 0.7), (-0.56, 0.7)], FLINT)
    for i, y in enumerate((0.0, 0.12, 0.28, 0.48)):
        w = 0.09 + 0.6 * (y + 0.1)
        f.line(-w, y, w, y, 0.035, mix(FLINT, INK, 0.5))
        for k in (-0.4, 0.1, 0.55) if i % 2 else (-0.15, 0.35):
            f.line(k * w, y, k * w * 1.25, min(0.7, y + 0.14 + 0.05 * i), 0.035, mix(FLINT, INK, 0.5))
    f.disc(0, -0.34, 0.2, SUN)
    f.box(0.52, -0.02, 0.7, 0.4, MARBLE).polygon(ell(0.61, -0.02, 0.09, 0.09, 0, pi, TAU, 10), MARBLE).line(0.56, 0.12, 0.66, 0.12, 0.04, INK).line(0.56, 0.22, 0.66, 0.22, 0.04, INK)


@icon("shield_wall", IRON_AGE)
def _(f):
    for x in (-0.5, -0.17, 0.17, 0.5):
        f.put(spear, x + 0.08, -0.2, 0.62, 8, IRON)
    for x, c in ((-0.48, RED), (0.48, RED), (0.0, BLUE)):
        f.disc(x, 0.22, 0.39, BRONZE).disc(x, 0.22, 0.31, c).put(star, x, 0.22, 0.24, 0, BRONZE, 4, 0.3)


@icon("deep_wells", IRON_AGE)
def _(f):
    bricks(f, -0.52, 0.12, 0.52, 0.64, FLINT, 3, 0.34)
    f.oval(0, 0.12, 0.54, 0.15, mix(FLINT, WHITE, 0.25)).oval(0, 0.12, 0.41, 0.1, INK)
    for x in (-0.46, 0.46):
        f.line(x, 0.1, x, -0.5, 0.1, WOOD)
    f.polygon([(-0.72, -0.42), (0, -0.78), (0.72, -0.42)], OCHRE).line(-0.44, -0.3, 0.44, -0.3, 0.09, WOOD).line(0, -0.3, 0, -0.08, 0.04, BONE)
    f.polygon([(-0.15, -0.1), (0.15, -0.1), (0.11, 0.14), (-0.11, 0.14)], IRON).oval(0, -0.09, 0.14, 0.04, WATER)


@icon("siegecraft", IRON_AGE)
def _(f):
    for x in (-0.42, 0.42):
        f.disc(x, 0.52, 0.18, WOOD).disc(x, 0.52, 0.07, IRON)
    f.polygon([(-0.6, 0.42), (0.6, 0.42), (0.6, 0.3), (-0.6, 0.3)], WOOD).line(-0.36, 0.32, 0.0, -0.12, 0.1, WOOD).line(0.36, 0.32, 0.0, -0.12, 0.1, WOOD)
    f.line(-0.62, 0.22, 0.52, -0.62, 0.1, mix(WOOD, WHITE, 0.2)).box(-0.74, 0.08, -0.46, 0.34, DARK)
    f.disc(0.58, -0.62, 0.15, FLINT).arc(0.1, -0.1, 0.72, 0.04, IRON_AGE, -40, 6)


@icon("epic_poetry", IRON_AGE)
def _(f):
    f.curve([(-0.36, 0.42), (-0.6, 0.0), (-0.36, -0.36), (-0.44, -0.66)], 0.14, BRONZE).curve([(0.36, 0.42), (0.6, 0.0), (0.36, -0.36), (0.44, -0.66)], 0.14, BRONZE)
    f.line(-0.5, -0.46, 0.5, -0.46, 0.09, WOOD).polygon(ell(0, 0.42, 0.46, 0.24), WOOD).disc(0, 0.42, 0.09, INK)
    for x in (-0.18, -0.06, 0.06, 0.18):
        f.line(x, -0.44, x * 0.7, 0.44, 0.03, WHITE)
    bubbles(f, SUN, (-0.44, -0.68, 0.09), (0.44, -0.68, 0.09))


@icon("navigation", IRON_AGE)
def _(f):
    ground(f, 0.46, SEA)
    f.put(boat, -0.1, 0.24, 0.42, 0, WOOD, MARBLE, RED)
    stars = [(-0.62, -0.18), (-0.42, -0.36), (-0.2, -0.4), (0.0, -0.52), (0.3, -0.42), (0.36, -0.64), (0.06, -0.72)]
    f.curve(stars + stars[3:4], 0.03, IRON_AGE, 0.7)
    for x, y in stars:
        f.put(star, x, y, 0.1, 0, WHITE, 4, 0.35)
    f.glow(0.62, -0.1, 0.24, SUN, 1.3).put(star, 0.62, -0.1, 0.17, 0, SUN, 4, 0.25).put(ripple, 0, 0.66, 0.6, 0, CYAN)


# ---------------------------------------------------------------- the ancient world

@icon("monumental_masonry", ANCIENT_AGE)
def _(f):
    f.put(sun, 0.5, -0.46, 0.22)
    ground(f, 0.5, (196, 160, 104))
    f.polygon([(-0.06, -0.56), (-0.8, 0.52), (0.36, 0.52)], (232, 204, 146)).polygon([(-0.06, -0.56), (0.36, 0.52), (0.72, 0.42)], (168, 134, 88))
    for t in (0.25, 0.45, 0.65, 0.85):
        f.line(-0.06 - 0.74 * t, -0.56 + 1.08 * t, -0.06 + 0.42 * t, -0.56 + 1.08 * t, 0.03, (176, 146, 96))
    f.polygon([(-0.06, -0.56), (-0.19, -0.37), (0.013, -0.37)], WHITE).box(-0.5, 0.56, -0.24, 0.74, MARBLE).line(-0.24, 0.66, 0.14, 0.72, 0.04, WOOD)


@icon("philosophy", ANCIENT_AGE)
def _(f):
    # a marble head, thinking
    f.polygon([(-0.5, 0.74), (-0.36, 0.36), (-0.5, 0.02), (-0.48, -0.4), (-0.14, -0.66), (0.26, -0.58), (0.42, -0.28), (0.42, -0.1), (0.58, 0.12), (0.42, 0.2), (0.42, 0.34), (0.3, 0.62), (0.06, 0.62), (0.16, 0.74)], MARBLE)
    bubbles(f, mix(MARBLE, INK, 0.25), (-0.42, -0.36, 0.13), (-0.26, -0.54, 0.13), (-0.04, -0.62, 0.13), (0.18, -0.56, 0.12), (-0.5, -0.12, 0.12), (0.34, 0.42, 0.12), (0.18, 0.54, 0.13), (0.0, 0.5, 0.11), (0.4, 0.28, 0.08))
    f.line(0.2, -0.16, 0.36, -0.16, 0.05, INK).disc(0.28, -0.08, 0.045, INK).glow(0.62, -0.5, 0.26, SUN, 1.2).disc(0.62, -0.5, 0.09, SUN)


@icon("organized_faith", ANCIENT_AGE)
def _(f):
    f.glow(0, -0.1, 0.85, SUN, 1.5, 0.6)
    f.put(temple, 0, 0.12, 0.66).put(flame, 0, 0.32, 1, 180, 0, 0, 0.3, 0.08)
    f.put(sun, 0, -0.64, 0.2)


@icon("aqueducts", ANCIENT_AGE)
def _(f):
    f.polygon([(-0.62, 0.66), (0.62, 0.66), (0.86, 0.1), (-0.86, 0.1)], mix(LEAF, INK, 0.4), 0.8)
    f.box(-0.88, -0.38, 0.88, -0.16, MARBLE).line(-0.86, -0.42, 0.86, -0.42, 0.1, WATER)
    for x in (-0.68, -0.23, 0.23, 0.68):
        f.box(x - 0.1, -0.2, x + 0.1, 0.4 if abs(x) > 0.5 else 0.6, MARBLE)
    for x in (-0.455, 0, 0.455):
        f.box(x - 0.23, -0.2, x + 0.23, 0.04, MARBLE).disc(x, 0.06, 0.135, NIGHT).box(x - 0.135, 0.06, x + 0.135, 0.12, NIGHT)
    f.rim(ANCIENT_AGE)


@icon("civic_law", ANCIENT_AGE)
def _(f):
    f.line(0, -0.6, 0, 0.56, 0.1, BRONZE).line(-0.36, 0.64, 0.36, 0.64, 0.14, BRONZE).line(-0.56, -0.44, 0.56, -0.44, 0.09, BRONZE).disc(0, -0.6, 0.11, SUN)
    for x in (-0.54, 0.54):
        f.line(x, -0.42, x - 0.2, 0.06, 0.035, BONE).line(x, -0.42, x + 0.2, 0.06, 0.035, BONE).polygon(ell(x, 0.06, 0.27, 0.2, 0, 0, pi, 18), SUN)
    f.box(-0.66, -0.1, -0.42, 0.05, MARBLE).disc(0.54, -0.02, 0.09, MARBLE)


@icon("medicine_schools", ANCIENT_AGE)
def _(f):
    f.line(0, -0.72, 0, 0.76, 0.12, WOOD).disc(0, -0.74, 0.1, BRONZE)
    f.curve([(0.28 * sin(5.2 * t + 0.5) * (0.55 + 0.45 * t), -0.52 + 1.2 * t) for t in spread(0, 1, 40)], 0.13, LEAF).disc(0.13, -0.54, 0.13, LEAF).disc(0.18, -0.57, 0.03, INK).curve([(0.24, -0.54), (0.38, -0.56)], 0.03, RED)
    for s in (-1, 1):
        for i in range(3):
            f.put(leaf, s * 0.62, 0.42 - 0.3 * i, 0.3, -90 + s * 30, mix(LEAF, SUN, 0.4))


@icon("theatre", ANCIENT_AGE)
def _(f):
    for x, y, a, c, smile in ((-0.3, -0.12, -10, MARBLE, 1), (0.34, 0.16, 10, OCHRE, -1)):
        g = f.at(x, y, 0.5, a)
        g.polygon([(-0.8, -0.8), (0, -0.95), (0.8, -0.8), (0.72, 0.2), (0.35, 0.85), (0, 1), (-0.35, 0.85), (-0.72, 0.2)], c)
        for s in (-1, 1):
            g.oval(s * 0.33, -0.25, 0.2, 0.12, INK, s * 14 * smile)
        g.polygon(ell(0, 0.28 if smile > 0 else 0.62, 0.42, 0.34, 0, 0, pi, 16) if smile > 0 else ell(0, 0.66, 0.4, 0.34, 0, pi, TAU, 16), INK)


@icon("concrete", ANCIENT_AGE)
def _(f):
    f.polygon(ell(0, 0.34, 0.72, 0.8, 0, pi, TAU, 36), MARBLE).polygon(ell(0, 0.34, 0.72, 0.8, 0, pi * 1.5, TAU, 20) + [(0, 0.34)], mix(MARBLE, INK, 0.16)).oval(0, -0.4, 0.17, 0.06, CYAN)
    for r in (0.3, 0.52):
        for i in range(7):
            a = pi + pi * (i + 0.5) / 7
            f.oval(r * 1.05 * cos(a), 0.34 + r * 1.12 * sin(a), 0.055, 0.055, mix(MARBLE, INK, 0.4))
    f.box(-0.8, 0.34, 0.8, 0.5, mix(MARBLE, WHITE, 0.3)).box(-0.7, 0.5, 0.7, 0.66, FLINT)


@icon("legions", ANCIENT_AGE)
def _(f):
    f.box(-0.44, -0.44, 0.44, 0.68, RED).curve([(-0.44, -0.44), (0.44, -0.44), (0.44, 0.68), (-0.44, 0.68), (-0.44, -0.44)], 0.08, SUN).disc(0, 0.12, 0.15, SUN)
    for a in (45, 135, 225, 315):
        f.at(0, 0.12, 1, a).put(dart, 0.32, 0, 0.13, 0, SUN)
    f.put(sword, 0.62, 0.06, 0.56, 0).line(-0.6, 0.64, -0.6, -0.48, 0.07, WOOD).put(dart, -0.6, -0.54, 0.14, -90, SUN)


@icon("water_mills", ANCIENT_AGE)
def _(f):
    f.box(0.12, -0.36, 0.76, 0.42, MUD).polygon([(0.0, -0.32), (0.44, -0.7), (0.84, -0.32)], OCHRE).box(0.42, -0.14, 0.6, 0.06, SUN)
    f.arc(-0.2, 0.12, 0.46, 0.09, WOOD).arc(-0.2, 0.12, 0.26, 0.05, WOOD)
    for x, y, a in around(8, 0.5):
        f.line(-0.2, 0.12, -0.2 + x * 0.92, 0.12 + y * 0.92, 0.05, WOOD).at(-0.2 + x, 0.12 + y, 1, a).line(0, -0.1, 0, 0.1, 0.07, mix(WOOD, WHITE, 0.25))
    f.disc(-0.2, 0.12, 0.08, IRON)
    ground(f, 0.56, WATER)
    f.put(ripple, 0, 0.58, 0.66, 0, WHITE, 0.1)


@icon("geometry", ANCIENT_AGE)
def _(f):
    f.arc(0, 0.12, 0.52, 0.06, CYAN).line(-0.52, 0.12, 0.52, 0.12, 0.04, CYAN).line(0, 0.12, 0.37, 0.49, 0.05, SUN)
    f.line(0, -0.72, -0.34, 0.5, 0.09, BRONZE).line(0, -0.72, 0.3, 0.42, 0.09, BRONZE).disc(0, -0.72, 0.13, BRONZE).polygon([(-0.38, 0.44), (-0.28, 0.46), (-0.38, 0.62)], STEEL)
    f.arc(0, -0.66, 0.6, 0.05, BRONZE, 74, 106).disc(0, 0.12, 0.06, WHITE)


@icon("great_libraries", ANCIENT_AGE)
def _(f):
    f.box(-0.7, -0.56, 0.7, 0.62, WOOD)
    for i, y in enumerate((-0.34, 0.03, 0.4)):
        f.box(-0.6, y - 0.14, 0.6, y + 0.14, INK)
        for k in range(5):
            x = -0.48 + 0.24 * k
            if (i, k) != (1, 3):
                f.disc(x, y + 0.03, 0.11, BONE).arc(x, y + 0.03, 0.055, 0.03, OCHRE)
    f.at(0.36, 0.36, 1, -14).box(-0.3, -0.28, 0.3, 0.28, BONE).line(-0.34, -0.3, 0.34, -0.3, 0.12, MARBLE).line(-0.34, 0.3, 0.34, 0.3, 0.12, MARBLE)
    for y in (-0.12, 0.0, 0.12):
        f.at(0.36, 0.36, 1, -14).line(-0.2, y, 0.2, y, 0.04, DARK)
