# Create (Tekxit 4)

Create (Fabric port by tropheusj / Fabricators of Create; original by simibubi) is the main kinetic automation mod in Tekxit 4 (Fabric 1.19.2). <br>
Machines are visible, moving contraptions powered by rotational force instead of a box-and-UI energy system. <br>
Official Fabric page: [CurseForge – Create Fabric](https://www.curseforge.com/minecraft/mc-mods/create-fabric). <br>
Modrinth: [Create Fabric](https://modrinth.com/mod/create-fabric). <br>
Original wiki (mechanics are largely the same): [create.fandom.com](https://create.fandom.com/wiki/Getting_started).

The version used in Tekxit 4 is the Fabric 1.19.2 build (around 0.5.1.i). Exact recipes can still change with pack updates; check in-game with EMI/REI.

## Power

Create uses **rotational force** (RPM and stress units). <br>
Early sources are water wheels, windmills, and hand cranks. Later sources include steam engines and other generators. <br>
Power is transmitted with shafts, cogwheels, gearboxes, and belts. Too much stress stops the network. <br>
This is independent of Tech Reborn’s energy system and of vanilla redstone.

## Getting started

The entry material is **Andesite Alloy**. <br>
A mechanical mixer makes it from one andesite and one nugget, which is cheaper than the craft below. A zinc nugget can replace the iron nugget. <br>

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-nugget">💧</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-andesite">📦</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-andesite">📦</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-nugget">💧</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-andesite">📦</span> Andesite · <span class="mc-emoji mc-sil mc-iron mc-nugget">💧</span> Iron Nugget


Andesite Alloy is used for shafts, cogwheels, and andesite casing (the casing that turns many machines into Create machines). <br>
Zinc ore is the main new underground resource. It is used for brass (copper + zinc, heated in a mixer or similar) and can substitute for iron nuggets in Andesite Alloy. <br>

<table class="mc-recipe mc-alloy">
  <tr>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-copper mc-ingot">🥡</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-zinc mc-ingot">🥡</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-brass mc-ingot">🥡</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji mc-sil mc-copper mc-ingot">🥡</span> Copper · <span class="mc-emoji mc-sil mc-zinc mc-ingot">🥡</span> Zinc · <span class="mc-emoji mc-sil mc-brass mc-ingot">🥡</span> Brass

Heated mixing, not an Alloy Forge. Makes 2.

Vanilla iron, copper, and andesite are the other early materials. See the vanilla ore chart in [Player help: Minecraft 1.19.2](player-help-1.19.2.md).

## Core machines

Common early machines:

- **Shafts and cogwheels** — transmit and change rotation. <br>
- **Mechanical Mixer** — basin + mixer; mixes andesite alloy, dough, and many recipes. <br>
- **Mechanical Press** — makes sheets and plates. <br>
- **Encased Fan** — washing, bulk processing, and item transport. <br>
- **Deployer** — places or uses items (useful for casing and automation). <br>
- **Mechanical Drill / Saw** — breaking and cutting. <br>
- **Belts** — item transport. <br>
- **Contraptions** — glued blocks that move as one (elevators, vehicles, etc.).

Higher tiers use brass (copper + zinc, heated) for more advanced components.

## Role in Tekxit 4

Create does not add a large set of new underground ores. It mainly processes vanilla materials and materials from other mods. <br>
It sits alongside [Tech Reborn](Tech-Reborn.md) (EU-style machines and ores), [Industrial Revolution](Industrial-Revolution.md) (LF machines and utility automation), and [Alloy Forgery](Alloy-Forgery.md) (multiblock ore doubling). Create is the visible, kinetic alternative when you want moving factories instead of box machines. <br>
Resource extraction can also use Create drills, Tech Reborn machines, Industrial Revolution mining rigs, fabric-quarry, or ComputerCraft turtles. <br>
For digital storage and autocrafting see [Applied Energistics 2 (Tekxit 4)](Applied-Energistics-2.md). For Meteoric materials see [Oh My, Meteors! (Tekxit 4)](Oh-My-Meteors.md).

There is no single “reload” command that rewrites Create recipes; most behavior is data-driven. Check EMI/REI for the exact recipes in the pack.

