"""The icons of the last three ages: medieval, early modern and modern."""
from icon_kit import *
from icons_early import sword, hammer, temple, bricks, horse, bubbles

MED_AGE, EARLY_AGE, MOD_AGE = (212, 174, 232), (144, 210, 240), (120, 192, 255)
GOLD_INK, VELLUM, SLATE, BRASS, STEEL_DARK, EMERALD = (232, 196, 98), (236, 224, 192), (112, 126, 148), (206, 168, 92), (82, 96, 120), (88, 192, 132)
COAL, PAPER, LENS, STEAM = (62, 68, 82), (242, 236, 220), (150, 224, 252), (220, 232, 248)


# ---------------------------------------------------------------- Medieval Age

@icon("feudal_law", MED_AGE)
def _(f):
    f.put(shield, 0, -0.02, 0.88, 0, mix(MED_AGE, INK, 0.5), GOLD_INK)
    f.put(sword, 0, 0.02, 0.54, 0, STEEL, GOLD_INK)


@icon("crop_rotation", MED_AGE)
def _(f):
    for a, c in ((-90, LEAF), (30, SUN), (150, SOIL)):
        f.arc(0, 0, 0.55, 0.22, c, a - 45, a + 45)
    f.put(wheat, 0, -0.56, 0.26, 0, SUN)
    f.disc(0, 0, 0.14, EMERALD)


@icon("guilds", MED_AGE)
def _(f):
    f.put(hammer, -0.34, 0.06, 0.62, -25, STEEL)
    f.put(cog, 0.34, 0.08, 0.44, 0, BRASS)
    f.line(-0.62, 0.66, 0.62, 0.66, 0.1, GOLD_INK)


@icon("stirrups", MED_AGE)
def _(f):
    # a foot in its stirrup, against the horse's side
    f.polygon(ell(0, -0.62, 0.8, 0.5, 0, 0, pi, 28), (166, 118, 82)).polygon([(-0.4, -0.62), (0.42, -0.62), (0.5, -0.1), (-0.46, -0.1)], RED)
    f.line(0.0, -0.4, 0.0, 0.02, 0.1, (98, 64, 44))
    f.curve([(0.0, 0.0), (-0.34, 0.3), (-0.4, 0.62)], 0.1, STEEL).curve([(0.0, 0.0), (0.34, 0.3), (0.4, 0.62)], 0.1, STEEL).line(-0.46, 0.64, 0.46, 0.64, 0.14, STEEL)
    f.polygon([(-0.2, 0.08), (0.14, 0.08), (0.18, 0.34), (0.58, 0.44), (0.62, 0.57), (-0.24, 0.57)], SLATE).line(-0.18, 0.2, 0.14, 0.2, 0.05, STEEL).line(-0.2, 0.34, 0.18, 0.34, 0.05, STEEL)


@icon("windmill", MED_AGE)
def _(f):
    f.polygon([(-0.24, 0.85), (-0.12, -0.15), (0.12, -0.15), (0.24, 0.85)], VELLUM)
    for turn in (45, 135, 225, 315):
        g = f.at(0, -0.12, 0.75, turn)
        g.box(-0.07, -0.92, 0.07, -0.1, (194, 150, 96)).box(-0.2, -0.86, 0.0, -0.22, PAPER)
    f.disc(0, -0.12, 0.12, BRASS)


@icon("paper_making", MED_AGE)
def _(f):
    f.box(-0.56, -0.72, 0.42, 0.64, mix(PAPER, INK, 0.15))
    f.box(-0.42, -0.58, 0.56, 0.78, PAPER)
    for y in (-0.34, -0.12, 0.1, 0.32, 0.54):
        f.line(-0.28, y, 0.4, y, 0.06, SLATE)


@icon("universities", MED_AGE)
def _(f):
    f.put(book, 0, 0.26, 0.72, 0, MED_AGE, PAPER)
    f.polygon([(-0.62, -0.35), (0, -0.68), (0.62, -0.35), (0, -0.04)], STEEL_DARK)
    f.line(0.56, -0.35, 0.66, 0.05, 0.06, GOLD_INK)


@icon("stone_castles", MED_AGE)
def _(f):
    bricks(f, -0.66, -0.2, 0.66, 0.82, SLATE, 4, 0.4)
    for x in (-0.66, -0.32, 0.02, 0.36):
        f.box(x, -0.45, x + 0.26, -0.18, SLATE)
    f.box(-0.2, 0.28, 0.2, 0.82, NIGHT)
    f.arc(0, 0.28, 0.2, 0.08, STEEL, 180, 360)


