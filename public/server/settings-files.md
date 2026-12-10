# Plugin configuration files

Settings the server owner may want to review. None of the values below are required; they are options that affect how the listed plugins behave. <br>
For command-based equivalents that write permanent changes, see [Commands explored for Tekkit Classic / Towny restore](../commands.md). <br>
Player-facing commands are in [Player commands (non-OP)](../player-commands.md). <br>
For `server.properties` options (world basename, port, whitelist, etc.), see [Minecraft server.properties](mc-settings.md).

After editing any of these files, reload the plugin or restart the server.

## Compatible plugin versions

Versions below are the latest known-compatible builds for each era (or the exact version already determined for this restore). <br>
PermissionsEx is the recommended permissions plugin for 1.2.5 (see [PermissionsEx setup (Tekkit Classic / Minecraft 1.2.5)](permissionsex.md)). GroupManager is an optional alternative (2.9.2 is no longer distributed).

### 1.2.5 (such as Tekkit Classic)

| Plugin | Version | Notes |
|--------|---------|-------|
| Towny | 0.82.0.0 | Exact version for this restore. |
| Jobs | 2.8.4 (or 2.8.x) | phrstbrn version; latest for CB 1.2.5. |
| WorldGuard | 5.5.2 | Latest for 1.2.5. |
| Lockette | 1.7.2 / 1.7.3 | For CB 1.2.5-R5.0. |
| Dynmap | 0.40 (or 0.38–0.60) | Compatible with 1.2.5. |
| AutoMessage | 1.5 | Explicitly for CB 1.2.5-R4.0. Preferred over ZavAutoMessager. |
| ObuShutTheHellUp | 0.4 | Log filter for CB 1.2.5. Useful for suppressing BuildCraft quarry NPE spam. |
| Essentials + PermissionsEx | Essentials 2.9.2 (Tekkit build) | PermissionsEx 1.19.3 is recommended; see [PermissionsEx setup (Tekkit Classic / Minecraft 1.2.5)](permissionsex.md). GroupManager is an optional alternative (2.9.2 is no longer distributed; can be compiled). |
| Citizens | 1.2 (1.x series) | NPC plugin compatible with 1.2.5. Intercepts short `/t` alias. See [Commands explored for Tekkit Classic / Towny restore](../commands.md). |

### 1.5.2 (such as Blightfall or Hexxit)

| Plugin | Version | Notes |
|--------|---------|-------|
| Towny | 0.88.0.0 | Recommended for 1.5.2. |
| Jobs | 2.11.3 (or 2.11.x) | Latest for 1.5.2–1.6.4. |
| WorldGuard | 5.7.5 | Latest for 1.5.2. |
| Lockette | 1.7.12 | For CB 1.5.2-R0.1. |
| Dynmap | 1.7.1 (or nearby 1.7.x) | Compatible with 1.5.2. |
| AutoMessage | 2.5.x (or nearby) | Later versions support JSON chat. |
| Essentials + GroupManager | Essentials 2.11.1 | GroupManager jar that ships with it. Not yet installed. |

## AutoMessage

AutoMessage 1.5 is the recommended automatic chat messager for CraftBukkit 1.2.5 / Tekkit Classic. <br>
Download: https://dev.bukkit.org/projects/automessage/files/603364/download (or the MineUniverse mirror of the same file). <br>
Place the jar in the `plugins` folder and restart once so it generates `plugins/AutoMessage/config.yml`.

Colors use standard `&` codes. Newlines inside a message use the literal `\n` sequence. <br>
Messages that begin with `/` are executed as commands. <br>
Clickable links and JSON chat components are **not** supported in this version (they were added years later). Format URLs with `&n` and/or place them on their own line with `\n`.

Example structure (generic messages only):

```yaml
settings:
  enabled: true
  min-players: 0
  log-to-console: false
message-lists:
  default:
    enabled: true
    random: false
    interval: 180
    messages:
    - '&aExample tip about &aLockette&r.'
    - 'Make money with &aJobs&r.\nType &e/jobs browse&r'
    - 'Player commands: https://github.com/Hierosoft/nomcproxy/blob/main/player-help.md'
```

