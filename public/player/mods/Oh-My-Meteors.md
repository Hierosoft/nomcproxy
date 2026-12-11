# Oh My, Meteors! (Tekxit 4)

Oh My, Meteors! (by Emafire003; commissioned by SlayerTheChikken) is the meteor mod in Tekxit 4 (Fabric 1.19.2). <br>
Meteors fall from the sky, explode on impact, and leave craters with useful resources. It is highly configurable. <br>
Official page: [CurseForge – Oh My, Meteors!](https://www.curseforge.com/minecraft/mc-mods/ohmymeteors). <br>
GitHub: [TeamChikken/OhMyMeteors](https://github.com/TeamChikken/OhMyMeteors).

**Do not confuse these with AE2 meteorites.** AE2 meteorites are generated with the world (Sky Stone craters, not falling events) and are covered in [Applied Energistics 2 (Tekxit 4)](Applied-Energistics-2.md).

The version used in Tekxit 4 is the Fabric 1.19.2 build (updated through about 1.5.x in pack changelogs). <br>
The pack configures it for less frequent spawns, less griefing, a larger meteor shield range, and spawns a little further from the player than the mod defaults. Exact numbers can still change with pack updates; check the in-game config or server files if needed.

## Mining and resources

There is no fixed Y-level ore. Look for impact craters or wait for meteor events. <br>
After impact, craters contain **Meteoric Rock**. Mine it without Silk Touch to get **Meteoric Chunks**. <br>
Meteoric Rock has heat states (hot, mid, normal). Hot rock can damage like magma; it cools over time. Snowballs cool it, flint and steel heat it, and echo shards can freeze the state (1.5.0+).

**Meteoric Chunks** can be:
- Processed into raw iron (high yield; typically 9 raw iron from 9 chunks). <br>
- Crafted into **Meteoric Alloy** (shapeless; makes 2). Alloy is used to upgrade lasers.

<table class="mc-recipe mc-smelt">
  <tr>
    <td class="mc-cell"><span class="mc-emoji">☄️</span></td>
    <td class="mc-arrow"><span class="mc-emoji">➡️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span></td>
  </tr>
  <tr>
    <td class="mc-fuel"><span class="mc-emoji">🔥</span></td>
    <td class="mc-fuel"></td>
    <td class="mc-fuel"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji">☄️</span> Meteoric Chunk · <span class="mc-emoji mc-sil mc-iron mc-lump">🥔</span> Raw Iron

Typically 9 chunks make 9 raw iron.

<table class="mc-recipe mc-craft">
  <tr>
    <td class="mc-cell"><span class="mc-emoji">☄️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"><span class="mc-emoji">☄️</span></td>
    <td class="mc-cell"><span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span></td>
    <td class="mc-cell"></td>
  </tr>
  <tr>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
    <td class="mc-cell"></td>
  </tr>
</table>

**Emoji key:** <span class="mc-emoji">☄️</span> Meteoric Chunk · <span class="mc-emoji mc-sil mc-iron mc-ingot">🥡</span> Iron Ingot



| Resource | Source | Notes |
| --- | --- | --- |
| Meteoric Rock | Impact craters | Not a traditional underground ore. |
| Meteoric Chunks | Mine Meteoric Rock (no Silk Touch) | Main drop. |
| Raw iron | Process Meteoric Chunks | High yield. |
| Meteoric Alloy | 2 chunks + 2 iron ingots | For advanced lasers. |

## Meteors

Meteors fall from high in the sky and explode on impact, leaving a crater and structure. <br>
Sizes range from small to huge (configurable). Larger meteors do more damage and leave bigger structures. <br>
Frequency, allowed sizes, night modifiers, explosion power, and dimensions/biomes are all configurable. Default chance is low (on the order of 1 in tens of thousands per tick); Tekxit lowers it further. <br>
Meteor showers (clusters of meteors) exist in newer versions of the mod. <br>
Special meteors can include a rare **Meteor Cat** (fire-resistant, more health than a normal cat, can drop Meteoric Chunks).

## Defense

Lasers can shoot down meteors mid-air before they hit. <br>
- **Basic laser**: shorter range and longer cooldown; cannot destroy the largest meteors. <br>
- **Advanced laser**: longer range, shorter cooldown, destroys all sizes. Requires Meteoric Alloy to upgrade from basic. <br>
Use a **Focusing Lens** (lime glass, amethyst, quartz) to visualize a laser’s coverage area. <br>
Tekxit increases the meteor shield / laser range compared to mod defaults.

## Commands (useful for testing or admins)

- `/omm spawn <size> [velocity]` — spawn a meteor in the direction you are looking. <br>
- `/omm spawn random` / `/omm spawn natural` — spawn a random or natural meteor. <br>
- `/omm config reload` (or `/omm reload`) — reload the config. <br>
- `/omm config preset <preset>` — presets such as performance or no_griefing (newer versions).

Config lives under `config/ohmymeteors/ohmymeteors_config.yml`. Server settings override client. <br>
Compatible with claim/protection mods (including OPAC from 1.5.0+) so meteors can be blocked in protected areas.

For the full list of settings, structure customization, and exact recipes, see the CurseForge page or the in-game config. Vanilla and other mod materials (especially iron) feed into the Meteoric Alloy path.


## no_griefing and griefing options

The mod has a **no_griefing** preset (added in later versions, including 1.5.x). <br>
An admin (or someone with the config permission, typically `ohmymeteors.commands.config` or equivalent) can enable it with: <br>
`/omm config preset no_griefing` <br>
Then reload if needed (`/omm config reload` or `/omm reload`). You can also edit the config file directly (`config/ohmymeteors/ohmymeteors_config.yml`) and reload.

What the preset changes (based on the mod’s config options and preset description):
- Sets `meteor_griefing:false` — meteors no longer destroy blocks on impact. <br>
- Sets `meteor_structure:false` — the meteor structure is not placed. <br>
- Also turns off the equivalent scatter-meteor griefing and structure options.

**Important:** Meteoric Rock (and therefore Meteoric Chunks / the resource benefit) comes from the structure that is placed in the crater after impact. Turning the structure off removes the ore/resource benefit. The no_griefing preset is a pure “no destruction, no loot” mode. <br>
If you want less destruction but still want the resources, do **not** use the full preset. Instead set only `meteor_griefing:false` (and leave `meteor_structure:true`), or use `only_replace_air:true` so structures prefer air. Explosion power can also be reduced with `explosion_power_multiplier` / modifier. Claims (including OPAC) can additionally block meteors in protected areas. <br>
`spawn_fire_with_meteor` is independent: even with griefing off, if it is `true` the mod still places fire on impact, and that fire can spread and burn flammable blocks. Set `spawn_fire_with_meteor:false` to stop fire as well. <br>
Exact lines and notes for the server owner are in [Plugin configuration files](install-on-target-only/settings-files.md#oh-my-meteors).

## Why some craters have no Meteoric Rock

Meteoric Rock is part of the structure that generates in the impact crater. It is not a traditional underground ore vein. <br>
Possible reasons a crater has no (or hard-to-find) Meteoric Rock:
- The structure option is disabled (including via the no_griefing preset). <br>
- The structure is small, partially buried, or only replaces certain blocks. <br>
- You found a small/empty impact or a different kind of depression (AE2 meteors are larger and contain sky stone / certus, not Meteoric Rock). <br>
- The meteor was destroyed mid-air by a laser (or never fully impacted). <br>
Look carefully in and around the crater for the distinct Meteoric Rock block (it can start hot). Dig a bit if the structure is sunken. <br>
As an admin you can force one with `/omm spawn <size>` (look where you want it) to see exactly what the current config leaves behind.

## Strategy and the real value of the mod

The only lasting resource benefit is Meteoric Chunks from Meteoric Rock. These give a high yield of raw iron or can be turned into Meteoric Alloy. <br>
Everything else is either flavor (falling rocks, craters, rare Meteor Cats) or a self-contained defense loop.

**Lasers only shoot down meteors.** They have no other purpose. They do not mine, generate power, or help with anything else. <br>
They exist solely to cancel the drawback the mod itself introduces (meteors can destroy bases or the landscape). That makes the laser side a zero-sum feature: you build defenses so the meteors the mod adds do not harm you. It is there for fun and for protecting builds, not as an independent progression tool. <br>
The net positive from the mod is the extra iron (or Alloy if you want the advanced laser). If you do not want the destruction risk, the practical options are:
- Keep structures on but turn griefing off (or reduce explosion power). <br>
- Use claims / OPAC to protect bases. <br>
- Place lasers only around important areas (they work automatically once placed). <br>
- Or accept rare distant impacts and just harvest the chunks when you find them.

## Lasers: fuel and maintenance

Lasers do **not** need fuel, energy, power, or maintenance. <br>
Once crafted and placed they just sit there. When a meteor enters their detection area they fire (subject to the cooldown). <br>
- Basic laser: smaller area, longer cooldown, cannot destroy the largest meteors. <br>
- Advanced laser: larger area, shorter cooldown, destroys all sizes. Requires Meteoric Alloy to craft/upgrade. <br>
Cooldowns are configurable (defaults are on the order of a few seconds). Use a Focusing Lens to see the coverage. <br>
There is nothing to refuel or repair for normal operation.


