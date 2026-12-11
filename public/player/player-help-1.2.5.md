# Player help: Minecraft 1.2.5 and Tekkit Classic

Short notes on differences from modern Minecraft that affect everyday play. <br>
This is a version-specific supplement to the main [Player help](player-help.md). <br>
For full details follow the wiki links. This page is not a complete guide.

## Build height

In Minecraft 1.2.5 the world is 256 blocks tall (Y=0 to Y=255). <br>
You can place blocks up to Y=255. Natural terrain generation mostly stays well below that. <br>
(Modern Minecraft raised the limit further and added negative Y levels.)

The height limit was raised from 128 to 256 in 1.2.1 with the Anvil world format. <br>
See [Java Edition 1.2.1 – Minecraft Wiki](https://minecraft.wiki/w/Java_Edition_1.2.1) for that change.

## Mining depths

Approximate best levels for branch mining in vanilla 1.2.5 (Y = the level under your feet in a 2-high tunnel):

| Ore | Best Y range | Notes |
|-----|--------------|-------|
| Diamond | 10–16 | Most common near Y=12. |
| Redstone | 10–16 | Same general band as diamond. |
| Gold | 1–32 | Even distribution in this range. |
| Iron | 1–64 | More common higher up. |
| Coal | 1–128 | Abundant at almost any depth. |
| Lapis | ~16 | Centered around Y=16. |

Lava lakes become common below ~Y=10. <br>
Always check the F3 debug screen for your exact Y coordinate.

Ore distribution in this era is described in older references; the modern [Ore](https://minecraft.wiki/w/Ore) page shows current generation and does not apply.

## Fences and gates

### Wooden fence
Connects to other fences and fence gates. <br>
Mobs cannot jump over a single fence. Makes 2.

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
  </tr>
</table>

### Nether brick fence
Fireproof and stronger. Generates in nether fortresses. <br>
Six nether brick items (not the block). Makes 6. <br>
This recipe stays the same through 1.8.9. In 1.14 it changed so it would not clash with the new nether brick wall. See [Player help: Minecraft 1.19.2](player-help-1.19.2.md).

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span></td>
  </tr>
</table>

### Fence gate
Opens by right-click or redstone. <br>
Connects to both wooden and nether brick fences.

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji">✏️</span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji">✏️</span> Stick · <span class="mc-emoji mc-sil mc-planks">📦</span> Wooden Planks · <span class="mc-emoji mc-sil mc-nether mc-ingot">🥡</span> Nether Brick

See [Fence – Minecraft Wiki](https://minecraft.wiki/w/Fence) and [Fence Gate – Minecraft Wiki](https://minecraft.wiki/w/Fence_Gate).

## Experience (XP)

In Minecraft 1.2.5 / Tekkit Classic the main ways to gain experience orbs are different from modern versions.

You do **not** get XP from:
- Catching a fish (fishing XP was added later, in 1.4.2).
- Breeding animals (breeding XP was added in 1.3.1).
- Smelting or cooking food in a furnace (smelting XP was added in 1.3.1).
- Mining ores such as coal, iron, gold, diamond, redstone, or lapis (ore mining XP was added in 1.3.1).

### How to get XP

Kill mobs. Hostile mobs give more XP than passive ones. <br>
Baby animals and some other entities give none.

Throw a Bottle o’ Enchanting (added in 1.2.1). Each bottle gives 3–11 XP when broken. <br>
These are mainly useful in creative or adventure maps; they are not a normal survival source.

### XP sources (highest to lowest)

Approximate values that apply in this version. Hostile mobs give more if they spawn with equipment.

| Source | XP |
|--------|----|
| Ender Dragon (first kill) | 12,000 |
| Blaze | 10 |
| Hostile mobs (zombie, skeleton, creeper, spider, enderman, etc.) | 5 (+ 1–3 per equipment) |
| Large slime / magma cube | 4 |
| Medium slime / magma cube | 2 |
| Small slime / magma cube | 1 |
| Passive animals (cow, pig, chicken, sheep, etc.) | 1–3 |
| Bottle o’ Enchanting | 3–11 |
| Baby animals, bats, villagers, golems | 0 |

Killing the Ender Dragon (if the End is accessible) is by far the largest single source. <br>
For everyday play, hunting hostile mobs is the practical way to gain levels for enchanting.

## Book

In Minecraft 1.2.5 a book needs no leather. <br>
The leather requirement and shapeless recipe arrived in 1.3.1 (snapshot 12w17a).

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji">📄</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji">📄</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji">📄</span></td>
    <td class="mc-cell"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji">📄</span> Paper

## Animals

Chickens follow and can be bred with wheat (the same item used for cows and sheep) until 1.4.2 (snapshot 12w36a). <br>
After that they switch to seeds (wheat seeds, melon seeds, pumpkin seeds, etc.).

## Tekkit Classic

Tekkit Classic is the Minecraft 1.2.5 modpack that adds IndustrialCraft, BuildCraft, Equivalent Exchange, Railcraft, and others. <br>
Many extra blocks and items exist only in the pack.

### Minimap (Rei’s Minimap)

Tekkit Classic includes Rei’s Minimap. <br>
Press **'** (apostrophe) for the large map. <br>
Other keys (menu, waypoints, etc.) can be changed in the minimap options.

See [Rei’s Minimap – Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Rei%27s_Minimap).

### Fences and gates

#### Iron Fence (IndustrialCraft²)
More than a decorative fence. <br>
- Stack them to make a pole. Hold crouch to slide down quickly (no fall damage).
- With a Magnetizer and Magnetic Boots (Iron/Gold/Nano/Quantum), standing near a powered Iron Fence pole lifts you upward.

Makes 12.

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
  </tr>
</table>

Recipe and details: [Iron Fence – Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Iron_Fence).

#### Gated Track (Railcraft)
A minecart rail that acts like a fence gate (opens/closes by hand or redstone). <br>
Crafted with standard rails + fence gates + wooden railbed. <br>
There is also a one-way version that boosts carts through.

See [Gated Track – Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Gated_Track).

### Repair Pendant (Talisman of Repair)

An Equivalent Exchange item that repairs tools and armor before they break. <br>
- Works from anywhere in your inventory (does not need to be on the hotbar).
- Consumes one matching Covalence Dust per repair:
  - Low → wood/stone tools, leather armor, etc.
  - Medium → iron/gold/bronze/etc.
  - High → diamond tools and armor.
- Placing the Talisman on a DM Pedestal or inside an Alchemical Chest with the tools repairs them without consuming dust (slowly).

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-low mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-med mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-high mc-dust">🗻</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">🧶</span></td>
    <td class="mc-cell"><span class="mc-emoji">📄</span></td>
    <td class="mc-cell"><span class="mc-emoji">🧶</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-high mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-med mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-low mc-dust">🗻</span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-low mc-dust">🗻</span> Low Covalence Dust · <span class="mc-emoji mc-sil mc-med mc-dust">🗻</span> Medium Covalence Dust · <span class="mc-emoji mc-sil mc-high mc-dust">🗻</span> High Covalence Dust · <span class="mc-emoji">🧶</span> String · <span class="mc-emoji">📄</span> Paper

Recipe and full list: [Talisman of Repair – Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Talisman_of_Repair).

### Common crafting recipes (Tekkit Classic)

These are early IndustrialCraft² and Equivalent Exchange items that do not exist in vanilla 1.2.5. <br>
Refined Iron is made by smelting a normal Iron Ingot again. <br>
Always use a Wrench to pick up machines that contain a Machine Block.

#### Machine Block

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span></td>
  </tr>
</table>

#### RE Battery
(First make Copper Cable from 3 Copper Ingots in a row, then Insulated Copper Cable by surrounding it with Rubber.)

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji">🔌</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span></td>
  </tr>
</table>

#### Generator
(Basic coal-powered EU source.)

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji">🔋</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><a class="mc-item" href="https://tekkitclassic.fandom.com/wiki/Machine_Block"><span class="mc-emoji mc-sil mc-machine">📦</span></a></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-furnace">📦</span></td>
    <td class="mc-cell"></td>
  </tr>
</table>

#### BatBox
(Stores up to 40,000 EU. Output face is the side with the orange dot; change it with a Wrench.)

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji">🔌</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">🔋</span></td>
    <td class="mc-cell"><span class="mc-emoji">🔋</span></td>
    <td class="mc-cell"><span class="mc-emoji">🔋</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-planks">📦</span></td>
  </tr>
</table>

#### Macerator
(Doubles most ores into dust that can be smelted into 2 ingots.)

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji">🪨</span></td>
    <td class="mc-cell"><span class="mc-emoji">🪨</span></td>
    <td class="mc-cell"><span class="mc-emoji">🪨</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-cobble">🧊</span></td>
    <td class="mc-cell"><a class="mc-item" href="https://tekkitclassic.fandom.com/wiki/Machine_Block"><span class="mc-emoji mc-sil mc-machine">📦</span></a></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-cobble">🧊</span></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"><a class="mc-item" href="https://tekkitclassic.fandom.com/wiki/Electronic_Circuit"><span class="mc-emoji mc-circuit">⬜</span></a></td>
    <td class="mc-cell"></td>
  </tr>
</table>

#### Philosopher’s Stone (Equivalent Exchange)
(Used to transmute blocks and craft higher EE fuels. Returned after most crafts.)

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-glow mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-glow mc-dust">🗻</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji">💎</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-glow mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-glow mc-dust">🗻</span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-refined mc-ingot">🥡</span> Refined Iron · <span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span> Tin · <span class="mc-emoji">🔌</span> Insulated Copper Cable · <a class="mc-item" href="https://tekkitclassic.fandom.com/wiki/Electronic_Circuit"><span class="mc-emoji mc-circuit">⬜</span> Electronic Circuit</a> · <span class="mc-emoji mc-sil mc-redstone mc-dust">🗻</span> Redstone · <span class="mc-emoji">🔋</span> RE Battery · <a class="mc-item" href="https://tekkitclassic.fandom.com/wiki/Machine_Block"><span class="mc-emoji mc-sil mc-machine">📦</span> Machine Block</a> · <span class="mc-emoji mc-sil mc-furnace">📦</span> Furnace · <span class="mc-emoji mc-sil mc-planks">📦</span> Wooden Planks · <span class="mc-emoji">🪨</span> Flint · <span class="mc-emoji mc-sil mc-cobble">🧊</span> Cobblestone · <span class="mc-emoji mc-sil mc-glow mc-dust">🗻</span> Glowstone Dust · <span class="mc-emoji">💎</span> Diamond

Full recipes and more machines: [Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Main_Page) (search for the item).

### Further reading

- Main pack wiki: [Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Main_Page)
- Equivalent Exchange overview: [Equivalent Exchange – Tekkit Classic Wiki](https://tekkitclassic.fandom.com/wiki/Equivalent_Exchange)
- IndustrialCraft² and Railcraft have their own pages on the same wiki.

For server-specific commands (homes, locks, Towny, etc.) see [Player commands (non-OP)](player-commands.md).

## Screenshots (Tekkit Classic)

Press **F2** to take a screenshot (same as vanilla). Press **F1** first to hide the HUD if desired. <br>
The chat confirms with “Saved screenshot as …”.

Files are **not** stored in the normal vanilla `.minecraft` folder. <br>
They go in the Technic pack directory:

| OS | Default path |
|----|--------------|
| Windows | `%appdata%\.technic\modpacks\tekkit\screenshots` |
| Linux | `~/.technic/modpacks/tekkit/screenshots` |

Older Technic installs used `.techniclauncher/tekkit/screenshots` instead. <br>
If the folder is empty, check both locations, or open the Resource Packs folder in-game and go up one level.

This differs from modern vanilla Minecraft (`%appdata%\.minecraft\screenshots` on Windows, `~/.minecraft/screenshots` on Linux).
