# Alloy Forgery (Tekxit 4)

Alloy Forgery (by gliscowo / Wisp Forest) adds a multiblock alloy smelter in Tekxit 4 (Fabric 1.19.2). <br>
It is primarily an ore-doubling (and higher) furnace: put ores or raw materials in and get more ingots than a normal furnace. Everything is data-driven, so mods and datapacks can add more forge types and recipes. <br>
Official page: [CurseForge – Alloy Forgery](https://www.curseforge.com/minecraft/mc-mods/alloy-forgery). <br>
GitHub: [wisp-forest/alloy-forgery](https://github.com/wisp-forest/alloy-forgery). <br>
Docs: [docs.wispforest.io/alloy-forgery](https://docs.wispforest.io/alloy-forgery/home).

The version used in Tekxit 4 is the Fabric 1.19.2 build (around 2.1.x). Exact numbers can still change with pack updates; check in-game with EMI/REI if a recipe looks different.

## Building a forge

An Alloy Forge is a multiblock shaped like a short chimney. <br>
It has a 3×3 base and walls that rise around a central controller. The controller is placed in the front face. <br>

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji">🏭</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bricks">📦</span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-bricks">📦</span> Forge material (bricks, stone bricks, etc.) · <span class="mc-emoji">🏭</span> Blast Furnace


The surrounding blocks must match the material of that forge type (bricks with a brick controller, deepslate bricks with a deepslate controller, etc.). You can usually leave the top open or cover it; the structure check only needs the required material blocks in the right places. <br>
Once the structure is complete the controller becomes a working forge. Right-click it to open the GUI.

## Tiers and materials

By default there are three tiers. Higher tiers are faster, hold more fuel, and unlock recipes that need a higher minimum tier. <br>
Common default materials (exact list can vary slightly by version):

| Tier | Typical materials | Notes |
|------|-------------------|-------|
| 1 | Bricks, Stone Bricks | Early-game. Slowest, smallest fuel buffer. |
| 2 | Polished Blackstone, Deepslate Bricks, Prismarine | Mid-tier. Faster and larger buffer. |
| 3 | End Stone Bricks | Highest default tier. Fastest and largest buffer. |

Higher-tier forges can run lower-tier recipes and often give better yields on some recipes (the recipe data defines the override counts).

## Fuel

Default fuels include coal, charcoal, coal blocks, blaze rods, and lava buckets. <br>
Fuel is consumed per tick while the forge is running. Higher-tier forges burn more fuel per tick but process faster.

## What it does in Tekxit 4

## Steel and manganese (Tekxit 4)

Alloy Forgery itself includes simple steel recipes (iron + coal, iron ore + coal ore, or raw iron + coal) that prefer `techreborn:steel_ingot` when Tech Reborn is present. These do **not** use manganese. <br>
Yields below are from the 1.19.2 recipe files. Check EMI/REI if a pack update changes them.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-coal">🪨</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span> Iron Ingot · <span class="mc-emoji mc-sil mc-coal">🪨</span> Coal · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Steel (Tech Reborn if present)

Makes 2. Tier 1.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron-ore">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-coal">📦</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-iron-ore">📦</span> Iron Ore · <span class="mc-emoji mc-sil mc-coal">📦</span> Coal Ore · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Steel

Makes 3. Tier 2 makes 4. Tier 3 makes 5.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-coal">🪨</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span> Raw Iron · <span class="mc-emoji mc-sil mc-coal">🪨</span> Coal · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Steel

Makes 2. Tier 2+ makes 3.

Mythic Metals adds its own Alloy Forge recipes that **do** use manganese to make Mythic Metals steel and durasteel. See [Mythic Metals (Tekxit 4)](Mythic-Metals.md). <br>
Epic Knights steel is made by blasting iron and does not use an Alloy Forge or manganese. See [Epic Knights (Tekxit 4)](Epic-Knights.md).


Alloy Forgery is the main way to get extra ingots from vanilla ores and from [Tech Reborn](Tech-Reborn.md) materials. <br>
Typical early yields (from the 1.19.2 recipe files; check EMI/REI in your pack):

<table class="mc-recipe mc-smelt">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron-ore">📦</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-iron-ore">📦</span> Iron Ore · <span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span> Iron Ingot

Makes 2. Tier 2 makes 3. Tier 3 makes 4. Gold ore follows the same counts.

<table class="mc-recipe mc-smelt">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span> Raw Iron · <span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span> Iron Ingot

Two raw iron make 3. Tier 2+ makes 4. Raw copper uses the same counts.

Bronze is two copper and one tin:

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-copper mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-copper mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-bronze mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-copper mc-ingot">🥡</span> Copper · <span class="mc-emoji mc-sil mc-tin mc-ingot">🥡</span> Tin · <span class="mc-emoji mc-sil mc-bronze mc-ingot">🥡</span> Bronze

Makes 2. Prefers the Mythic Metals bronze ingot when that mod is present.

Diamond, emerald, lapis, and redstone ores can be processed without the usual losses. <br>

It does not add new ores of its own. Ores come from vanilla generation (see [Player help: Minecraft 1.19.2](player-help-1.19.2.md)) and from Tech Reborn. <br>
Meteoric Chunks from [Oh My, Meteors!](Oh-My-Meteors.md) can be processed into raw iron (high yield) or used for Meteoric Alloy; the forge is one of the machines that can handle related processing once you have the materials.

For kinetic factories (shafts, mixers, presses) see [Create (Tekxit 4)](Create.md). For LF machines and utility automation see [Industrial Revolution (Tekxit 4)](Industrial-Revolution.md). For full machine networks, autocrafting, and storage see [Applied Energistics 2 (Tekxit 4)](Applied-Energistics-2.md). For medieval gear that uses iron (and steel from a blast furnace) see [Epic Knights (Tekxit 4)](Epic-Knights.md). For manganese ore and the steel that requires it see [Mythic Metals (Tekxit 4)](Mythic-Metals.md).