After editing, restart or run `/am reload` if the command is available. <br>
There is no command to change individual messages; edit the file and reload. See the AutoMessage section of [Commands explored for Tekkit Classic / Towny restore](../commands.md) for the reload command.

### ZavAutoMessager

ZavAutoMessager 1.8.4 also runs on 1.2.5 but has several well-known pitfalls on that era of CraftBukkit:

- The plugin rewrites `config.yml` on shutdown and strips single quotes from some lines.
- Unquoted strings containing `:`, `&`, or `%n` then fail to parse or lose their meaning on the next load.
- The update checker (when left enabled) can pull remote HTML and attempt to parse it as YAML, producing errors such as `expected '<document start>', but found Scalar` pointing at CSS fragments.
- `%n` (the newline token) only works when `wordwrap: false`. Even then it is unreliable on 1.8.4 and often appears literally in chat.
- Sequences like `&nhttp` or `&nhttps` are frequently eaten by the color-code / YAML handling.
- A space immediately after a comma is sometimes eaten (e.g. "mods, see" becomes "mods,see").

For these reasons AutoMessage 1.5 is preferred. If you still use ZavAutoMessager, use continuous single-line messages (no `%n`), set `wordwrap: false` and `updatechecking: false`, avoid color codes immediately before URLs, and re-apply single quotes after the plugin rewrites the file if needed.

Working example (continuous messages, no newlines):

```yaml
# Default config for ZavAutoMessager.
# Visit http://dev.bukkit.org/server-mods/zavautomessager/ for more help
# Plugin created by the ZavCoding Team
# Authors: javoris767 and zachoooo.
# Make sure all your messages are inside of single quotes. (This makes sure that color and special characters work properly)
# Word wrap is only in beta testing!!!
# Update checking requires an internet connection.
# Set update checking to false if you have no internet connection or you have a very strict firewall.

enabled: true
wordwrap: false
delay: 240
permissionsenabled: false
chatformat: '[&6AutoMessager&f]: %msg'
messageinrandomorder: false
updatechecking: false
messages:
- 'Use &aLockette&r to protect your stuff: place sign on chest, above door (on iron
  doors to avoid powering them)'
- 'Protect blocks with &aTowny&r: Create a town, then gain and maintain power (through
  survival) to keep block protection (except during wars)'
- Make money with &aJobs&r (harvest, build, etc)! Type &e/jobs browse&r after joining a job you can see your stats using &e/jobs stats&r
- 'Create elevators using &aLIFT&r: http://www.youtube.com/watch?v=k-IT_ULndbE'
- To get &ahelp&r type &e/ticket&r then your message. The ticket will be sent even if moderators are offline.
- 'List of Tekkit Classic mods: https://www.technicpack.net/modpack/tekkit.552560/mods'
- To go back to your last-used bed, type &e/home bed&r
- 'For player commands see: https://github.com/Hierosoft/nomcproxy/blob/main/player-help.md'
```

## ObuShutTheHellUp

ObuShutTheHellUp 0.4 is a small log filter for CraftBukkit 1.2.5. <br>
Download: https://dev.bukkit.org/projects/obushutthehellup/files/586347 <br>
Place the jar in the `plugins` folder and restart once so it generates `plugins/ObuShutTheHellUp/filters.yml`.

It has no reload command. After editing `filters.yml` you must restart the server for the changes to take effect. <br>
There are no in-game commands to change the filters.

The file uses a JSON-like structure. Each filter is an object with `type`, `value`, and `level`. <br>
`type: 'string'` matches a substring. `level` can be `'SEVERE'`, `'WARNING'`, `'INFO'`, or `'ANY'`.

Example that suppresses the common BuildCraft quarry `BlockBreakEvent` NPEs from Jobs and Punishmental (while keeping the default “overloaded?” filter):

