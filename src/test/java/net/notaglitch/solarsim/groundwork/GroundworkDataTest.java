package net.notaglitch.solarsim.groundwork;

import static org.junit.Assert.*;

import java.nio.file.*;
import java.util.*;
import java.util.regex.*;
import net.notaglitch.solarsim.api.ModId;
import net.notaglitch.solarsim.api.asset.VisualDef;
import net.notaglitch.solarsim.api.registry.*;
import org.junit.Test;

/** Validates all SolarSim: Groundwork data files, references, icons, ages, and legacy caps. */
public class GroundworkDataTest {
    private static final String MOD = "groundwork";
    private static final Path DATA = Path.of("src/main/resources/data");

    private static List<Path> files(String folder) throws Exception {
        Path dir = DATA.resolve(folder);
        if (!Files.isDirectory(dir)) return List.of();
        try (var all = Files.walk(dir)) {
            return all.filter(p -> p.toString().endsWith(".json")).sorted().toList();
        }
    }

    @Test public void allAgesTechsBuildingsChoicesEventsQuestsAtlasAndModesLoad() throws Exception {
        List<Path> ages = files("ages");
        assertEquals("expected 8 historical ages", 8, ages.size());
        Set<ModId> ageIds = new HashSet<>();
        for (Path p : ages) ageIds.add(RegistryJsonLoader.parseAge(Files.readString(p), MOD).id());

        List<Path> techs = files("techs");
        assertTrue("expected at least 90 techs, found " + techs.size(), techs.size() >= 90);
        Set<ModId> techIds = new HashSet<>();
        for (Path p : techs) {
            TechDef t = RegistryJsonLoader.parseTech(Files.readString(p), MOD);
            assertTrue("duplicate tech " + t.id(), techIds.add(t.id()));
            assertNotNull("tech missing age: " + t.id(), t.age());
            assertTrue("unknown age for " + t.id() + ": " + t.age(), ageIds.contains(t.age()));
        }
        for (Path p : techs) {
            TechDef t = RegistryJsonLoader.parseTech(Files.readString(p), MOD);
            for (ModId pre : t.prerequisites()) {
                assertTrue("missing prereq " + pre + " on " + t.id(), techIds.contains(pre));
            }
        }

        List<Path> buildings = files("buildings");
        assertTrue("expected at least 55 buildings, found " + buildings.size(), buildings.size() >= 55);
        for (Path p : buildings) {
            String json = Files.readString(p);
            Matcher req = Pattern.compile("\"requiredTech\"\\s*:\\s*\"([^\"]+)\"").matcher(json);
            if (req.find()) {
                assertTrue("missing requiredTech " + req.group(1) + " in " + p, techIds.contains(ModId.of(req.group(1))));
            }
            Matcher leg = Pattern.compile("\"([A-Z_]+)\"\\s*:\\s*([0-9.]+)").matcher(json);
            while (leg.find()) {
                double v = Double.parseDouble(leg.group(2));
                assertTrue("legacy bonus out of 0.9..1.1 in " + p + ": " + leg.group(1) + "=" + v, v >= 0.9 && v <= 1.1);
            }
        }

        List<Path> choices = files("choices");
        assertTrue("expected at least 15 choices, found " + choices.size(), choices.size() >= 15);
        for (Path p : choices) {
            ChoiceDef c = RegistryJsonLoader.parseChoice(Files.readString(p), MOD);
            assertNotNull("choice missing age: " + c.id(), c.age());
            assertTrue("unknown age on choice " + c.id(), ageIds.contains(c.age()));
            if (c.lastAge() != null) assertTrue("unknown lastAge on choice " + c.id(), ageIds.contains(c.lastAge()));
            if (c.requires() != null) assertTrue("missing requires tech on choice " + c.id(), techIds.contains(c.requires()));
            for (var e : c.legacy().entrySet()) {
                double v = e.getValue();
                assertTrue("choice legacy bonus out of 0.9..1.1 on " + c.id() + ": " + v, v >= 0.9 && v <= 1.1);
            }
        }

        for (Path p : files("events")) RegistryJsonLoader.parseRandomEvent(Files.readString(p), MOD);
        for (Path p : files("quests")) RegistryJsonLoader.parseQuest(Files.readString(p), MOD);
        assertFalse("expected atlas", files("atlas").isEmpty());
        for (Path p : files("atlas")) {
            AtlasDef a = RegistryJsonLoader.parseAtlas(Files.readString(p), MOD);
            assertEquals("atlas should cover all 8 ages", 8, a.parts().size());
        }
        assertFalse("expected game mode", files("gamemodes").isEmpty());
        for (Path p : files("gamemodes")) {
            GameModeDef m = RegistryJsonLoader.parseGameMode(Files.readString(p), MOD);
            assertNotNull("mode missing home rules: " + m.id(), m.home());
            assertEquals("mode should list all 8 ages", 8, m.home().ages().size());
            for (ModId a : m.home().ages()) assertTrue("unknown age in mode: " + a, ageIds.contains(a));
        }

        // Every technology must have a matching vector icon in visuals/icons.json
        Set<ModId> iconTargets = new HashSet<>();
        for (Path p : files("visuals")) {
            for (VisualDef v : VisualDef.parse(Files.readString(p), MOD)) {
                iconTargets.add(v.target());
            }
        }
        for (ModId t : techIds) {
            assertTrue("missing icon for tech " + t, iconTargets.contains(t));
        }
    }
}