@icon("magnetic_compass", MED_AGE)
def _(f):
    f.disc(0, 0, 0.74, NIGHT).ring(0.74, 0.1, BRASS)
    f.polygon([(0, -0.62), (0.16, 0), (-0.16, 0)], RED)
    f.polygon([(0, 0.62), (0.16, 0), (-0.16, 0)], STEEL)
    f.disc(0, 0, 0.1, GOLD_INK)


@icon("double_entry", MED_AGE)
def _(f):
    f.box(-0.68, -0.44, -0.04, 0.68, PAPER).box(0.04, -0.44, 0.68, 0.68, PAPER)
    for y in (-0.22, 0.0, 0.22, 0.44):
        f.line(-0.54, y, -0.16, y, 0.06, EMERALD)
        f.line(0.16, y, 0.54, y, 0.06, RED)
    f.put(coin, 0, -0.58, 0.22, 0, GOLD)


@icon("quarantine_law", MED_AGE)
def _(f):
    f.put(shield, 0, 0.02, 0.84, 0, EMERALD)
    f.put(cross, 0, 0.0, 0.42, 0, WHITE)


@icon("mechanical_clock", MED_AGE)
def _(f):
    f.put(clock, 0, 0, 0.78, 0, PAPER, BRASS, INK)
    f.put(cog, 0.46, 0.48, 0.28, 0, GOLD_INK)


# ---------------------------------------------------------------- Early Modern Age

@icon("printing_press", EARLY_AGE)
def _(f):
    f.box(-0.62, 0.34, 0.62, 0.72, SLATE)
    f.box(-0.48, -0.04, 0.48, 0.34, PAPER)
    f.box(-0.66, -0.58, 0.66, -0.34, BRASS)
    f.line(-0.5, -0.34, -0.5, 0.34, 0.12, STEEL_DARK).line(0.5, -0.34, 0.5, 0.34, 0.12, STEEL_DARK)
    f.line(0, -0.78, 0, -0.06, 0.12, STEEL)
    for y in (0.06, 0.16, 0.26):
        f.line(-0.34, y, 0.34, y, 0.04, INK)


@icon("optics", EARLY_AGE, rim=True)
def _(f):
    f.put(lens, -0.1, 0.04, 0.76, -32, LENS)
    f.line(-0.78, -0.25, -0.2, 0.0, 0.05, GOLD).line(-0.2, 0.0, 0.76, 0.42, 0.05, CYAN)


@icon("gunpowder", EARLY_AGE)
def _(f):
    f.polygon([(-0.78, 0.28), (0.34, -0.32), (0.48, -0.06), (-0.64, 0.54)], STEEL_DARK)
    f.disc(-0.22, 0.42, 0.22, BRASS)
    flame(f.at(0.58, -0.32, 0.55, 40), 0, -0.45, 0.85, 0.34, FIRE, SUN)
    f.disc(0.68, -0.44, 0.12, SUN)


@icon("perspective_art", EARLY_AGE)
def _(f):
    for x in (-0.82, -0.3, 0.3, 0.82):
        f.line(0, -0.58, x, 0.78, 0.05, GOLD_INK)
    for y in (-0.18, 0.12, 0.46, 0.78):
        f.line(-0.82 * (y + 0.58) / 1.36, y, 0.82 * (y + 0.58) / 1.36, y, 0.05, EARLY_AGE)
    f.disc(0, -0.58, 0.1, SUN)


@icon("ocean_caravel", EARLY_AGE)
def _(f):
    ground(f, 0.42, (32, 92, 148))
    f.polygon([(-0.7, 0.02), (-0.4, 0.06), (-0.34, 0.2), (0.42, 0.2), (0.74, 0.02), (0.5, 0.52), (-0.46, 0.52)], (132, 86, 52)).line(-0.4, 0.32, 0.56, 0.32, 0.05, GOLD_INK)
    f.line(-0.32, 0.1, -0.32, -0.5, 0.06, (98, 64, 44)).line(0.12, 0.2, 0.12, -0.74, 0.06, (98, 64, 44))
    f.polygon([(-0.3, -0.52), (-0.3, 0.0), (-0.68, 0.0)], PAPER)
    f.polygon([(-0.14, -0.62), (0.42, -0.62), (0.52, -0.3), (0.42, 0.06), (-0.14, 0.06), (-0.04, -0.28)], PAPER).line(0.16, -0.56, 0.2, 0.0, 0.1, RED).line(-0.02, -0.28, 0.46, -0.28, 0.1, RED)
    f.polygon([(0.12, -0.76), (0.38, -0.7), (0.12, -0.64)], RED).put(ripple, 0, 0.56, 0.68, 0, CYAN).put(ripple, 0, 0.75, 0.42, 0, CYAN, phase=1)