```yaml
{
# ObuShutTheHellUp has a timed functionality that deals with incompatibilities with other plugins, this fixes other plugins that 'steal' the log filter.
  activateTimer: false,
# timerDelay > 0:  fix runs for the first time after <timerDelay> seconds
  timerDelay: 5,
# timerPeriod = 0: turned off - runs only once
# timerPeriod > 0: turned on - fix runs every <timerPeriod> seconds after the first time
  timerPeriod: 0,
# type:
#    'string' - log entry is filtered if this value is contained in the message's text.
#    'regex' - log entry is filtered if the message's text matches at least once in the regular expression.
# value:
#    the value to be compared (either by string comparison or by regular expression)
# level:
#    'INFO'/'WARNING'/'FATAL'/'ANY'/etc - the value of the log level)
    filters: [
        { type: 'string', value: 'overloaded?', level: 'WARNING' },
        { type: 'string', value: 'Could not pass event BlockBreakEvent to Jobs', level: 'SEVERE' },
        { type: 'string', value: 'Could not pass event BlockBreakEvent to Punishmental', level: 'SEVERE' },
        { type: 'string', value: 'JobsPaymentListener', level: 'ANY' },
        { type: 'string', value: 'FallPlayerListener', level: 'ANY' }
    ]
}
```

These errors are caused by BuildCraft quarries firing `BlockBreakEvent` with a null or incomplete player. The filter only hides the log spam; it does not fix the underlying NullPointerException.

## Jobs (professions)


The Jobs plugin (phrstbrn version for Bukkit 1.2.5) stores player progress in a SQLite database (typically `plugins/Jobs/jobs.sqlite` or similar; the exact filename may vary). <br>
Job definitions live in `plugins/Jobs/jobConfig.yml`. <br>
General options (storage method, save interval, max jobs per player, etc.) are in `plugins/Jobs/generalConfig.yml`.

After editing `jobConfig.yml` or `generalConfig.yml`, run `/jobs reload` (see [Commands explored for Tekkit Classic / Towny restore](../commands.md)). <br>
Manually editing the SQLite file is possible but should be followed by `/jobs reload` (or a restart) so the in-memory cache is refreshed. Prefer stopping the server for database edits to avoid the plugin overwriting changes on its next save. <br>
Job definitions and general options are file-based; there are no commands that rewrite `jobConfig.yml` or `generalConfig.yml`. Player and admin commands (employ, fire, grantxp, etc.) are in [Commands explored for Tekkit Classic / Towny restore](../commands.md) and [Player commands (non-OP)](../player-commands.md).

## Towny

Towny 0.82 stores most global options in `plugins/Towny/settings/config.yml`. <br>
Per-world options live in `plugins/Towny/data/worlds/<world>.txt` (one file per world, including nether and end). <br>
The `new_world_settings` section in `config.yml` only applies to worlds that are detected for the first time. Existing worlds must be changed in their `.txt` files (or via the commands in [Commands explored for Tekkit Classic / Towny restore](../commands.md)).

### `plugins/Towny/settings/config.yml`

Towny claims are measured in **town blocks** (also called plots). Each town block is a 16×16 chunk (256 blocks horizontally) and spans the full world height. It is not a single 1×1 block.

| Setting | What it controls | Notes |
|---------|------------------|-------|
| `price_town_upkeep` | Daily cost charged to each town | If a town cannot pay, it is removed and residents are kicked. Set to `0` to disable. |
| `price_nation_upkeep` | Daily cost charged to each nation | Same idea as town upkeep. |
| `town_plotbased_upkeep` | Whether upkeep scales with plot count instead of resident count | Optional alternative calculation. |
| `using_economy` | Whether Towny uses an economy plugin | Must be true for taxes/upkeep to run. |
| `using_permissions` | Whether Towny consults an external permissions plugin | When false, Towny relies more on its own internal rules. |
| `delete_old_residents.enable` | Whether inactive residents are purged | Related options control the age threshold. |
| `town_block_ratio` | Extra claimable blocks per resident (or 0 to ignore and use the town-level table) | In 0.82, `0` means use the `town_level` entries below. Changing it often requires `/ta reload` and may still show the old limit until the town data is refreshed. |
| `max_purchased_blocks` | Hard cap on bonus blocks a town may buy | `-1` means unlimited. In 0.82 a previous `-1` can leave the town's purchased counter stuck at `-1`; subsequent purchases then return "0 purchased for $0" even after you set a positive number. Use `/ta givebonus <town> <n>` to force the extra blocks. |
| `price_purchased_bonus_townblock` | Cost of each bonus town block | Only matters when purchases succeed. |
| `new_world_settings.plot_management.revert_on_unclaim.enabled` | Default for new worlds: revert plots to a pre-claim snapshot when unclaimed | Does **not** change existing worlds. |
| `new_world_settings.unclaimed.unclaimed_zone_build` (and destroy/switch/item_use) | Defaults for wilderness permissions on new worlds | Existing worlds use the `.txt` files instead. |

