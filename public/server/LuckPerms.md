# LuckPerms on Tekxit 4 (Fabric 1.19.2)

LuckPerms provides groups and permissions on the Tekxit 4 server. <br>
Essentials is Bukkit/Spigot only and is not used. <br>
New players join as Guest (the `default` group) without a whitelist.

Install steps for LuckPerms, Essential Permissions, Essential Commands (TPA), StyledChat prefixes, and the vanilla spawn-protection radius are in [Plugin configuration files](settings-files.md#fabric-such-as-tekxit-4). <br>
Everyday player and moderator commands are in [Player commands (non-OP)](../player-commands.md) and [Commands explored for Tekkit Classic / Towny restore](../commands.md).

## Groups used on this server

| Group | Purpose |
|-------|---------|
| `default` (display: Guest) | Everyone who joins |
| `member` | Regular trusted players; can bypass the large vanilla spawn-protection radius and use TPA |
| `builder` | Same as member + can work on the OpenPAC spawn-build claim after toggling admin mode |
| `moderator` | Same as builder + ability to assign players to groups |

The server owner stays in `member` and uses the Pterodactyl console for all other admin work. <br>
Inheritance: `moderator` → `builder` → `member` → `default`.

## Setup commands

Run from the server console (or as an operator):

```
lp group default setdisplayname Guest

lp creategroup member
lp creategroup builder
lp creategroup moderator

lp group member parent add default
lp group builder parent add member
lp group moderator parent add builder

lp group member setweight 10
lp group builder setweight 15
lp group moderator setweight 20

lp group member permission set minecraft.bypass.spawn-protection true
lp group builder permission set xaero.pac_claims_admin_mode true

lp group member permission set essentialcommands.tpa true
lp group member permission set essentialcommands.tpahere true
lp group member permission set essentialcommands.tpaccept true
lp group member permission set essentialcommands.tpdeny true

lp group default permission set essentialcommands.tpaccept true
lp group default permission set essentialcommands.tpdeny true

lp group moderator permission set luckperms.user.parent.set true
lp group moderator permission set luckperms.user.parent.add true
lp group moderator permission set luckperms.user.parent.remove true
lp group moderator permission set luckperms.group.listmembers true
lp group moderator permission set luckperms.user.info true
```

## Chat prefixes

**Alternative (no extra jar):** StyledChat can hardcode prefixes per group using permission styles instead of the LuckPerms placeholder. Edit `config/styled-chat.json` and replace the empty `"styles": []` (or add to the array) with:

```json
"styles": [
  {
    "require": { "type": "permission", "permission": "group.moderator" },
    "display_name": "<gold>[M] </gold>${default}"
  },
  {
    "require": { "type": "permission", "permission": "group.builder" },
    "display_name": "<blue>[B] </blue>${default}"
  },
  {
    "require": { "type": "permission", "permission": "group.member" },
    "display_name": "${default}"
  },
  {
    "require": { "type": "permission", "permission": "group.default" },
    "display_name": "<gray>Guest </gray>${default}"
  }
]
```

Then run `/styledchat reload`. Higher groups are listed first so they match before lower ones. With this method you do not need the LuckPerms Fabric PlaceholderAPI Hook or `%luckperms:prefix%` in the default style.


After the StyledChat change in [Plugin configuration files](settings-files.md#styledchat-prefixes), set prefixes with:

```
lp group default meta setprefix "<gray>Guest </gray>"
lp group member meta setprefix ""
lp group builder meta setprefix "<blue>[B] </blue>"
lp group moderator meta setprefix "<gold>[M] </gold>"
```

Change these any time later with the same commands; no further JSON edit is needed.

## Assign players

```
lp user <playername> parent set member
lp user <playername> parent set builder
lp user <moderatorname> parent set moderator
```

`parent set` replaces existing groups; `parent add` adds while keeping others.

## Useful commands

| Command | What it does |
|---------|--------------|
| `lp listgroups` | List all groups |
| `lp group <group> info` | Group details and permissions |
| `lp user <player> info` | Player’s groups and permissions |
| `lp user <player> parent set <group>` | Put player in that group only |
| `lp user <player> parent add <group>` | Add player to group |
| `lp user <player> parent remove <group>` | Remove player from group |
| `lp editor` | Open web editor (paste the returned command after saving) |

After changes, permissions apply immediately (no restart required).

## Notes

**Fabric limitation:**
Vanilla commands (`/gamemode`, `/tp`, etc.) are not permission-checked by default on Fabric. <br>
LuckPerms mainly controls commands from mods that implement the Fabric Permissions API. <br>
For pure vanilla command control an extra mod (e.g. Player Roles) is required. <br>
Non-op players cannot run those commands unless such a mod is installed and permissions are granted.

LuckPerms has exactly one built-in group: `default`.

- Every new player is automatically placed in `default`.
- The internal name cannot be changed or deleted.
- Display name can be changed (used above as “Guest”).

Check groups:

```
lp listgroups
lp group default info
lp user <playername> info
```
