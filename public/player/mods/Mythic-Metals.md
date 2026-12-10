# Mythic Metals (Tekxit 4)

Mythic Metals adds a large set of new ores, metals, armor, tools, and alloys in Tekxit 4 (Fabric 1.19.2). <br>
It is the source of manganese ore and the steel that is made from iron + manganese. <br>
Official page: [CurseForge – Mythic Metals](https://www.curseforge.com/minecraft/mc-mods/mythic-metals).

The version used in Tekxit 4 is the Fabric 1.19.2 build (around 0.17.x). Exact recipes and numbers can change with pack updates; check in-game with EMI/REI.

## Manganese

Manganese ore and raw manganese are added by Mythic Metals. <br>
They can be smelted (or blasted) into a Manganese Ingot, or processed in an [Alloy Forge](Alloy-Forgery.md) for a higher yield.

Alloy Forgery compatibility recipes (present in the Tekxit 4 pack) turn manganese ore or raw manganese into manganese ingots and prefer the Mythic Metals item when both are available.

## Steel (Mythic Metals)

Mythic Metals steel is made in an Alloy Forge and **requires manganese**. <br>
This is different from the simpler iron + coal steel recipes that Alloy Forgery itself provides (those prefer Tech Reborn steel).

In the Tekxit 4 pack the Mythic Metals recipes are:

- Iron Ingot + Manganese Ingot → 1 Mythic Metals Steel Ingot (tier 1 forge). <br>
- Iron Ore + Manganese Ore → 2 Mythic Metals Steel Ingots (3 at higher tiers). <br>
- Similar recipes exist for raw ores.

The resulting `mythicmetals:steel_ingot` can be turned into Mythic Metals steel armor, tools, and blocks.

## Durasteel

Durasteel is a higher-tier alloy that also uses manganese (with quadrillum). <br>
It requires a tier 2 or higher Alloy Forge and produces more ingots.

## Integration notes (Tekxit 4)

- Alloy Forgery is used for the manganese → steel and manganese → durasteel recipes that ship with Mythic Metals. Those recipes are part of the mod and load when Alloy Forgery is present. <br>
- Alloy Forgery also has its own separate steel recipes (iron + coal) that prefer Tech Reborn steel. See [Alloy Forgery (Tekxit 4)](Alloy-Forgery.md). <br>
- Epic Knights has its own steel that is made by blasting iron (no manganese). See [Epic Knights (Tekxit 4)](Epic-Knights.md). <br>
- Tech Reborn steel is the preferred output of the Alloy Forgery iron + coal recipes. See [Tech Reborn (Tekxit 4)](Tech-Reborn.md).

Manganese is not required for Epic Knights steel or for the Alloy Forgery iron + coal steel path. It is required for Mythic Metals steel and durasteel.