Town level table (example): a 1-resident Settlement normally has `townBlockLimit: 16`. The in-game size display can show values like "8 / 7 [Bought: -1/-1]" when the purchased counter is stuck or the limit has not yet refreshed after a config change.

### `plugins/Towny/data/worlds/<world>.txt`

### `plugins/Towny/data/worlds/<world>.txt`

These override the new-world defaults for that specific world. Edit every world file you care about (overworld, nether, end).

| Setting | What it controls |
|---------|------------------|
| `usingPlotManagementRevert` | When true, unclaimed plots slowly revert to the snapshot taken when they were claimed (can remove builds and crops). |
| `usingPlotManagementDelete` | When true, certain blocks are deleted on unclaim. |
| `unclaimedZoneBuild` | Whether non-residents may place blocks in the wilderness. |
| `unclaimedZoneDestroy` | Whether non-residents may break blocks in the wilderness. |
| `unclaimedZoneSwitch` | Whether non-residents may use doors, buttons, levers, etc. in the wilderness. |
| `unclaimedZoneItemUse` | Whether non-residents may use items (buckets, etc.) in the wilderness. |
| `unclaimedZoneName` | Display name for wilderness (cosmetic). |

**Note:** The per-world toggles above (`usingPlotManagementRevert`, wilderness build/destroy/switch) can also be changed with commands that write the same values permanently. See the Towny section of [Commands explored for Tekkit Classic / Towny restore](../commands.md). <br>
After editing `config.yml` or any world `.txt` file, run `/ta reload` (or `/townyadmin reload`). `/towny reload` does nothing. Many of the same values can be set with Towny admin commands; see the Towny section of [Commands explored for Tekkit Classic / Towny restore](../commands.md).

## Dynmap

Main file: `plugins/dynmap/configuration.txt`.

| Setting | What it controls |
|---------|------------------|
| `webserver-port` | TCP port the embedded web server listens on (default 8123). Must match the Pterodactyl allocation. |
| `webserver-bindaddress` | Interface to bind (usually `0.0.0.0`). |
| `disable-webserver` | Set to true to turn the web map off entirely. |

After changing the port, restart the Minecraft server so the new value is picked up, and ensure the matching allocation is assigned in Pterodactyl (see [Dynmap live map](../dynmap.md)). The Minecraft listen port itself is set in `server.properties` — see [Minecraft server.properties](mc-settings.md). <br>
Other Dynmap settings can often be reloaded with `/dynmap reload`. There is no command that changes the webserver port; edit the file and restart. See the Dynmap section of [Commands explored for Tekkit Classic / Towny restore](../commands.md) and [Dynmap live map](../dynmap.md).

### Dynmap-Towny

Town and nation outlines are drawn by the Dynmap-Towny addon. Its settings live in `plugins/Dynmap-Towny/config.yml`. The only frequently adjusted value is the update interval:

```yaml
update:
  period: 300   # seconds between automatic overlay refreshes (default 5 minutes)
```

There is no dedicated reload command for Dynmap-Towny. Changes take effect after `/dynmap reload` (or a server restart). See also the Dynmap section of [Commands explored for Tekkit Classic / Towny restore](../commands.md) and [Dynmap live map](../dynmap.md).

## ZavAutoMessager

Main file: `plugins/ZavAutoMessager/config.yml`.

| Setting | What it controls |
|---------|------------------|
| `enabled` | Master on/off switch. |
| `delay` | Seconds between automatic messages. |
| `messages` | List of messages that are broadcast. Keep each message in single quotes if you use color codes. |
| `chatformat` | Prefix/format string (`%msg` is replaced by the message). |
| `messageinrandomorder` | Whether to pick messages randomly instead of in sequence. |
| `wordwrap` | Whether long messages are wrapped. Custom line breaks need this false. |

