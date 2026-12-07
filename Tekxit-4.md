# Tekxit 4 (Official)

Tekxit 4 is a Fabric modpack for Minecraft 1.19.2 that mixes tech machines with exploration and adventure content. <br>
It aims for the same mix of tech and exploration as classic Tekkit and Hexxit, using modern replacements. <br>
Players install the matching version in the Technic Launcher (search for “Tekxit 4 (Official)”). Requires Java 17 (64-bit).

For players coming from classic Tekkit / Hexxit, see [Tekxit-4-for-classic-players.md](Tekxit-4-for-classic-players.md). <br>
Version-specific notes for Minecraft 1.19.2 are in [player-help-1.19.2.md](player-help-1.19.2.md). <br>
Fabric daily-use commands (TPA, groups, spawn-build toggle) are in [player-commands.md#fabric-daily-use-tekxit-4](https://github.com/Hierosoft/nomcproxy/blob/main/player-commands.md#fabric-daily-use-tekxit-4).

## Automation and tech available

Tech Reborn, Create, Applied Energistics 2, Alloy Forgery, Industrial Revolution (indrev), fabric-quarry, ComputerCraft turtles, and chunk loaders. <br>
There is no classic BuildCraft quarry; use the options above instead.

## Mining chart

Y levels are the height coordinate (press F3; the middle number). Sea level is Y=63. Overworld bottom is Y=-64 (bedrock). <br>
Deepslate variants of most ores generate at lower Y levels within their range. Vein sizes and exact density follow the mod or vanilla generation rules. <br>
For vanilla ores (coal, iron, diamond, etc.) see the mining chart in [player-help-1.19.2.md](player-help-1.19.2.md). <br>
Tech Reborn is the main source of extra ores. AE2 and Oh My, Meteors! use meteorites rather than traditional underground ore veins.

### Tech Reborn ores

#### Overworld

| Ore | Present range | Notes |
| --- | --- | --- |
| Galena | Y -39 to 40 | Common mid-depths. |
| Iridium | Y -64 to 0 | Rare; deep only. Needs high-tier pickaxe. |
| Ruby | Y 20 to 120 | Mid to high. |
| Sapphire | Y 20 to 120 | Mid to high. |
| Bauxite | Y -64 to 20 | Deeper. |
| Lead | Y -20 to 40 | Mid-depths. |
| Silver | Y -24 to 60 | Mid-depths. |
| Tin | Y 25 to 80 | Higher mid-depths. |

#### Nether

| Ore | Present range | Notes |
| --- | --- | --- |
| Pyrite | Y 0 to 128 | Throughout Nether. |
| Cinnabar | Y 0 to 128 | Throughout Nether. |
| Sphalerite | Y 0 to 128 | Throughout Nether. |

#### End

| Ore | Present range | Notes |
| --- | --- | --- |
| Tungsten | Layers 10–250 | Throughout End islands. |
| Sheldonite | Layers 10–250 | Throughout End islands. |
| Peridot | Layers 10–250 | Throughout End islands. |
| Sodalite | Layers 10–250 | Throughout End islands. |

Ranges are the full generation windows. Density is typically higher toward the middle of the range for many Tech Reborn ores, but check in-game or the Tech Reborn wiki for exact vein counts.

### Meteorites and special resources

**Applied Energistics 2 (AE2):** No traditional certus quartz ore in 1.19+. Certus comes from meteorites (surface or underground craters of sky stone). <br>
Meteorites contain budding certus blocks, certus clusters/buds, and a chest. Use a Meteorite Compass (charge a compass in a Charger) to locate the nearest. <br>
Budding certus grows clusters like amethyst; flawless budding is renewable but cannot be moved without degrading (use Spatial Storage for flawless).

**Oh My, Meteors!:** Meteors fall from the sky and create impact craters containing Meteoric Rock. <br>
Mining Meteoric Rock (no Silk Touch) drops Meteoric Chunks. These can be processed into raw iron (high yield) or used to craft Meteoric Alloy (for advanced lasers). <br>
Not a fixed Y-level ore; look for impact sites or wait for events. Configurable frequency and sizes. Meteors can be destructive; lasers can defend bases.

Create and Industrial Revolution primarily process materials from vanilla / Tech Reborn rather than adding large numbers of new underground ores.

## Server notes

- Recommended server RAM: **8 GB** for ~5 players with automation (factories, AE2, chunk-loaded mining). Light play can use 6 GB; heavy automation may need 10 GB+.
- Official server pack and Pterodactyl installation steps are in [install-on-target-only/Tekxit-4-Server.md](install-on-target-only/Tekxit-4-Server.md).
- Groups and permissions use LuckPerms (see [install-on-target-only/LuckPerms.md](install-on-target-only/LuckPerms.md)).

Pack site: https://tekxit.lol/ <br>
Public mod list: https://docs.getgrist.com/rBtpTVAH7bTY/Tekxit