@icon("scientific_method", EARLY_AGE)
def _(f):
    f.put(flask, -0.18, 0.08, 0.74, 0, CYAN)
    bubbles(f, LENS, (0.34, -0.34, 0.1), (0.5, -0.5, 0.08))
    f.put(tick, 0.42, 0.38, 0.34, 0, LEAF)


@icon("star_forts", EARLY_AGE)
def _(f):
    f.put(star, 0, 0, 0.78, 0, SLATE, 8, 0.48)
    f.put(star, 0, 0, 0.48, 0, mix(SLATE, INK, 0.35), 8, 0.48)
    f.disc(0, 0, 0.16, GOLD_INK)


@icon("charter_companies", EARLY_AGE)
def _(f):
    f.put(globe, -0.18, 0.06, 0.68, 0, BLUE)
    f.put(coins, 0.38, 0.34, 0.42, 0, 3, GOLD)
    f.arc(0, 0, 0.78, 0.06, EARLY_AGE, -120, 40)


@icon("banking", EARLY_AGE)
def _(f):
    f.put(temple, 0, 0.1, 0.82, 0, PAPER)
    f.put(coin, 0, -0.02, 0.3, 0, GOLD)


@icon("calculus", EARLY_AGE)
def _(f):
    f.curve([(-0.72, 0.54), (-0.34, -0.46), (0.1, 0.24), (0.48, -0.58), (0.74, -0.3)], 0.09, CYAN)
    f.line(-0.74, 0.6, 0.76, 0.6, 0.06, STEEL).line(-0.68, -0.7, -0.68, 0.66, 0.06, STEEL)
    f.line(-0.18, -0.58, 0.48, -0.58, 0.06, GOLD)


@icon("botany_surveys", EARLY_AGE)
def _(f):
    f.polygon([(-0.62, -0.5), (0.3, -0.66), (0.5, 0.56), (-0.42, 0.72)], VELLUM)
    g = f.at(-0.06, 0.08, 0.52, -10)
    g.curve([(0, 0.95), (0.05, 0.2), (0, -0.5)], 0.09, mix(LEAF, INK, 0.25))
    for y, a in ((0.45, -30), (0.45, 210), (0.0, -35), (0.0, 215)):
        g.put(leaf, 0.02, y, 0.62, a, LEAF)
    for x, y, _a in around(5, 0.24):
        g.disc(x, y - 0.62, 0.17, PINK)
    g.disc(0, -0.62, 0.13, SUN)
    f.put(lens, 0.42, 0.2, 0.34, 0, STEEL, LENS)


@icon("enlightenment", EARLY_AGE)
def _(f):
    for a in range(0, 360, 45):
        g = f.at(0, -0.1, 0.85, a)
        g.line(0, -0.56, 0, -0.84, 0.06, GOLD)
    f.put(bulb, 0, 0.02, 0.68, 0, SUN)


# ---------------------------------------------------------------- Modern Age

@icon("steam_power", MOD_AGE)
def _(f):
    # a locomotive from the side
    f.line(-0.74, 0.62, 0.74, 0.62, 0.06, STEEL)
    f.box(-0.3, -0.08, 0.56, 0.3, STEEL_DARK).disc(0.56, 0.11, 0.19, STEEL_DARK).box(-0.66, -0.36, -0.24, 0.36, RED).box(-0.74, -0.46, -0.16, -0.34, SLATE).box(-0.56, -0.24, -0.34, -0.02, SUN)
    f.polygon([(0.34, -0.06), (0.36, -0.3), (0.3, -0.42), (0.58, -0.42), (0.52, -0.3), (0.54, -0.06)], SLATE).polygon(ell(0.06, -0.08, 0.12, 0.14, 0, pi, TAU, 14), BRASS).polygon([(0.62, 0.3), (0.84, 0.54), (0.5, 0.54), (0.46, 0.3)], RED)
    for x, y, r in ((0.4, -0.58, 0.13), (0.2, -0.68, 0.16), (-0.06, -0.7, 0.13)):
        f.disc(x, y, r, STEAM)
    for x, r in ((-0.44, 0.23), (0.04, 0.17), (0.42, 0.17)):
        f.disc(x, 0.58 - r, r, BRASS).disc(x, 0.58 - r, r * 0.68, INK).disc(x, 0.58 - r, r * 0.3, BRASS)
    f.line(-0.44, 0.4, 0.42, 0.44, 0.06, STEEL)