Reload with `/automessager reload` (see [Commands explored for Tekkit Classic / Towny restore](../commands.md)).

## WorldGuard / Lockette

These plugins were used mainly through commands and signs rather than yml edits in this restore. <br>
WorldGuard regions are stored in their own region files and are managed with the commands in [Commands explored for Tekkit Classic / Towny restore](../commands.md). There is no single config reload that replaces the region commands. <br>
Lockette protection is per-chest via signs; there is no central yml that lists protected chests and no reload command for individual locks.

## PermissionsEx

PermissionsEx is the recommended permissions plugin for Tekkit Classic / Bukkit 1.2.5. <br>
It lets you define groups (ranks) and assign players to them. Each group has a list of permission nodes. Players inherit the permissions of their primary group (and any groups it inherits). <br>
This is how moderators, builders, and other roles are created without giving full operator status.

Install and the basic `permissions.yml` layout are in [PermissionsEx setup (Tekkit Classic / Minecraft 1.2.5)](permissionsex.md). Use PermissionsEx 1.19.3 (later 1.22/1.23 builds are not compatible with 1.2.5). <br>
All commands (assigning groups, adding/removing nodes, reload, etc.) are documented in [Commands explored for Tekkit Classic / Towny restore](../commands.md).

### Typical groups

A starting layout usually includes:

- **Guest** or **Member** – new players (the group with `default: true`).
- **Builder** – basic building permissions.
- **Moderator** – moderate chat, kick, etc. (exact nodes depend on what you add).
- **Admin** – higher privileges.

You can rename or add groups. Everything lives in one file:

- `plugins/PermissionsEx/permissions.yml`

(The root-directory `permissions.yml` is Bukkit’s own file; PermissionsEx ignores it.)

After editing `permissions.yml` by hand, run `/pex reload` (see [Commands explored for Tekkit Classic / Towny restore](../commands.md)).

### GroupManager (alternative)

(2.9.2 is no longer distributed but can be compiled. PermissionsEx is recommended.)

GroupManager is the permissions system that used to ship with Essentials. It is a separate jar (`EssentialsGroupManager.jar` or `GroupManager.jar`). Do not install it at the same time as PermissionsEx.

It operates the same way (groups of permission nodes, inheritance, assign a player to a group). Differences:

- Config is not a single `permissions.yml`. Groups live in `plugins/GroupManager/globalgroups.yml` and `plugins/GroupManager/worlds/<world>/groups.yml`. User assignments are in `plugins/GroupManager/worlds/<world>/users.yml`.
- Commands differ: `/manuadd <player> <group>` instead of `/pex user <player> group set <group>`; `/mangaddp <group> <node>` instead of `/pex group <group> add <node>`; `/mangdelp <group> <node>` instead of `/pex group <group> remove <node>`; `/manload` instead of `/pex reload`; `/listgroups` instead of `/pex groups`.
- A fresh GroupManager config often names the default group **Default** (not Guest/Member). Adjust the group name in the examples above.

## Essentials homes and the bed home (1.2.5 / Tekkit Classic)

In the Essentials version that ships with Tekkit Classic (roughly 2.9.2), right-clicking a bed does **not** set the normal home used by plain `/home`. <br>
It creates a special named home called `bed`.

- `/home` (no arguments) teleports to the last location set with `/sethome`.
- `/home bed` teleports to the last bed the player clicked.
- The message “Home set.” when clicking a bed refers only to this special `bed` home.
- Vanilla bed respawn is separate and still works.

There is no `bed-sethome` option in this version’s `config.yml` (the EssentialsHome section only has `spawn-if-no-home`, `update-bed-at-daytime`, `world-home-permissions`, `sethome-multiple`, and `tpa-accept-cancellation`). <br>
`update-bed-at-daytime` only controls whether the special bed home can be updated during the day.

### Making beds the only way to set a home

1. Disable the `/sethome` command in `plugins/Essentials/config.yml`:

   ```yaml
   disabled-commands:
     - sethome
   ```

   Then run `/ess reload`.

