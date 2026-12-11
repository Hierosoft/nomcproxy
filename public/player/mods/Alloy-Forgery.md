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
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
    <td class="mc-cell">🏭</td>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
    <td class="mc-cell"><span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span></td>
  </tr>
</table>

**Emoji key:** <span class="mc-sil mc-bricks"><span class="mc-mask">📦</span></span> Forge material (bricks, stone bricks, etc.) · 🏭 Blast Furnace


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
Mythic Metals adds its own Alloy Forge recipes that **do** use manganese to make Mythic Metals steel and durasteel. See [Mythic Metals (Tekxit 4)](Mythic-Metals.md). <br>
Epic Knights steel is made by blasting iron and does not use an Alloy Forge or manganese. See [Epic Knights (Tekxit 4)](Epic-Knights.md).


Alloy Forgery is the main way to get extra ingots from vanilla ores and from [Tech Reborn](Tech-Reborn.md) materials. <br>
Typical early yields (check EMI/REI for the exact numbers in your pack):

- Iron and gold ores → 2 ingots. <br>
- Raw iron, raw copper, and ore blocks → 3 ingots (higher tiers may improve this further). <br>
- Diamond, emerald, lapis, and redstone ores can be processed without the usual losses. <br>

It does not add new ores of its own. Ores come from vanilla generation (see [Player help: Minecraft 1.19.2](player-help-1.19.2.md)) and from Tech Reborn. <br>
Meteoric Chunks from [Oh My, Meteors!](Oh-My-Meteors.md) can be processed into raw iron (high yield) or used for Meteoric Alloy; the forge is one of the machines that can handle related processing once you have the materials.

For kinetic factories (shafts, mixers, presses) see [Create (Tekxit 4)](Create.md). For LF machines and utility automation see [Industrial Revolution (Tekxit 4)](Industrial-Revolution.md). For full machine networks, autocrafting, and storage see [Applied Energistics 2 (Tekxit 4)](Applied-Energistics-2.md). For medieval gear that uses iron (and steel from a blast furnace) see [Epic Knights (Tekxit 4)](Epic-Knights.md). For manganese ore and the steel that requires it see [Mythic Metals (Tekxit 4)](Mythic-Metals.md).

