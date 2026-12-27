"""Computes every picture of SolarSim: Groundwork. Nothing here is drawn by hand.

    python tools/generate_assets.py               writes the icons as shapes, and icon.png (needs Pillow)
    python tools/generate_assets.py sheet.png     also draws all icons on one page, to look at
"""
import sys

sys.dont_write_bytecode = True

import json
from pathlib import Path

import icon_kit
import icons_early
import icons_late

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src/main/resources/data"
MOD = "dawn_of_ages"


def main():
    techs = {p.stem for p in (DATA / "techs").glob("*.json")}
    drawn = set(icon_kit.ICONS)
    if techs != drawn:
        raise SystemExit("No icon for %s; no technology for %s" % (sorted(techs - drawn), sorted(drawn - techs)))
    file = DATA / "visuals/icons.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(icon_kit.as_json(MOD), encoding="utf-8", newline="\n")
    json.loads(file.read_text(encoding="utf-8"))
    print("%d icons, %d KB, at most %d shapes in one" % (len(drawn), file.stat().st_size // 1024, max(len(f.shapes) for f in icon_kit.ICONS.values())))
    icon_kit.picture(icon_kit.ICONS["monumental_masonry"], 256).save(ROOT / "icon.png")
    if len(sys.argv) > 1:
        icon_kit.sheet(sys.argv[1], list(icon_kit.ICONS))


if __name__ == "__main__":
    main()