2. Give the Member (or player) group these nodes and **remove** `essentials.sethome` (and any `essentials.sethome.multiple.*` nodes):

   - `essentials.home`
   - `essentials.home.bed`
   - `essentials.sethome.bed`

   Example (as OP or from console; adjust the group name to match your `permissions.yml`):

   ```
   /pex group Member add essentials.home
   /pex group Member add essentials.home.bed
   /pex group Member add essentials.sethome.bed
   /pex group Member remove essentials.sethome
   /pex reload
   ```

   Or edit `plugins/PermissionsEx/permissions.yml` directly (single-dash grants the node; a leading double-dash negates it) and then `/pex reload`.

Players can then set a home only by right-clicking a bed, and they reach it with `/home bed`. <br>
Plain `/home` will not go to the bed home in this version.

### GroupManager (alternative)

The same three nodes (and the removal of `essentials.sethome`) apply. Differences:

- Add them with `/mangaddp Default essentials.home`, `/mangaddp Default essentials.home.bed`, `/mangaddp Default essentials.sethome.bed`, and `/mangdelp Default essentials.sethome`.
- Reload with `/manload` instead of `/pex reload`.
- The group is usually named **Default**, and the nodes are stored in `plugins/GroupManager/worlds/<world>/groups.yml` (not `plugins/PermissionsEx/permissions.yml`).

See [PermissionsEx setup (Tekkit Classic / Minecraft 1.2.5)](permissionsex.md) for the PermissionsEx install and basic group layout.

Player-facing commands for this are listed in [Player commands (non-OP)](../player-commands.md).

## Essentials Protect (blacklist, fire, lava, TNT)

In the Essentials 2.9.2 build that ships with Tekkit Classic / CraftBukkit 1.2.5, the `protect:` section of `plugins/Essentials/config.yml` contains a blacklist and physics toggles that can override vanilla behavior.

Item IDs used in that era (and documented in the config itself):

- `10` = lava
- `11` = still lava
- `46` = TNT
- `327` = lava bucket

### Blacklist (blocks placement and use)

Under `protect.blacklist`:

```yaml
blacklist:
  placement: 10,11,46,327   # lava, still lava, TNT, lava bucket
  usage: 327                 # lava bucket
```

When these numbers are present:

- Players cannot place TNT (`46`).
- Lava placed from a bucket disappears (`327` blocked for both placement and usage; `10`/`11` also blocked).
- This applies even in wilderness and is independent of Towny or WorldGuard settings.

To restore vanilla placement, clear the lists:

```yaml
blacklist:
  placement:
  usage:
```

Then `/ess reload` (or restart).

### Fire spread

Under `protect.prevent`, the key is named so that `true` **prevents** the action:

```yaml
prevent:
  fire-spread: true          # true = fire does not spread
  lava-fire-spread: true     # true = lava does not start fires
```

To allow vanilla fire spread (including onto leaves) and lava-started fires, set both to `false`.

Related toggles in the same section:

- `tnt-explosion: true` prevents TNT from damaging blocks.
- `flint-fire: true` can affect flint-and-steel behavior.

After editing, run `/ess reload` or restart. These settings are independent of the Towny world `.txt` `firespread` flag and of WorldGuard’s global config. <br>
There are no Essentials commands that rewrite the blacklist or prevent.* values; edit the file and reload. See the Essentials section of [Commands explored for Tekkit Classic / Towny restore](../commands.md) for other admin commands.

## Fabric (such as Tekxit 4)

On Fabric servers (Tekxit 4 is Minecraft 1.19.2 Fabric) there is no Bukkit `plugins` folder. Mods go in the `mods/` directory. <br>
First-time group and permission setup is in [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md). <br>
Everyday player and moderator commands are in [Player commands (non-OP)](../player-commands.md) and [Commands explored for Tekkit Classic / Towny restore](../commands.md).

### LuckPerms

1. Download **LuckPerms-Fabric-5.4.46.jar** (the 1.19.2 build) from
   https://modrinth.com/plugin/luckperms/version/v5.4.46-fabric
   (or the matching CurseForge file).
2. Place it in the server’s `mods/` folder.
3. Restart the server.

