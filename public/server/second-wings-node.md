# Second Wings node (additional machine)

Use a second physical machine as an extra Pterodactyl Wings node when the first machine does not have enough RAM for a heavy pack (for example Tekxit 4 at 8–12 GB). <br>
The Panel stays on the first machine. Only Wings runs on the second machine. <br>
Both machines stay on the private LAN. The public VPS (Angie/nginx stream) continues to hide the home address.

## Requirements

- Second machine on the same LAN, with enough RAM for the intended server.
- Docker installed and running on the second machine.
- Existing Panel + Wings on the first machine (see [install-pterodactyl-instead.py](install-pterodactyl-instead.py)).
- Free TCP ports on the public VPS for the second daemon and SFTP (do not reuse the first node’s ports).
- Router port forwards from the public side to the second machine’s LAN address.

## Port plan (example)

| Purpose | First node | Second node |
|---------|------------|-------------|
| Wings daemon | 8080 | 8082 (or any free port) |
| SFTP | 2022 | 2023 |
| Minecraft | 25565–25567 | 25568 (or next free) |

Check that the chosen daemon port is free on the VPS (`ss -tlnp`). <br>
A local service already bound to 127.0.0.1 on that port will still block a stream listener on 0.0.0.0.

## 1. Install Docker and Wings on the second machine

```bash
curl -fsSL https://get.docker.com | sh
systemctl enable --now docker
```

Install Wings the same way as the first node (binary + systemd unit). <br>
Do **not** install the Panel on the second machine.

## 2. Create the node in the Panel

Admin → Nodes → New Node:

- Name: Second Server (or any label)
- Location: a new location (for example “Second”)
- FQDN: the same node hostname used by the first node, or a dedicated one
- Behind Proxy: Yes
- Communicate Over SSL: Yes
- Daemon Port: the free port chosen above (example 8082)
- SFTP Port: 2023

Add an allocation for the Minecraft port (example 25568) with the public hostname as the IP alias.

## 3. Configure Wings on the second machine

```bash
wings configure --panel-url https://PANEL_HOST --token TOKEN --node NODE_ID
```

Use the public Panel URL (no extra port if the proxy already terminates HTTPS).

Edit `/etc/pterodactyl/config.yml`:

```yaml
api:
  host: 0.0.0.0
  port: 8082
  ssl:
    enabled: true
    cert: /etc/pterodactyl/ssl/fullchain.pem
    key: /etc/pterodactyl/ssl/privkey.pem
  upload_limit: 100
```

Copy the certificate and key from the first machine (or from the existing cert store) into `/etc/pterodactyl/ssl/` and set permissions:

```bash
chmod 644 /etc/pterodactyl/ssl/fullchain.pem
chmod 600 /etc/pterodactyl/ssl/privkey.pem
```

Optional daily sync (root SSH key from second machine to first):

```bash
# /etc/cron.d/sync-pterodactyl-ssl
15 3 * * * root scp -i /root/.ssh/id_to_first root@FIRST_LAN_IP:/etc/pterodactyl/ssl/fullchain.pem /etc/pterodactyl/ssl/ && scp -i /root/.ssh/id_to_first root@FIRST_LAN_IP:/etc/pterodactyl/ssl/privkey.pem /etc/pterodactyl/ssl/ && chmod 644 /etc/pterodactyl/ssl/fullchain.pem && chmod 600 /etc/pterodactyl/ssl/privkey.pem && systemctl reload-or-restart wings
```

```bash
systemctl enable --now wings
```

## 4. Proxy stream blocks (VPS)

Add a stream file for the second daemon (example port 8082). <br>
Listen on `0.0.0.0` and proxy to the private dynamic hostname on the same port:

```nginx
# /etc/angie/stream.d/nomcproxy-wings-second-machine.conf
server {
    listen 0.0.0.0:8082;
    resolver 1.1.1.1 8.8.8.8 valid=30s;
    set $node2_wings PRIVATE_DYNAMIC_HOST;
    proxy_pass $node2_wings:8082;
    proxy_timeout 10m;
    proxy_connect_timeout 5s;
}
```

Add a matching SFTP stream on 2023 if you want the file manager from outside. <br>
Add a Minecraft stream for the second server’s port (example 25568) the same way the existing Minecraft streams are written.

```bash
angie -t && systemctl reload angie
```

## 5. Router forwards

Forward the public ports to the second machine’s LAN address:

- Daemon port (example 8082) → second machine:8082
- SFTP port (example 2023) → second machine:2023
- Minecraft port (example 25568) → second machine:25568

Allow the same ports in the second machine’s firewall if one is active (`ufw allow 8082/tcp`, etc.).

## 6. Confirm the node is green

```bash
# on the VPS
curl -k https://127.0.0.1:8082/api/system
# expected: JSON 401 (no token) — means the daemon is reachable
```

Refresh the node page in the Panel. The heart should be green.

## 7. Create a server on the new node

Admin → Servers → New Server:

- Node: the second node
- Egg: Fabric (for Tekxit 4)
- Docker image: `ghcr.io/pterodactyl/yolks:java_17`
- Memory: 8192–12288 MB (whatever the second machine can give)
- CPU Limit: 0 (or 200 if you also pin 2 cores)
- CPU Pinning: optional, for example `2,3`
- Allocation: the 25568 (or chosen) allocation
- Skip egg install script
- Do not start on install

Startup command and variables are the same as in [Tekxit 4 (Official) Pterodactyl install](Tekxit-4-Server.md).

## 8. Restore existing files

Start the server once so Wings creates the volume, then stop it. <br>
On the second machine:

```bash
NEW_UUID=<uuid-from-/var/lib/pterodactyl/volumes/>
SRC=/path/to/extracted-or-backed-up-server

rm -rf /var/lib/pterodactyl/volumes/$NEW_UUID/*
mv "$SRC"/* "$SRC"/.[!.]* /var/lib/pterodactyl/volumes/$NEW_UUID/ 2>/dev/null || true
chown -R pterodactyl:pterodactyl /var/lib/pterodactyl/volumes/$NEW_UUID
```

Start the server in the Panel. It should load the existing world and configs.

## Notes

- Only one Minecraft server needs to run at a time if that is the operational choice; the Panel can start/stop either node’s servers.
- CPU pinning restricts the container to the listed cores. With pinning in place, CPU Limit can stay at 0.
- The second node reuses the same private dynamic hostname; the stream block and router forward select which machine receives each port.
- Certificate paths and the cron sync keep Wings HTTPS working after renewals on the first machine.
