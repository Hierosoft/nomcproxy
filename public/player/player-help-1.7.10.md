# Player help: Minecraft 1.7.10

Short notes on unique aspects of Minecraft 1.7.10 that affect everyday play. <br>
This is a version-specific supplement to the main [Player help](player-help.md). <br>
For full details follow the wiki links. This page is not a complete guide.

Many core mechanics (build height, basic mining depths for classic ores, fences and gates, XP sources after the 1.3 additions) remain close to earlier versions. <br>
See [Player help: Minecraft 1.2.5 and Tekkit Classic](player-help-1.2.5.md) and [Player help: Minecraft 1.5.2, Hexxit, and Blightfall](player-help-1.5.2.md) for overlapping sections. The notes below cover what stands out in 1.7.10.

The nether brick fence recipe is still the 1.2.5 one (six nether brick items). There is no nether brick wall yet.

## World generation (“The Update that Changed the World”)

1.7.2 (with 1.7.10 as the final patch in the series) overhauled terrain and biomes. <br>
Oceans are smaller and more fragmented than in earlier versions. Terrain uses a new generator that produces more varied heights, including extreme hills and plateaus. <br>
Amplified world type uses the full height range for dramatic mountains.

New or expanded biomes include Mesa (layered colored clay / red sand), Savanna (acacia trees), Roofed Forest (dark oak), Mega Taiga (podzol, 2x2 spruce), and many variants (hills, plateaus, M variants that are rarer and more mountainous). <br>
New trees and woods: acacia, dark oak. Red sand and hardened clay appear naturally. <br>
Stained glass and new flowers were added.

See [The Update that Changed the World – Minecraft Wiki](https://minecraft.wiki/w/The_Update_that_Changed_the_World).

## Mining and ores

Ore distribution is essentially the classic pattern (still used in many long-running modpacks on this version):

| Ore | Best Y range (approx.) | Notes |
|-----|------------------------|-------|
| Diamond | 1–16 | Most common near Y=12. Vein size ~8. |
| Redstone | 1–16 | Same general band as diamond. |
| Gold | 1–32 | Even distribution in this range. |
| Iron | 1–64 | More common higher up. |
| Coal | 1–128 | Abundant at almost any depth. |
| Lapis | ~16 (centered) | More common near Y=16, can appear lower. |
| Emerald | 4–32 (hills only) | Only in Extreme Hills biomes; single-block placements. |

Lava lakes become common below ~Y=10. <br>
Always check the F3 debug screen for your exact Y coordinate.

Nether Quartz generates in the Nether (roughly Y=10–108). <br>
Ore generation details for this version are documented in older modding references; the modern wiki ore page reflects later changes (1.17+ height and deepslate).

## Other notable systems

- Horses can be tamed, bred, and ridden (from the prior Horse Update; still relevant).
- Fishing was updated earlier; rewards and junk tables differ from modern versions.
- No shields, no off-hand, no attack cooldown (combat is click-based).
- Custom Nether portal sizes up to 23×23.
- Amplified and customized world types available.

Full changelog: [Java Edition 1.7.2 – Minecraft Wiki](https://minecraft.wiki/w/Java_Edition_1.7.2) (and subsequent 1.7.x patches).

## Tekkit Legends

Tekkit Legends is a Minecraft 1.7.10 modpack from Technic that continues the Tekkit theme. <br>
It keeps the spirit of Tekkit Classic (tech + EMC-style progression) using versions of the core mods available for 1.7.10.

### Changes / removals / additions vs Tekkit Classic

| Classic Tekkit (1.2.5) | Tekkit Legends (1.7.10) | Notes |
|------------------------|-------------------------|-------|
| IndustrialCraft 2 | IndustrialCraft Classic / updated IC2 | Core ore processing and EU power remain. |
| Equivalent Exchange 2 | ProjectE | EMC transmutation is present; more items have values in some setups, but exact Classic behavior is not identical. |
| RedPower 2 | BluePower | Logic, frames, and wiring equivalents. |
| BuildCraft | BuildCraft | Quarries, pipes, and MJ still available. |
| ComputerCraft | ComputerCraft (plus Computronics / Edu variants) | Turtles and computers remain. |
| Railcraft | Railcraft | Updated. |
| Forestry | Forestry + Gendustry | Added (not in original Classic). |
| — | Logistics Pipes, Big Reactors, Engineer's Toolbox, Modular Powersuits, Solar Flux, etc. | Extra tech options. |
| Bukkit plugins (Towny, Essentials, etc.) | Not part of the pack | Pure Forge modpack. |

Notable differences:
- Runs on the newer 1.7.10 world generator and biomes.
- Generally less buggy than the frozen Classic stack; requires 64-bit Java.
- Some Classic items or EMC values may be missing or rebalanced.
- No classic Bukkit plugins; protection and commands depend on what the server adds.

Pack page: [Tekkit Legends – Technic Platform](https://www.technicpack.net/modpack/tekkit-legends.735902).

For server-specific commands (homes, locks, Towny, etc.) see [Player commands (non-OP)](https://github.com/Hierosoft/nomcproxy/blob/main/player-commands.md).

## Screenshots

Press **F2** to take a screenshot (same as vanilla). Press **F1** first to hide the HUD if desired. <br>
The chat confirms with “Saved screenshot as …”.

Files go in the Technic pack directory for Tekkit Legends (or the vanilla `.minecraft` folder if playing pure 1.7.10).

This differs from modern vanilla Minecraft paths.
