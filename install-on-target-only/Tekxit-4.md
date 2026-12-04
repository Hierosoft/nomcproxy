# Tekxit 4 (Official) on Pterodactyl

Tekxit 4 is a Fabric modpack for Minecraft 1.19.2 (tech + adventure). <br>
This page covers installing the official server pack on the private server via Pterodactyl. <br>
Players install the matching version in the Technic Launcher.

## Requirements

- Pterodactyl with a Minecraft nest
- Docker image: **Java 17** (`ghcr.io/pterodactyl/yolks:java_17`)
- Recommended RAM: **8 GB** for ~5 players with automation (factories, AE2, chunk-loaded mining). <br>
  Light play can use 6 GB; heavy automation may need 10 GB+.
- Leave the OOM Killer **enabled** (default).
- Optional: 2–4 GB host swap as a safety net only (do not rely on it).

## Automation available in the pack

Tech Reborn, Create, Applied Energistics 2, Alloy Forgery, Industrial Revolution (indrev), fabric-quarry, ComputerCraft turtles, and chunk loaders. <br>
There is no classic BuildCraft quarry; use the options above instead.

## Steps

1. **Download the server pack**  
   Go to https://tekxit.lol/ → Tekxit 4 → download the **server** zip for the current version (example: `20.4.4Tekxit4Server.zip`).

2. **Extract it**  
   Unzip so you have a folder containing `mods/`, `config/`, `Fab_Serv_LaunchWithBatOrSh.jar`, `ServerLinux.sh`, etc.  
   (Do not use the client zip.)

3. **Import the Fabric egg** (if not already present)  
   Download from https://eggs.pterodactyl.io/egg/games-fabric and import under Admin → Nests.  
   No edits to the egg JSON are required.

4. **Create the server**  
   - Egg: Fabric  
   - Docker image: **Java 17**  
   - Variables:  
     - `MC_VERSION` = `1.19.2`  
     - `LOADER_VERSION` = `0.20.1` (exact version shipped in the pack)  
     - `FABRIC_VERSION` = `latest`  
     - `SERVER_JARFILE` = `Fab_Serv_LaunchWithBatOrSh.jar`  
   - RAM: **8 GB** (or as chosen above)  
   - Assign an allocation/port  
   - Check **Skip Egg Install Script** if available (or let it run and overwrite)

5. **Upload the files**  
   In the server File Manager (or via SFTP), delete any default files, then upload the **full contents** of the extracted server folder into the server root.

6. **Startup command**  
   On the Startup tab set:
   ```
   java -Xms128M -Xmx$(({{SERVER_MEMORY}}-1024))M -jar {{SERVER_JARFILE}} nogui
   ```
   This leaves a small buffer so the OOM killer is less likely to trigger.

7. **Start the server**  
   Accept the EULA if prompted (`eula=true`). First boot can take several minutes.

8. **Connect**  
   Players install the exact same Tekxit 4 version in the Technic Launcher and connect with the server IP/port (or the nomcproxy hostname).

## Notes

- The official server pack already contains Fabric loader 0.20.1 and all required mods/configs.  
  Replacing the egg’s files with the pack is the reliable method.
- The included `ServerLinux.sh` hardcodes `-Xmx4G`; the startup command above is preferred so Pterodactyl controls memory.
- After changes to `server.properties` or configs, restart the server.  
  See [mc-settings.md](mc-settings.md) for general `server.properties` options. <br>
For groups and permissions see [LuckPerms.md](LuckPerms.md). <br>
For players coming from classic Tekkit / Hexxit see [Tekxit-4-for-classic-players.md](Tekxit-4-for-classic-players.md).
