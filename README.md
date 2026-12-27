# SolarSim: Groundwork

An official add-on for SolarSim Civ, by Not a Glitch Studios. Get it in the game under **Mods**, or from [mods.solarsim.fun](https://mods.solarsim.fun). Requires game `0.8.8c8.7-snapshot8` or later.

Begin with one tribe on your own homeworld, place settlements and buildings on the planet's map, and lead your people through eight ages of history before launching into the Planetary Age and the usual space game.

## Ages

| Age | Calendar | Highlights |
|---|---|---|
| Stone | 50,000 BCE – 6,000 BCE | Fire, tools, cave paintings, herding and first farms |
| Copper | 6,000 BCE – 3,300 BCE | Pottery, weaving, irrigation, copper smelting and barter |
| Bronze | 3,300 BCE – 1,200 BCE | Writing, cities, code of laws and rival countries |
| Iron | 1,200 BCE – 500 BCE | Iron ploughs, coinage, paved roads, shields and moving borders |
| Ancient | 500 BCE – 500 CE | Four pyramid types, ancient wonders, philosophy, legions and libraries |
| Medieval | 500 CE – 1450 | Craft guilds, universities, castles, plague hospitals and trade |
| Early Modern | 1450 – 1760 | Printing press, ocean voyages, banking, scientific method and enlightenment |
| Modern | 1760 – 1960 | Steam, steel, railways, revolutions, global treaties, aviation and rocketry |

When you reach the Planetary Age, the usual game starts on day 0. Your settlements, pyramid and wonders stay on the planet, and your choices and wonders carry over as a title and modest bonuses (capped at 10% each).

## Details

- **Other tribes.** Three tribes live nearby and show on the map once you meet them, like native peoples on other worlds. Trade and ally with them, share your ages when they ask, and learn from them: a technology they show you costs less.
- **Multiplayer before space.** In co-op everyone leads one people together; in Versus each player leads their own and reaches space when it is ready. A dedicated server with this mod begins in the Stone Age; set `galaxy.scenario` to `none` to begin in space.
- **Species-aware names.** Aquatic, ocean-dwelling, robotic and rock-dwelling peoples get fitting terms (for example *Kelp Fields* and *Reef camp* instead of *Fields* and *Camp*).
- **92 procedural icons.** Every technology has its own vector icon generated from math in `tools/generate_assets.py` (with `icon_kit.py`, `icons_early.py` and `icons_late.py`).
- **Custom timeline atlas.** The technology tree shifts from cave wall, clay, bronze, iron and papyrus to manuscript, engraving and blueprint.
- **Data and math only.** Runs on Android, desktop, Apple devices, Xbox, PS Vita and Wii with no Java mod code required.

## Building

Requires Java 17 or later:

    gradlew.bat test buildMod

To pack the clean optional source zip (offered separately from the `.ssmod`, and never downloaded in game):

    gradlew.bat sourceZip

To regenerate technology icons and `icon.png` (requires Python with Pillow):

    python tools/generate_assets.py

## License

[Apache License 2.0](LICENSE). You may read, change and reuse this add-on, including in your own mods.
