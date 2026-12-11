# Agent instructions for nomcproxy

This directory contains a small, reusable Python module that generates and
maintains an nginx or Angie stream reverse-proxy configuration.

## Files

- `nomcproxy.py` — module with functions `apply_target_server`, `is_dynamic_address`,
  `is_wan_hostname`, `write_conf`, `get_wan_ip`, `assert_not_self`, etc.
  Shared paths (`SETTINGS_PATH`, `PRIVATE_SERVER_MD_PATH`, Discord loop paths, etc.)
  live here. Also used by the installers.
- `install.py` — root-only installer. Takes `--target-server HOSTNAME_OR_IP`
  (hostname or IPv4 of the private Minecraft server). Hostnames are written
  with a `resolver` + variable so Angie/nginx re-resolves them (no cron).
  Optional `--pterodactyl --pterodactyl-domain DOMAIN` adds the panel vhost.
  Removes any obsolete `/etc/cron.d/nomcproxy` if present.
- `install-on-target-only/install-pterodactyl-instead.py` — optional Pterodactyl
  setup for the private server. Requires `--vanilla` or `--blightfall`.
  Uses atypical panel port 8443. After it runs, the public proxy installer
  must be re-run with `--pterodactyl` so port 443 on the proxy forwards to it.
- `setup-minestat-discord-loop.py` / `minestat-discord-loop.py` — optional
  Discord status loop (proxy only).
- `moremc/` — package of additional Minecraft utilities. Module filenames use neither hyphens nor underscores (`mcuser.py`, `mcinstance.py`, `mcworld.py`, `mcdimension.py`, `mcplugin.py`, `modsearch.py`). Classes include `McInstance`, `McWorld`, `McDimension`, `McPluginJar`. `modsearch.py` provides text and JAR search helpers. Optional dependency: `nbtlib`. Launchers in `scripts/` are hyphenated thin wrappers: `rename-mc-user`, `check-plugin-version`, `search-modpack`.
  `McInstance.rename_user` refuses to run if common lock files (`server.lock`, `session.lock`) are present. Pass `remove_locks=True` (CLI `--remove-locks`) only when the server is confirmed stopped and locks are stale. A note is printed if Pterodactyl/Wings is detected on the machine. The script advises running as the user that owns the server files.
- `scripts/` — runnable launchers (hyphenated, no `.py` extension). Each inserts the repo root on `sys.path` then imports from `moremc`.
- `public/` — player and server documentation tree (see `public/index.md`). Markdown formerly in the repo root and `install-on-target-only/*.md` lives here.
- `azuriom-plugin/` — Azuriom plugin (`nomcproxy-docs`) with an admin button that clones/pulls the repo into `storage/app/nomcproxy-docs` and syncs `public/` into core Pages. Additional buttons set or append the index content as the home message (idempotent). Relative Markdown links are rewritten to page URLs. No cron or setup script.
- `public/player/`, `public/server/`, and related files (`commands.md`, `player-commands.md`, `player-help*.md`, `Tekxit-4*.md`, `dynmap.md`, `discord.md`, `install-on-target-only/settings-files.md`, `mc-settings.md`, `server.md`, `Tekxit-4-Server.md`, `second-wings-node.md`) — documentation.

## Conventions

- `get_wan_ip()` queries external endpoints to discover this machine's public
  WAN address. `assert_not_self()` is called for the target; if the
  resolved/given IP matches the local WAN IP an error is raised explaining
  that the proxy must point at a *different* server.
- Stream configuration is written to `/etc/nginx/conf.d/nomcproxy-minecraft.conf`
  or `/etc/angie/conf.d/nomcproxy-minecraft.conf` (and related files) depending
  on which service is active.
- The generated conf must be included at the top level of the main server
  config (outside any `http {}` block).
- Logs go to `/var/log/nomcproxy.log` and stderr.
- Settings are stored in `/etc/nomcproxy/settings.json`.
- The old cron-based dynamic mode has been removed; dynamic hostnames are
  re-resolved by the web server itself.

## When modifying

- Keep the module importable; the installer relies on `import nomcproxy`.
- Do not introduce external dependencies.
- Proxy scripts refuse if `/opt/minecraft/server.md` exists.
- Target scripts refuse if a nomcproxy conf exists in nginx/Angie conf.d.
- The Discord status loop and its venv belong only on the proxy.
- Dynmap HTTPS is terminated only on the proxy.
- Never include private information in documentation, code comments, examples, or commit messages. In particular, do not record the private server’s dynamic IP, dynamic DNS hostname, home network details, or any other identifier that could locate the private server. Use generic placeholders (for example `example.com`, `192.168.1.10`) and describe the pattern, not the real value.
- When the user asks for AGENTS.md, provide it as an attachment (not inline in chat).

## Documentation conventions

- Markdown files end with a newline and contain no trailing whitespace.
- Hard line breaks use an explicit `<br>` tag instead of trailing spaces.
- `player-commands.md` and other docs link to pages with the target page's title as the visible text (wiki-style), not a filename. Relative paths and GitHub URLs are both used; the Azuriom sync rewrites either to page slugs.
- Cross-references exist between `commands.md`, `player-commands.md`,
  `settings-files.md`, `dynmap.md`, and `mc-settings.md`.
