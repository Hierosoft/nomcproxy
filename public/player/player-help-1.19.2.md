# Player help: Minecraft 1.19.2

Short notes on unique aspects of Minecraft 1.19.2 that affect everyday play. <br>
This is a version-specific supplement to the main [Player help](player-help.md). <br>
For full details follow the wiki links. This page is not a complete guide.

1.19.2 is used by Tekxit 4. It includes the Caves & Cliffs height changes, the Nether Update, the Wild Update, and modern combat. <br>
Many systems differ sharply from 1.2.5 / 1.5.2. Refer to earlier documents for classic behavior, then note the changes below.

## World generation and height

The world height is much larger: Y = −64 to Y = 320 (build limit 320). <br>
Deepslate generates in the lower levels. New underground biomes include the Deep Dark (sculk, ancient cities, the Warden). <br>
Surface biomes were reworked for more variety. Mangrove Swamps, frogs, and related blocks were added in the Wild Update. <br>
The Nether has the 1.16 biomes and generation. The End has outer islands, end cities, and chorus plants (from 1.9).

Ore distribution is completely different from classic versions (copper, deepslate variants, new ranges tied to the taller world). <br>
See the mining chart below, or [Ore – Minecraft Wiki](https://minecraft.wiki/w/Ore) for full generation details (applies to 1.19). Classic ranges are in [Player help: Minecraft 1.2.5 and Tekkit Classic](player-help-1.2.5.md).

## Mining chart (vanilla ores)

Y levels are the height coordinate (press F3; the middle number). Sea level is Y=63. Overworld bottom is Y=-64 (bedrock). <br>
Deepslate variants of most ores generate at lower Y levels within their range. Vein sizes and exact density follow vanilla generation rules. <br>
For mod-added ores (Tech Reborn, etc.) see [Tekxit 4](Tekxit-4.md).

### Overworld

| Ore | Present range | Common / Best Y | Notes / Biomes |
| --- | --- | --- | --- |
| Coal | Y 0 to 320 | ~Y 96 (also higher peaks in mountains) | Very common near surface and in hills. Some air-exposed veins are removed. |
| Copper | Y -16 to 112 | ~Y 48 | Larger veins in Dripstone Caves. |
| Iron | Y -64 to 320 | Y 16 (underground); Y 232 (mountains) | Two main peaks. Large veins high in mountains. Also small uniform scatter low. |
| Gold | Y -64 to 32 | ~Y -16 | Extra uniform generation Y 32–256 in Badlands biomes only. |
| Lapis Lazuli | Y -64 to 64 | ~Y 0 | Some batches avoid air exposure (better to mine than cave). |
| Redstone | Y -64 to 15 | ~Y -59 | Denser toward the bottom. Shares levels with diamond. |
| Diamond | Y -64 to 16 | ~Y -59 | Denser toward the bottom. Extra uniform batch lower levels. Avoid bedrock. |
| Emerald | Y -16 to 320 | Higher is better (peak ~Y 232) | Mountain biomes only (Meadow, Grove, Jagged Peaks, etc.). Rare. |

### Nether

Nether Gold and Nether Quartz generate Y ~10–117 (common throughout). <br>
Ancient Debris (for netherite) generates Y 8–119, most common ~Y 15–16 (needs diamond pickaxe; rare).

## Fences and walls

In 1.14 (18w43a) the nether brick fence recipe changed so it would not clash with the new nether brick wall. <br>
The old six-item pattern from [Player help: Minecraft 1.2.5 and Tekkit Classic](player-help-1.2.5.md) is gone. The wall uses the old shape, but with nether brick blocks.

### Nether brick fence
Four nether brick blocks and two nether brick items. Makes 6. <br>
See [Nether Brick Fence – Minecraft Wiki](https://minecraft.wiki/w/Nether_Brick_Fence).

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
  </tr>
</table>

### Nether brick wall
Six nether brick blocks. Makes 6. <br>
See [Nether Brick Wall – Minecraft Wiki](https://minecraft.wiki/w/Nether_Brick_Wall).

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether">📦</span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-nether">📦</span> Nether Brick Block · <span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span> Nether Brick

## Combat

Modern combat (since 1.9): attack cooldown based on weapon attack speed. Spam-clicking deals reduced damage. <br>
Off-hand slot. Shields block. Swords have sweep attacks. Axes are stronger vs shields. <br>
This is very different from the click-based combat in 1.8.9 and earlier. See [Player help: Minecraft 1.8.9](player-help-1.8.9.md) for the old system.

## Other notable systems

- Off-hand, dual-wielding, totems of undying.
- Elytra (gliding).
- Many new blocks, items, and mobs (goats, axolotls, allays, wardens, etc.).
- Recipe book and advancements.
- Performance and technical changes (data packs, etc.).

Full changelogs: [Java Edition 1.16](https://minecraft.wiki/w/Java_Edition_1.16), [1.17](https://minecraft.wiki/w/Java_Edition_1.17), [1.18](https://minecraft.wiki/w/Java_Edition_1.18), [1.19](https://minecraft.wiki/w/Java_Edition_1.19).

## Tekxit 4

Tekxit 4 is a Fabric modpack on 1.19.2 that mixes tech and adventure. <br>
See also [Tekxit 4](Tekxit-4.md) and [Tekxit 4 for Classic Tekkit / Hexxit Players](Tekxit-4-for-classic-players.md).

### Additions / changes / removals vs Tekkit Classic

Tekkit Classic is 1.2.5 with IC2, BuildCraft, EE2, RedPower, etc. (see [Player help: Minecraft 1.2.5 and Tekkit Classic](player-help-1.2.5.md)). <br>
Tekxit 4 replaces almost everything with modern equivalents on a much newer vanilla base.

| Classic Tekkit | Tekxit 4 | Notes |
|----------------|----------|-------|
| IndustrialCraft 2 (EU, macerators, reactors) | Tech Reborn | Closest spiritual successor. Machines, power, processing. |
| BuildCraft (quarries, pipes, MJ) | Create + Tech Reborn + fabric-quarry | No classic quarry. Visible Create factories or modern mining options. |
| Equivalent Exchange 2 | Item Alchemy (ProjectE-style) | EMC-style transmutation present but not identical. |
| RedPower 2 | Mostly absent | Use vanilla redstone + Create kinetics. |
| ComputerCraft | ComputerCraft / CC:Tweaked | Still available. |
| NEI | EMI | Press R or U. |
| Bukkit plugins (Towny, Essentials, …) | Not present | Pure Fabric. Permissions via LuckPerms. |

World generation, height, combat, and recipes are the modern 1.19.2 versions (see sections above and earlier help files).

### Additions / changes / removals vs Hexxit

Hexxit is a 1.5.2 adventure/RPG pack (see [Player help: Minecraft 1.5.2, Hexxit, and Blightfall](player-help-1.5.2.md)). <br>
Tekxit 4 keeps the exploration spirit with many new dimensions and bosses while adding tech.

| Hexxit (1.5.2) | Tekxit 4 | Notes |
|----------------|----------|-------|
| Extra biomes, structures, enhanced mobs | Multiple new dimensions (MineCells, Bumblezone, Better End/Nether, …), Bosses of Mass Destruction, elemental creepers | Adventure content updated for 1.19.2. |
| Twilight Forest and other dimensions | Various structure and dungeon mods + dimensions | Similar exploration focus. |
| Custom gear sets | Origins (including custom Chikken), various equipment mods | Different systems. |
| Classic mining and worldgen | Modern Caves & Cliffs worldgen + new ores | See height and ore notes above. |
| No major tech focus | Tech Reborn, Create, AE2, etc. | Tech side is new relative to Hexxit. |

Both emphasize exploration over pure tech, but Tekxit 4 is on modern vanilla with Fabric mods instead of the 1.5.2 Forge stack.

Pack site: https://tekxit.lol/ <br>
Public mod list: https://docs.getgrist.com/rBtpTVAH7bTY/Tekxit

For server-specific commands see [Player commands (non-OP)](https://github.com/Hierosoft/nomcproxy/blob/main/player-commands.md).

## Screenshots

Press **F2** to take a screenshot. Press **F1** first to hide the HUD if desired. <br>
Files go in the Technic pack directory for Tekxit 4 (usually under `.technic/modpacks/…/screenshots`) or the vanilla `.minecraft/screenshots` folder for pure 1.19.2.
