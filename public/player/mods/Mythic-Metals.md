# Mythic Metals (Tekxit 4)

Mythic Metals adds a large set of new ores, metals, armor, tools, and alloys in Tekxit 4 (Fabric 1.19.2). <br>
It is the source of manganese ore and the steel that is made from iron + manganese. <br>
Official page: [CurseForge – Mythic Metals](https://www.curseforge.com/minecraft/mc-mods/mythic-metals).

The version used in Tekxit 4 is the Fabric 1.19.2 build (around 0.17.x). Exact recipes and numbers can change with pack updates; check in-game with EMI/REI.

## Manganese

Manganese ore and raw manganese are added by Mythic Metals. <br>
A furnace smelts either into a Manganese Ingot. An [Alloy Forge](Alloy-Forgery.md) gives a higher yield (ore: 2 at tier 1, 3 at tier 2, 4 at tier 3; two raw: 3, or 4 at tier 2+).

<table class="mc-recipe mc-smelt">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese-ore">📦</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-manganese-ore">📦</span> Manganese Ore · <span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span> Manganese Ingot

Makes 1 in a furnace. Raw manganese uses the same furnace row.

## Steel (Mythic Metals)

Mythic Metals steel is made in an Alloy Forge and **requires manganese**. <br>
This is different from the simpler iron + coal steel recipes that Alloy Forgery itself provides (those prefer Tech Reborn steel).

In the Tekxit 4 pack (from the 1.19.2 recipe files; check EMI/REI if a pack update changes them):

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span></td>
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

**Emoji key:** <span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span> Iron Ingot · <span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span> Manganese Ingot · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Mythic Metals Steel

Makes 1. Tier 1 forge.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron-ore">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese-ore">📦</span></td>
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

**Emoji key:** <span class="mc-emoji mc-sil mc-iron-ore">📦</span> Iron Ore · <span class="mc-emoji mc-sil mc-manganese-ore">📦</span> Manganese Ore · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Mythic Metals Steel

Makes 2. Tier 2+ makes 3.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese mc-lump">🥔</span></td>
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

**Emoji key:** <span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span> Raw Iron · <span class="mc-emoji mc-sil mc-manganese mc-lump">🥔</span> Raw Manganese · <span class="mc-emoji mc-sil mc-steel mc-ingot">🥡</span> Mythic Metals Steel

Makes 1. Tier 2+ makes 2.

The resulting `mythicmetals:steel_ingot` can be turned into Mythic Metals steel armor, tools, and blocks.

## Durasteel

Durasteel is a higher-tier alloy that also uses manganese (with quadrillum). <br>
It requires a tier 2 or higher Alloy Forge.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-quadrillum mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-quadrillum mc-ingot">🥡</span> Quadrillum Ingot · <span class="mc-emoji mc-sil mc-manganese mc-ingot">🥡</span> Manganese Ingot · <span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span> Durasteel

Makes 1. Tier 2+.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-quadrillum-ore">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese-ore">📦</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-quadrillum-ore">📦</span> Quadrillum Ore · <span class="mc-emoji mc-sil mc-manganese-ore">📦</span> Manganese Ore · <span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span> Durasteel

Makes 6. Tier 3 makes 7.

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-quadrillum mc-lump">🥔</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-manganese mc-lump">🥔</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-quadrillum mc-lump">🥔</span> Raw Quadrillum · <span class="mc-emoji mc-sil mc-manganese mc-lump">🥔</span> Raw Manganese · <span class="mc-emoji mc-sil mc-durasteel mc-ingot">🥡</span> Durasteel

Makes 3. Tier 3 makes 4.

## Integration notes (Tekxit 4)

- Alloy Forgery is used for the manganese → steel and manganese → durasteel recipes that ship with Mythic Metals. Those recipes are part of the mod and load when Alloy Forgery is present. <br>
- Alloy Forgery also has its own separate steel recipes (iron + coal) that prefer Tech Reborn steel. See [Alloy Forgery (Tekxit 4)](Alloy-Forgery.md). <br>
- Epic Knights has its own steel that is made by blasting iron (no manganese). See [Epic Knights (Tekxit 4)](Epic-Knights.md). <br>
- Tech Reborn steel is the preferred output of the Alloy Forgery iron + coal recipes. See [Tech Reborn (Tekxit 4)](Tech-Reborn.md).

Manganese is not required for Epic Knights steel or for the Alloy Forgery iron + coal steel path. It is required for Mythic Metals steel and durasteel.