LuckPerms changes (groups, permissions, prefixes) are done with commands and take effect immediately (or after `/lp sync`). There is no config file that must be edited for normal group setup. See [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md) and the LuckPerms section of [Commands explored for Tekkit Classic / Towny restore](../commands.md).

### Essential Permissions

Essential Permissions adds permission checks to vanilla features so LuckPerms groups can bypass them (operators always bypass).

1. Download **vanilla-permissions-0.2.0+1.19.2.jar** from
   https://legacy.curseforge.com/minecraft/mc-mods/essential-permissions/files/4538609
2. Place it in the server’s `mods/` folder.
3. Restart the server.

After install, grant the spawn-protection bypass to the member group (higher groups inherit it):

```
lp group member permission set minecraft.bypass.spawn-protection true
```

There is no config file to edit and no reload command. Permission grants are done with LuckPerms commands (see [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md) and [Commands explored for Tekkit Classic / Towny restore](../commands.md)).

### Essential Commands (TPA)

Server-side mod that adds `/tpa`, `/tpahere`, `/tpaccept`, and `/tpdeny`.

1. Download **0.33.2-mc1.19.2** from
   https://modrinth.com/mod/essential-commands/version/G1pSbE8U
2. Place it in the server’s `mods/` folder.
3. Restart once so it generates `config/EssentialCommands.properties`.
4. In that file set:
   ```
   use_permissions_api=true
   ```
5. Restart again (or run `/essentialcommands config reload`). <br>
There is no command that sets `use_permissions_api`; edit the properties file and reload. Permission grants are done with LuckPerms commands (see [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md) and [Commands explored for Tekkit Classic / Towny restore](../commands.md)).

Grant the commands to the member group (higher groups inherit them).
Guests (default group) can accept or deny but cannot start a request:

```
lp group member permission set essentialcommands.tpa true
lp group member permission set essentialcommands.tpahere true
lp group member permission set essentialcommands.tpaccept true
lp group member permission set essentialcommands.tpdeny true

lp group default permission set essentialcommands.tpaccept true
lp group default permission set essentialcommands.tpdeny true
```

### StyledChat prefixes

The `%luckperms:prefix%` placeholder requires the LuckPerms Fabric PlaceholderAPI Hook. For Minecraft 1.19.2 the official CI no longer serves the old build; a working copy is available from the personal archive at https://keesmand.dev/minecraft/downloads/placeholder-hook/ (Arno Keesman, author of the common StyledChat + LuckPerms guides). Place the jar in the mods folder and restart. An alternative that needs no extra jar is documented in [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md#chat-prefixes).


Edit `config/styled-chat.json` so the default style uses the LuckPerms prefix:

```json
"default": {
  "display_name": "%luckperms:prefix%${default}",
  "message_formats": {
    "chat": "<${display_name}> ${message}",
```

(If the chat line still says `<${player}>`, change it to `<${display_name}>`.)
Save and run `/styledchat reload` (or restart).

Set the prefixes with LuckPerms (change these any time later; no further JSON edit needed):

```
lp group default meta setprefix "<gray>Guest </gray>"
lp group member meta setprefix ""
lp group builder meta setprefix "<blue>[B] </blue>"
lp group moderator meta setprefix "<gold>[M] </gold>"
```

Empty prefix on `member` means no tag. Higher groups override lower ones because of inheritance weights.

### Vanilla spawn protection

Set a large radius in `server.properties` so guests cannot build near world spawn:

```
spawn-protection=4096
```

This is a square of 4096 blocks in each direction from the world spawn point (total size 8193 × 8193 blocks). <br>
The server only reads this value at startup; a restart is required after changing it. There is no in-game command that changes `spawn-protection`. <br>
Operators always bypass it. With Essential Permissions installed, the `minecraft.bypass.spawn-protection` permission (granted to `member` above) also bypasses it for non-operators. <br>
Guests (the default group) cannot build inside this radius. See [Minecraft server.properties](mc-settings.md) for other `server.properties` options.

### Oh My, Meteors!

Tekxit 4 includes Oh My, Meteors! (Fabric 1.19.2 build). Full player notes are in [Oh My, Meteors! (Tekxit 4)](../Oh-My-Meteors.md). <br>
Config file: `config/ohmymeteors/ohmymeteors_config.yml`. After editing, run `/omm config reload` (or restart).

