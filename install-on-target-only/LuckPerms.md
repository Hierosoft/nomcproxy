# LuckPerms on Tekxit 4 (Fabric 1.19.2)

LuckPerms provides groups and permissions on the Tekxit 4 server. <br>
Essentials is Bukkit/Spigot only and is not used. <br>
New players join as Guest (the `default` group) without a whitelist.

## Moderator Instructions

To assign a player to a group:

```
/lp user <playername> parent set <group>
```

Example: `/lp user Steve parent set member`

## Op Instructions

To make someone a moderator (run from console or as op):

```
lp user <playername> parent set moderator
```

## Install

1. Download **LuckPerms-Fabric-5.4.46.jar** (the 1.19.2 build) from  
   https://modrinth.com/plugin/luckperms/version/v5.4.46-fabric  
   (or the matching CurseForge file).
2. Upload it to the server’s `mods/` folder.
3. Restart the server.

**Fabric limitation:**  
Vanilla commands (`/gamemode`, `/tp`, etc.) are not permission-checked by default on Fabric. <br>
LuckPerms mainly controls commands from mods that implement the Fabric Permissions API. <br>
For pure vanilla command control an extra mod (e.g. Player Roles) is required.

## Default group

LuckPerms has exactly one built-in group: `default`.

- Every new player is automatically placed in `default`.
- The internal name cannot be changed or deleted.
- Display name can be changed (used below as “Guest”).

Check groups:

```
lp listgroups
lp group default info
lp user <playername> info
```

## Groups used on this server

| Group | Purpose |
|-------|---------|
| `default` (display: Guest) | Everyone who joins |
| `member` | Regular trusted players |
| `moderator` | Same as Member + ability to assign players to groups |

The server owner stays in `member` and uses the Pterodactyl console for all other admin work.

## Setup commands

Run from the server console (or as an operator):

```
lp group default setdisplayname Guest

lp creategroup member
lp creategroup moderator

lp group member parent add default
lp group moderator parent add member

lp group member setweight 10
lp group moderator setweight 20

lp group moderator permission set luckperms.user.parent.set true
lp group moderator permission set luckperms.user.parent.add true
lp group moderator permission set luckperms.user.parent.remove true
lp group moderator permission set luckperms.group.listmembers true
lp group moderator permission set luckperms.user.info true
```

## Assign players

```
lp user <playername> parent set member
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
