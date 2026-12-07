# Player commands (non-OP)

Commands available to regular players. <br>
Placeholders use `<angle brackets>`.

Admin / OP commands are in [commands.md](https://github.com/Hierosoft/nomcproxy/blob/main/commands.md). <br>
Setup and plugin settings are in [install-on-target-only/settings-files.md](https://github.com/Hierosoft/nomcproxy/blob/main/install-on-target-only/settings-files.md).

## Fabric daily use (Tekxit 4)

These commands assume the server owner has finished the setup in [install-on-target-only/settings-files.md#fabric-such-as-tekxit-4](https://github.com/Hierosoft/nomcproxy/blob/main/install-on-target-only/settings-files.md#fabric-such-as-tekxit-4) and [install-on-target-only/LuckPerms.md](https://github.com/Hierosoft/nomcproxy/blob/main/install-on-target-only/LuckPerms.md).

### Member (and higher)

Teleport request (Essential Commands):

```
/tpa <player>
/tpahere <player>
/tpaccept
/tpdeny
```

### Moderator

Assign a player to a group:

```
/lp user <playername> parent set <group>
```

Example: `/lp user Steve parent set member`

Remove a player from members (reverts them to Guest):

```
/lp user <playername> parent set default
```

### Builder

(also applies to moderator)

Toggle OpenPAC admin mode so you can work on the protected spawn build:

```
/oclaims admin-mode
```

Run the same command again to turn it off. <br>
Admin mode does not persist across logins; run it once after each join.

## Jobs (professions)

View available jobs:

```
/jobs browse
```

Join a job (job names are case-sensitive; common ones include Miner, Hunter, Lumberjack, Farmer, Brewer, Weaponsmith):

```
/jobs join <job>
```

Leave a job:

```
/jobs leave <job>
```

See what a job pays for (actions such as break, place, or kill):

```
/jobs info <job>
/jobs info <job> <break|place|kill>
```

View your current job levels and experience:

```
/jobs stats
```

## Towny (basic)

See the map of claims around you:

```
/towny map
```

Check the town or plot you are standing in:

```
/town here
/plot
```

See your own resident information:

```
/res
```

### Joining a town

In this Towny 0.82 setup the working way for a mayor (or assistant) to add a player is:

```
/towny add <player>
```

(or `/town add <player>`). <br>
The player then accepts with:

```
/accept
```

`/towny invite` reports that the invite is not registered and does not work. <br>
Use the full `/town` or `/towny` form; the short `/t` alias is often intercepted by the Citizens NPC plugin.

### Taxes

Joining a town does not charge you immediately. <br>
Town taxes (if the mayor has set any) are collected once per Towny day (default 24 real hours) from resident balances into the town bank. <br>
Check the next collection with `/towny time` and your own taxes with `/res tax`.

To turn taxes off for your town, the mayor (or assistant) sets them to zero:

```
/town set taxes 0
```

(You can also switch between flat and percentage with `/town toggle taxpercent`.) <br>
Server-wide daily taxes can be disabled in the Towny config (`daily_taxes: false`), but that requires a config edit and `/ta reload`.

## Essentials homes

Teleport to your home:
```
/home
```

Teleport to the special bed home (set by right-clicking a bed):

```
/home bed
```

List your homes:

```
/homes
```

In the Tekkit Classic / 1.2.5 Essentials version, right-clicking a bed sets only the special named home `bed`. <br>
Plain `/home` uses the location set by `/sethome`. See the notes in [install-on-target-only/settings-files.md](https://github.com/Hierosoft/nomcproxy/blob/main/install-on-target-only/settings-files.md) for how the server is configured (PermissionsEx) so that beds are the intended way to set a home.

## Lockette

Lock a chest: hold a sign and right-click the chest. The sign becomes:

```
[Private]
<your name>
```

Add another player to an existing lock (right-click the sign first):
```
/lockette <line> <player>
```

`<line>` is 3 or 4 on the first sign (line 2 is the owner). <br>
For more than two extra players, place a second sign (it becomes `[More Users]`) and use the same command on that sign.

Remove a name from a line:

```
/lockette <line>
```

## Other

Many other actions (building in claimed plots, using doors, etc.) depend on Towny permissions and do not require chat commands.