Recommended settings to stop block destruction while still generating Meteoric Rock structures (and therefore Meteoric Chunks):

```yml
meteor_griefing:false
meteor_structure:true
scatter_meteor_griefing:false
scatter_meteor_structure:true
```

- `meteor_griefing:false` stops meteors from destroying blocks on impact. <br>
- `meteor_structure:true` keeps the structure (Meteoric Rock) so the resource benefit remains. <br>
- The matching scatter options do the same for fragments from larger meteors.

`spawn_fire_with_meteor` is separate. Even with griefing off, if it is `true` the mod still places fire blocks on impact. Those fire blocks can then spread and burn flammable blocks normally. Set `spawn_fire_with_meteor:false` if you want no fire either. <br>

Do **not** use `/omm config preset no_griefing` if you want the ore. That preset also sets `meteor_structure:false` and removes the structures. <br>
There is no in-game command that sets these individual options; edit the file and reload with `/omm config reload`. <br>
Optional: set `only_replace_air:true` so structures prefer air, or lower `explosion_power_multiplier` for milder impacts. Claims (including OpenPAC) can also block meteors in protected areas. Full notes are in [Oh My, Meteors! (Tekxit 4)](../Oh-My-Meteors.md).

## Open Parties and Claims

### OpenPAC 0.33.0

OpenPAC settings shown below are applied with commands (there is no config file to edit for these options). Changes take effect immediately. See the OpenPAC section of [Commands explored for Tekkit Classic / Towny restore](../commands.md) and [Player commands (non-OP)](../player-commands.md).


(This section assumes you have installed LuckPerms)

Tekxit 4 includes Open Parties and Claims 0.33.0. Commands use the short form `/oclaims` and `/oparties`. <br>
First-time group and permission setup is in [LuckPerms on Tekxit 4 (Fabric 1.19.2)](LuckPerms.md).

To protect the spawn build itself (separate from the large vanilla radius), claim a 64-block radius as a server claim:

```
/oclaims server-claim-mode
/oclaims server claim -64 -64 64 64
/oclaims server-claim-mode
```

(Or stand in each chunk and run `/oclaims server claim`.)

Only the builder group (and groups that inherit from it, such as moderator) can work inside this claim, and only after toggling admin mode. Grant the permission:

```
lp group builder permission set xaero.pac_claims_admin_mode true
```

Builders then run `/oclaims admin-mode` once per login. The player-facing toggle is in [Player commands (non-OP)](../player-commands.md).

### Allow doors and pressure plates in the spawn claim

Members (and everyone else) should still be able to open doors and use pressure plates inside the server claim without admin mode. After the claim is created, set these OpenPAC exception options to `E` (Everyone):

```
/opac server-claims-config set claims.protection.exceptions.groups.block.interact.Doors E
/opac server-claims-config set claims.protection.exceptions.platesByPlayers E
```

- `Doors` covers doors, fence gates, and trapdoors.
- `platesByPlayers` covers pressure plates triggered by players.

Values for these options are letters: `N` (Nobody), `P` (Party), `A` (Allies), `E` (Everyone). <br>
Confirm with:

```
/opac server-claims-config get claims.protection.exceptions.groups.block.interact.Doors
/opac server-claims-config get claims.protection.exceptions.platesByPlayers
```

If an option key is rejected, type the path up to the last dot and press Tab to see the exact names for this version.




### Unclaiming server claims

Server claims left behind after a claim command can be removed from the console (no leading `/`). Specify the dimension and the two diagonal corners in block coordinates:

```
oclaims server unclaim in minecraft:overworld -84 49 55 -22
```

If the command still refuses, append `anyway`:

```
oclaims server unclaim in minecraft:overworld -84 49 55 -22 anyway
```

Claims are chunk-aligned, so expand the box slightly if red areas remain at the edges (for example `-96 64 64 -32`) and run it again.
Afterward, stand in the area in-game and run `/oclaims info` to confirm no claim is present.
The in-game equivalent (with a player who has the permission) is:

```
/oclaims server-claim-mode
/oclaims server unclaim -84 49 55 -22
/oclaims server-claim-mode
```