@icon("germ_theory", MOD_AGE)
def _(f):
    f.disc(-0.18, 0.06, 0.38, EMERALD)
    for a in range(0, 360, 45):
        g = f.at(-0.18, 0.06, 0.55, a)
        g.line(0, -0.6, 0, -0.9, 0.09, LEAF).disc(0, -0.92, 0.08, SUN)
    f.put(lens, 0.28, -0.22, 0.46, 28, LENS)


@icon("factory_system", MOD_AGE, rim=True)
def _(f):
    f.polygon([(-0.82, 0.74), (-0.82, 0.08), (-0.42, -0.18), (-0.42, 0.08), (0, -0.18), (0, 0.08), (0.38, 0.08), (0.38, 0.74)], SLATE)
    f.box(0.46, -0.58, 0.74, 0.74, STEEL_DARK)
    f.put(cloud, 0.5, -0.66, 0.34, 0, STEAM)
    for x in (-0.64, -0.24, 0.14):
        f.box(x, 0.28, x + 0.18, 0.52, SUN)


@icon("railways", MOD_AGE)
def _(f):
    ground(f, -0.12, (52, 92, 72))
    f.polygon([(-0.66, -0.12), (-0.4, -0.46), (-0.2, -0.24), (0.1, -0.6), (0.62, -0.12)], SLATE).polygon([(0.1, -0.6), (0.0, -0.48), (0.1, -0.42), (0.23, -0.48)], WHITE)
    for t in (0.06, 0.2, 0.38, 0.6, 0.86):
        w = 0.09 + 0.5 * t
        f.line(-w, -0.1 + 0.84 * t, w, -0.1 + 0.84 * t, 0.05 + 0.06 * t, SOIL)
    for s in (-1, 1):
        f.polygon([(s * 0.03, -0.12), (s * 0.055, -0.12), (s * 0.46, 0.76), (s * 0.34, 0.8)], STEEL)


@icon("vaccines", MOD_AGE)
def _(f):
    g = f.at(0, 0, 0.88, -42)
    g.box(-0.14, -0.45, 0.14, 0.4, LENS).box(-0.1, -0.1, 0.1, 0.36, CYAN)
    g.line(0, 0.4, 0, 0.88, 0.06, STEEL).line(-0.26, -0.45, 0.26, -0.45, 0.08, STEEL)
    g.line(0, -0.45, 0, -0.78, 0.08, STEEL).line(-0.18, -0.78, 0.18, -0.78, 0.08, BRASS)


@icon("steel_making", MOD_AGE)
def _(f):
    # the converter, tipped to pour
    f.glow(-0.42, -0.3, 0.6, FIRE, 1.4, 0.8)
    g = f.at(0.12, -0.1, 0.72, -52)
    g.polygon([(-0.26, -0.86), (0.26, -0.86), (0.6, -0.3), (0.6, 0.45), (0.36, 0.72), (-0.36, 0.72), (-0.6, 0.45), (-0.6, -0.3)], STEEL_DARK).line(-0.6, 0.02, 0.6, 0.02, 0.12, STEEL).oval(0, -0.86, 0.26, 0.08, SUN).disc(0, 0.02, 0.15, BRASS)
    f.curve([(-0.4, -0.48), (-0.54, -0.3), (-0.54, 0.34)], 0.13, SUN)
    f.polygon([(-0.76, 0.3), (-0.3, 0.3), (-0.36, 0.64), (-0.7, 0.64)], SLATE).oval(-0.53, 0.3, 0.23, 0.06, FIRE)
    f.box(0.02, 0.5, 0.6, 0.58, STEEL).box(0.26, 0.58, 0.36, 0.7, STEEL)
    for x, y in ((-0.72, -0.44), (-0.6, -0.62), (-0.34, -0.7), (-0.76, -0.16)):
        f.disc(x, y, 0.04, SUN)


