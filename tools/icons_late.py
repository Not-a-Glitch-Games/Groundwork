"""The icons of the last three ages: medieval, early modern and modern."""
from icon_kit import *
from icons_early import sword, hammer, column, temple, bricks, boat, horse, ear, bubbles, zigzag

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
    f.put(horse, -0.08, 0.06, 0.72, 0, (166, 118, 82))
    f.arc(0.28, 0.28, 0.28, 0.1, STEEL, 0, 180)
    f.line(0.28, -0.25, 0.28, 0.02, 0.08, STEEL)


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


@icon("ocean_caravel", EARLY_AGE, rim=True)
def _(f):
    f.put(boat, 0, 0.1, 0.86, 0, (132, 86, 52), PAPER, RED)
    f.put(waves, 0, 0.72, 0.78, 0, BLUE)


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
    f.put(leaf, -0.26, 0.1, 0.56, -24, LEAF)
    f.put(sprout, 0.32, 0.2, 0.44, 0, EMERALD)
    f.put(lens, 0.14, -0.22, 0.36, 20, LENS)


@icon("enlightenment", EARLY_AGE)
def _(f):
    for a in range(0, 360, 45):
        g = f.at(0, -0.1, 0.85, a)
        g.line(0, -0.56, 0, -0.84, 0.06, GOLD)
    f.put(bulb, 0, 0.02, 0.68, 0, SUN)


# ---------------------------------------------------------------- Modern Age

@icon("steam_power", MOD_AGE, rim=True)
def _(f):
    f.box(-0.72, 0.05, 0.42, 0.66, SLATE).box(0.08, -0.62, 0.34, 0.1, STEEL_DARK)
    f.disc(-0.46, 0.68, 0.18, BRASS).disc(0.18, 0.68, 0.18, BRASS)
    f.put(cloud, 0.28, -0.56, 0.42, 0, STEAM)
    f.put(cog, -0.18, 0.34, 0.26, 0, BRASS)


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
    f.line(-0.78, 0.72, -0.18, -0.68, 0.1, STEEL).line(0.78, 0.72, 0.18, -0.68, 0.1, STEEL)
    for t in spread(0.08, 0.92, 6):
        w = 0.22 + 0.56 * t
        y = -0.62 + 1.28 * t
        f.line(-w, y, w, y, 0.065, SOIL)
    f.put(dart, 0, -0.2, 0.42, 0, MOD_AGE)


@icon("vaccines", MOD_AGE)
def _(f):
    g = f.at(0, 0, 0.88, -42)
    g.box(-0.14, -0.45, 0.14, 0.4, LENS).box(-0.1, -0.1, 0.1, 0.36, CYAN)
    g.line(0, 0.4, 0, 0.88, 0.06, STEEL).line(-0.26, -0.45, 0.26, -0.45, 0.08, STEEL)
    g.line(0, -0.45, 0, -0.78, 0.08, STEEL).line(-0.18, -0.78, 0.18, -0.78, 0.08, BRASS)


@icon("steel_making", MOD_AGE)
def _(f):
    f.polygon([(-0.76, -0.42), (0.76, -0.42), (0.52, -0.2), (-0.52, -0.2)], STEEL)
    f.box(-0.22, -0.2, 0.22, 0.48, mix(STEEL, INK, 0.25))
    f.polygon([(-0.76, 0.48), (0.76, 0.48), (0.52, 0.7), (-0.52, 0.7)], STEEL)
    f.disc(0, 0.02, 0.2, FIRE)


@icon("telegraph", MOD_AGE)
def _(f):
    f.line(-0.62, -0.58, -0.62, 0.78, 0.1, BRASS).line(0.62, -0.58, 0.62, 0.78, 0.1, BRASS)
    f.line(-0.76, -0.42, -0.48, -0.42, 0.08, BRASS).line(0.48, -0.42, 0.76, -0.42, 0.08, BRASS)
    zigzag(f, -0.62, 0.62, -0.2, 0.14, 4, 0.06, CYAN)
    f.put(bolt, 0, 0.36, 0.38, 0, SUN)


@icon("electricity", MOD_AGE)
def _(f):
    f.disc(0, 0, 0.72, mix(MOD_AGE, INK, 0.6))
    f.put(bolt, 0, 0.02, 0.78, 0, SUN)
    f.ring(0.76, 0.07, CYAN)


@icon("mass_press", MOD_AGE)
def _(f):
    f.box(-0.7, -0.68, 0.7, 0.7, PAPER)
    f.box(-0.56, -0.52, 0.56, -0.26, MOD_AGE)
    f.box(-0.56, -0.12, 0.0, 0.28, SLATE)
    for y in (-0.08, 0.08, 0.24, 0.44, 0.58):
        x0 = 0.12 if y < 0.35 else -0.56
        f.line(x0, y, 0.56, y, 0.06, INK)


@icon("aviation", MOD_AGE)
def _(f):
    f.polygon([(-0.9, -0.06), (0.9, -0.06), (0.72, 0.12), (-0.72, 0.12)], PAPER)
    f.polygon([(-0.14, -0.66), (0.14, -0.66), (0.18, 0.64), (0, 0.78), (-0.18, 0.64)], STEEL)
    f.polygon([(-0.38, 0.46), (0.38, 0.46), (0.28, 0.62), (-0.28, 0.62)], MOD_AGE)


@icon("global_treaties", MOD_AGE, rim=True)
def _(f):
    f.put(globe, 0, -0.08, 0.58, 0, BLUE)
    f.arc(0, -0.06, 0.74, 0.08, GOLD, 20, 160)
    f.put(leaf, -0.56, 0.38, 0.3, -45, EMERALD)
    f.put(leaf, 0.56, 0.38, 0.3, 45, EMERALD, flip=True)


@icon("rocketry", MOD_AGE)
def _(f):
    f.put(rocket, 0, 0.02, 0.84, 34, PAPER, RED, True)
    f.put(star, 0.58, -0.52, 0.2, 0, SUN)