- Recipe grids are the recipe. Do not narrate the arrangement when the grid already shows it (do not write "6 sticks in two vertical columns"). Keep notes the grid does not show: behavior, version differences, output count, and whether a craft is shapeless.
- When an emoji's own picture is the item, use that emoji as-is. Yarn (🧶, U+1F9F6) is string. A pencil (✏️) is a stick. Keep the full glyph whenever the foreground detail is what makes it recognizable.
- When several items are the same shape and the game mainly changes the color, draw one base character as a tinted silhouette (flat color, surface detail removed). Every glyph, tinted or not, is a `<span class="mc-emoji">`. In a recipe cell that span is `font-size: 3.3rem; position: relative; top: -0.1rem` so the picture is centered and the bottom is not clipped. Ingots use `top: 0.2rem`. Tinted ones add `mc-sil` and a tint class on that same span: `color: transparent; text-shadow: 0 0 0 <tint>;` (https://codepen.io/bramus/pen/gwvOLY). Do not put the tint on a background, and do not run the glyph through a brightness filter. Bases: 🥡 (U+1F961) flipped upside down and scaled to 50% height (`mc-ingot`, `transform: scale(-1, -0.5)`) for an ingot only, including refined iron and nether brick (not for a nugget); 💧 (U+1F4A7) flipped upside down (`mc-nugget`, `transform: scale(-1, -1)`, https://www.geeksforgeeks.org/css/flip-the-text-using-css/) for a nugget, at a smaller size; 🗻 (U+1F5FB) scaled to 75% width (`mc-dust`, `transform: scaleX(0.75)`) for a dust or powder pile, including the covalence dusts, redstone, and glowstone dust; 📦 (U+1F4E6) for a solid block, including a nether brick block; 🧊 (U+1F9CA) for a cobbled block (cobblestone and any cobbled block-style item, still tinted). Tint each variant to its in-game color. Identity is the base plus the tint.
- A shaped recipe that is two full rows sits on the bottom of the 3×3, blank row on top, when that shift still crafts, so the grid looks grounded.
- A furnace-style recipe is one row: one input cell, a borderless right-arrow cell (`mc-arrow`, ➡️), then the output cell. An Alloy Forge recipe is the same row with one cell per input before the arrow. A second row is all borderless `mc-fuel` cells, with 🔥 in the first cell. The grid does not show the count; put the yield in a short note after it.
- Our pages call the pack Tekxit 4. Do not title a page or a link “Tekxit 4 (Official)”. That name belongs to the launcher and the pack site, not to this project.
- A cobbled block (cobblestone and any cobbled block-style item, not a solid block such as metal, planks, or bricks) is the tinted ice cube 🧊 (U+1F9CA), not the box. Other blocks stay 📦.
- Flint is the untinted rock 🪨 (U+1FAA8). Coal is the same rock, tinted about 10% gray (`mc-coal`, `#1a1a1a`).
- An electronic circuit is the white square ⬜ (U+25FB) at 50% height (`mc-circuit`, `transform: scaleY(0.5)`, a 2:1 ratio).
- A wiki link on a grid glyph or a key name is an `<a class="mc-item">`. It must not add an underline, a link color, or anything else that changes the untinted or tinted glyph. Electronic Circuit links to https://tekkitclassic.fandom.com/wiki/Electronic_Circuit. Machine Block links to https://tekkitclassic.fandom.com/wiki/Machine_Block.
- Check a recipe against that version's wiki, or against a recipe dump from the jar. If the relevant wiki does not list it, write it on the matching mod page (or add one) and say it came from the dump.

## Minecraft context (Tekkit Classic / 1.2.5 era)

The restore documented in the markdown files targets an older Bukkit stack:
- Towny 0.82 (town blocks are 16×16 chunks full height; `/t` is often intercepted by Citizens; `/town buy bonus` frequently returns 0 for $0 after a prior `max_purchased_blocks: '-1'` — use `/ta givebonus`; only `/ta reload` works; join flow is `/towny add <player>` then `/accept`, not `/towny invite`)
- Jobs (phrstbrn version, SQLite storage)
- PermissionsEx (recommended for 1.2.5; GroupManager is an optional alternative)
- WorldGuard, Lockette, Dynmap, AutoMessage (ZavAutoMessager is an alternative with known config pitfalls)
- Dynmap-Towny (no dedicated reload; update interval in `plugins/Dynmap-Towny/config.yml`; force redraw with `/dynmap reload`)
- Citizens 1.2 (NPC plugin; intercepts short `/t` alias so Towny commands must use full `/town`; select NPC first for most commands)

Admin commands are in `commands.md`; player commands are in `player-commands.md`;
plugin settings and PermissionsEx (with GroupManager as an alternative) are in
`install-on-target-only/settings-files.md`. Dynmap setup and Dynmap-Towny overlay notes
are in `dynmap.md`. <br>
Essentials bed-home behavior (special `bed` home vs `/sethome`) and the PermissionsEx nodes used to make beds the only home method are also documented there.

GitHub: https://github.com/Hierosoft/nomcproxy