@icon("telegraph", MOD_AGE)
def _(f):
    for x, y, s in ((-0.46, 0.08, 1.0), (0.42, -0.02, 0.72)):
        g = f.at(x, y, s)
        g.line(0, -0.62, 0, 0.66, 0.1, (150, 104, 68)).line(-0.24, -0.48, 0.24, -0.48, 0.09, (150, 104, 68)).line(-0.18, -0.24, 0.18, -0.24, 0.08, (150, 104, 68))
        for dx, dy in ((-0.2, -0.58), (0.2, -0.58), (-0.14, -0.33), (0.14, -0.33)):
            g.disc(dx, dy, 0.055, LENS)
    for a, b in (((-0.26, -0.5), (0.28, -0.44)), ((-0.32, -0.25), (0.32, -0.26))):
        cable(f, *a, *b, 0.1, 0.035, STEEL)
    cable(f, 0.56, -0.44, 0.84, -0.4, 0.03, 0.03, STEEL)
    cable(f, -0.84, -0.36, -0.66, -0.5, 0.03, 0.03, STEEL)
    for x, w in ((-0.2, 0.05), (0.0, 0.2), (0.3, 0.05), (0.46, 0.05)):
        f.line(x, 0.5, x + w, 0.5, 0.09, SUN)


@icon("electricity", MOD_AGE)
def _(f):
    f.disc(0, 0, 0.72, mix(MOD_AGE, INK, 0.6))
    f.put(bolt, 0, 0.02, 0.78, 0, SUN)
    f.ring(0.76, 0.07, CYAN)


@icon("mass_press", MOD_AGE)
def _(f):
    g = f.at(0, 0, 0.84, -6)
    g.box(-0.62, -0.68, 0.7, 0.78, mix(PAPER, INK, 0.35)).box(-0.7, -0.76, 0.62, 0.7, PAPER)
    g.line(-0.56, -0.56, 0.48, -0.56, 0.16, INK).line(-0.56, -0.36, 0.48, -0.36, 0.03, INK)
    g.box(-0.6, -0.24, -0.04, 0.22, SLATE).disc(-0.32, -0.08, 0.1, PAPER).polygon(ell(-0.32, 0.22, 0.2, 0.2, 0, pi, TAU, 14), PAPER)
    for y in (-0.2, -0.04, 0.12):
        g.line(0.1, y, 0.5, y, 0.06, INK)
    for y in (0.36, 0.52):
        g.line(-0.56, y, 0.5, y, 0.06, INK)


@icon("aviation", MOD_AGE)
def _(f):
    # a biplane, climbing
    f.put(cloud, -0.46, 0.5, 0.26, 0, STEAM).put(cloud, 0.5, 0.36, 0.18, 0, STEAM)
    g = f.at(0.02, -0.06, 0.82, -16)
    g.polygon([(-0.86, -0.06), (-0.8, 0.06), (0.3, 0.2), (0.62, 0.12), (0.66, -0.1), (0.3, -0.18), (0.0, -0.14), (-0.1, -0.02)], RED).polygon([(-0.88, -0.04), (-0.98, -0.36), (-0.78, -0.34), (-0.62, 0.0)], PAPER)
    g.line(-0.12, -0.46, 0.52, -0.46, 0.12, PAPER).line(-0.12, 0.22, 0.52, 0.22, 0.12, PAPER)
    for x in (0.0, 0.4):
        g.line(x, -0.42, x, 0.2, 0.045, BRASS)
    g.disc(0.1, -0.2, 0.1, SOIL).disc(0.7, 0.01, 0.08, BRASS).oval(0.76, 0.01, 0.045, 0.4, STEEL).line(0.3, 0.24, 0.34, 0.42, 0.05, STEEL).disc(0.34, 0.46, 0.1, SLATE)


@icon("global_treaties", MOD_AGE)
def _(f):
    f.put(globe, 0, -0.12, 0.5, 0, BLUE)
    for s in (-1, 1):
        f.curve([(s * 0.74 * cos(t), -0.1 + 0.74 * sin(t)) for t in spread(-0.35, 1.35, 16)], 0.05, GOLD)
        for t in (-0.25, 0.15, 0.55, 0.95):
            f.at(s * 0.74 * cos(t), -0.1 + 0.74 * sin(t), 1).put(leaf, 0, 0, 0.26, -90 + s * (40 + 50 * t), EMERALD).put(leaf, 0, 0, 0.24, -90 - s * (50 - 50 * t), EMERALD)
    f.disc(0, 0.62, 0.1, RED)


@icon("rocketry", MOD_AGE)
def _(f):
    f.put(rocket, 0, 0.02, 0.84, 34, PAPER, RED, True)
    f.put(star, 0.58, -0.52, 0.2, 0, SUN)
