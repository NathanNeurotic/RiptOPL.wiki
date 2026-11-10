# SMB (network share)

Load PS2 (and PS1) games directly from a shared folder on a Windows PC, Linux Samba server, or NAS over your local network. RiptOPL's own core speaks **SMBv1** by default and can be switched to **SMB2** with the **SMB Version** row in Network; a game on the Neutrino core can instead use Neutrino's experimental SMB 3.0 client. No USB drive required — the PS2 mounts the share and reads ISOs straight off it.

**SMB and Network Boot share the same adapter**

The PS2 has one Ethernet port and one network driver. **SMB (ETH) and Network Boot (UDPBD/UDPFS) are mutually exclusive** — selecting one in **Game Sources** excludes the others. If you switch, you must save and restart for the change to take effect. See [Network Boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) for the UDPBD/UDPFS alternative.

<a name="requirements"></a>

## What you need

- A PS2 with a network adapter (PS2 HDD adaptor with Ethernet, or a compatible third-party adapter).
- A PC, NAS, or Linux/macOS box that serves the share in the dialect you select on OPL's core, **SMBv1** (the default) or **SMB2** (the experimental [Neutrino SMB path](#smb-neutrino) needs SMB 3.0 on port 445 instead). On Windows, the recommended path is the [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers) all-in-one launcher; Samba and compatible NAS shares remain supported.
- Both devices on the same local network (wired is strongly recommended — Wi-Fi via a media bridge is possible but adds latency).
- A static IP address for the PS2, *or* DHCP with a known/stable lease. A static IP is far simpler and avoids reconnection surprises.

**Recommended on Windows: PS2 Servers**

RiptOPL no longer embeds a PC SMB server. Open `PS2-Servers.url` from the release package or
visit [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers), choose its SMBv1 server,
select your games folder and follow the protocol-specific IP, port, share and credential values the
launcher displays. It implements the OPL-compatible SMBv1 subset directly and does not require you
to enable Windows' built-in SMB1 feature. Use its SMBv1 card with **SMB Version** on **SMBv1**, or its SMBv2 card (SMB up to 2.1) with
**SMB2**. With **SMB2** OPL's core falls back to SMB 3.0 when a server refuses 2.x, so an SMBv3 card that does not require
signing answers too; its SMBv3 card on port 445 is also what the Neutrino SMB path needs. Samba/NAS users may need
`min protocol = NT1` if their server defaults have been tightened.

<a name="share-setup"></a>

## 1\. Set up the SMB server and share

**PS2 Servers:** download its packaged app, choose the **SMBv1 server** card, select your games
folder and click **Start**. Use the exact connection settings shown by the launcher. The manual share instructions below are for Samba, a NAS, or
another already-configured SMB server.

### Create a folder

Create a folder to act as the OPL root — e.g. `C:\PS2SMB` on Windows or `/srv/ps2smb` on Linux. Give it the standard OPL subfolder layout (OPL will create missing folders automatically on first connect, but it helps to have them ready):

```
PS2SMB\
  CD\       ← PS2 CD-ROM games (blue-bottom discs, <700 MB ISOs)
  DVD\      ← PS2 DVD5 / DVD9 ISOs
  POPS\     ← PS1 *.VCD files + POPSTARTER.ELF (for PS1 games)
  ART\      ← cover art
  CFG\      ← per-game config files
  VMC\      ← Virtual Memory Card images
  THM\      ← themes
  CHT\      ← cheat files
  APPS\     ← homebrew ELFs
```

### Grant the access your features need

Read access is required for game loading. Write access is also needed to create support folders, save configuration changes or save to VMCs on the share. Copy the endpoint and credentials shown by your server.

**Linux / Samba:** add a share block to `/etc/samba/smb.conf` — for example:

```
[PS2SMB]
   path = /srv/ps2smb
   browseable = yes
   writable = yes
   guest ok = yes
   min protocol = NT1
```

Then run `sudo systemctl restart smbd`. If you use a password, set up a Samba user with `sudo smbpasswd -a <username>` instead of using `guest ok = yes`.

The `min protocol = NT1` line above is there to let a modern Samba still answer **SMBv1**, which OPL's core needs on **SMBv1**. With **SMB Version** on **SMB2**, drop that line. The Neutrino SMB path uses SMB 3.0 on port 445, which Samba offers by default.

### Place your game ISOs

Copy PS2 ISOs into `DVD\` (for DVD games) or `CD\` (for CD-ROM games). USBExtreme/USB Advance split-format games (`ul.*`) work too, but single-file ISOs are simpler over a network. There is no per-file size limit on the SMB path — DVD9 dual-layer ISOs (\~8 GB) are fine.

<a name="network-settings"></a>

## 2\. Configure the Network page in OPL

In RiptOPL, go to **Settings → Network**. The page has two sections: the PS2's own network identity, and the share address.

<a name="ps2-ip"></a>

### PS2 IP address

| Field | Description |
| --- | --- |
| **IP address type** | **Static** or **DHCP**. Static is recommended — it avoids re-needing to update the settings when your router assigns a different lease. |
| **IP Address** | The PS2's IP address (e.g. `192.168.0.10`). Grayed out when DHCP is selected. |
| **Mask** | Typically `255.255.255.0` for a home /24 network. |
| **Gateway** | Your router's IP (e.g. `192.168.0.1`). |
| **DNS Server** | Usually the same as the gateway, or your ISP/public DNS. Not required for SMB itself (which connects by IP), but needed if DHCP negotiation touches DNS. |
| **Ethernet Link Mode** | Leave on **Auto** unless your switch forces a specific speed/duplex. Options: Auto, 100Mbps Full-Duplex, 100Mbps Half-Duplex, 10Mbps Full-Duplex, 10Mbps Half-Duplex. |

<a name="share-address"></a>

### Share address and credentials

| Field | Description |
| --- | --- |
| **Address Type** | **IP Address** or **NetBIOS**. For most setups use IP address — it connects directly without name resolution. NetBIOS lets you type a Windows machine name (e.g. `MYPC`) but requires the PS2 to resolve the name first; if the name lookup fails, OPL cannot connect at all. |
| **Address** | Either the server's IPv4 address (e.g. `192.168.0.5`) or its NetBIOS name (up to 15 characters, e.g. `MYPC`), depending on Address Type. |
| **Port** | RiptOPL defaults to **1111**, but the client and server must match. [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers) defaults to **1025** on its Desktop SMBv1 card and **1111** on its Core/standalone server ([its SMB setup](https://github.com/NathanNeurotic/PS2-Servers/blob/main/docs/SMB.md)); enter the port the running card displays. Standard Samba/native SMB commonly uses port 445\. The Network page opens with Advanced Options on, so the Port field is editable straight away. |
| **Share** | The share name, e.g. `PS2SMB`. This is the name you gave the share on the server — not a path. A fresh RiptOPL install defaults to `games`. |
| **User** | The username to log on with. A fresh install defaults to `guest`. For a guest/public share leave this as-is. For a password-protected share enter the correct account name. |
| **Password** | Leave empty for no-password shares. For password-protected shares OPL first asks the loaded SMB driver to pre-hash the password. The SMBv1 driver does that and sends the hash; the SMB2 driver declines, because its NTLMv2 exchange needs the password as typed, so OPL hands it over and the driver still sends only an NTLMv2 response, never the password itself. For the Neutrino SMB path the password is written in plain text into `config/bsd-smb.toml` in the Neutrino folder, so keep that device private. |

**Subfolder prefix (ETH Prefix)**

If your share contains more than one OPL layout — for example you have multiple consoles sharing one NAS share — you can point OPL at a subfolder inside the share. Set **ETH Prefix Path** on **Settings → Game Sources** (config key `eth_prefix`) to the subfolder name. OPL will prepend that path to every read/write inside the share. Leave it empty to use the share root directly.

<a name="save-connect"></a>

### Saving and connecting

After filling in the fields, press **OK** to save. The dialog also has a **Reconnect** button: it saves and immediately retries the SMB connection without a full restart. If anything changed on the server (new files, credentials updated), Reconnect refreshes the game list without rebooting.

<a name="enable-smb"></a>

## 3\. Enable SMB in Game Sources

The **Network** page stores the *how*: protocol, address and credentials. **Game Sources** stores the *whether*. For SMB, set **Network Connectivity** on Game Sources to Manual or Auto and the **Protocol** under it to SMB, then on the Network page set **SMB Version** to the dialect your server speaks:

| Row | Values | What it does |
| --- | --- | --- |
| **Network Connectivity** (Game Sources) | Off / Manual / Auto | The network *start mode*, using the same three options as every other device. **Off** loads no network transport at all. **Manual** registers the **ETH Games** tab and connects when you navigate into it — boot stays fast and you only pay the connection cost on entry. **Auto** brings the stack up during startup instead. |
| **Protocol** (Game Sources, under Network Connectivity, and Network) | SMB / UDPFS / UDPBD / HTTP | Which transport owns the single Ethernet adapter. One setting shown on both pages. **SMB** is the network-share client documented on this page; UDPFS and UDPBD select Network Boot instead — see [Network Boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot). |
| **SMB Version** (Network) | SMBv1 / SMB2 | Which SMB dialect to speak. **SMBv1** is the default. Live only while **Protocol** is SMB, and greyed out otherwise, but the value is kept. See [SMB Version](#smb-version) below. |
| **Access** (Network) | Files / IMG | Only meaningful for UDPFS. Under **SMB** it is locked to **Files** and greyed out; under UDPBD it is locked to **IMG**. You never need to touch it for an SMB setup. |

**SMB is interlocked with Network Boot**

Because **Protocol** is one exclusive picker, SMB and Network Boot (UDPBD/UDPFS) are mutually exclusive by construction: selecting **SMB** rules out UDPBD/UDPFS, and selecting either UDP transport rules out SMB. Both require the PS2's single Ethernet adapter; only one can be active at a time. The interlock is enforced both in the UI and at runtime in `ethsupport.c`, which refuses to bring up the SMB stack while UDPBD holds the adapter.

<a name="smb-version"></a>

### SMB Version

The **SMB Version** row picks the dialect for the whole SMB session on OPL's core. Selecting **SMB2** swaps *both* halves of the SMB path:

| Half | SMBv1 (default) | SMB2 |
| --- | --- | --- |
| Browsing the share in the menu (the **ETH Games** tab) | PS2SDK's `smbman.irx` | RiptOPL's `smb2man.irx`, built on [usmb2](https://github.com/sahlberg/usmb2) by [Ronnie Sahlberg](https://github.com/sahlberg) (MIT; see [License](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits#license)) |
| Reading the disc image in game | The SMB1 reader inside `cdvdman` | RiptOPL's own SMB2 reader inside `cdvdman` |

Both drivers register the same `smb0:` device, so the folder layout, the ETH prefix and the config keys are the same whichever one is loaded. Only one is resident at a time, and the game always uses the dialect the menu is browsing with. If the SMB2 driver cannot load, browsing falls back to SMBv1. SMB2 logs on with NTLMv2 (guest and anonymous logons work too) and signs its requests when the server requires signing, as Windows 11 24H2 does by default. **Not tested on hardware.**

**Your server must speak the dialect you pick**

The session does not negotiate between SMBv1 and SMB2. Under **SMB2**, an SMBv1-only server (such as the [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers) SMBv1 card) lists no games; under **SMBv1**, a server with SMB1 turned off lists none. Put the row on the dialect your server answers.

**What SMB2 on OPL's core speaks, and its limits**

- **Dialects:** SMB 2.0.2 and 2.1 first; if the server refuses those, SMB 3.0 and 3.0.2, unsigned. A server that accepts only SMB 3.1.1 is not reached, and neither is a server that refuses 2.x and requires signing on SMB 3.x (SMB 3.x signs with AES-CMAC, which RiptOPL does not implement): browsing fails to log on. Windows, Samba and the PS2 Servers SMBv2 card all still offer 2.x, and over 2.x a server that requires signing (Windows 11 24H2) is signed for.
- **Server address:** the driver connects to an IPv4 address. A NetBIOS name (Address Type) still works, because the menu looks it up before connecting; DNS host names are not supported.
- **No share list:** SMB2 cannot list the server's shares, so the **Share** name must be typed in on the Network page.
- **User name and password:** Latin-1 characters only (nothing above U\+00FF); a credential with other characters is refused at logon rather than sent wrongly. The Network page keeps up to 31 bytes of each.

**Changing the dialect needs a restart if an SMB driver is loaded**

Each network transport loads its modules once per boot. If an SMB driver is already loaded this session, changing **SMB Version** offers a restart, as a protocol change does. From a cold boot the new dialect applies straight away.

<a name="smb-neutrino"></a>

### SMB through Neutrino (experimental)

A game whose **Loader Core** is **Neutrino**, or **Default** while the global Loader Core is Neutrino, launches from the share through Neutrino's own SMB driver instead: the backend [Ronnie Sahlberg](https://github.com/sahlberg) added to Neutrino ([ps2max32/neutrino PR #236](https://github.com/ps2max32/neutrino/pull/236), merged 2026-10-31), built on his [usmb2](https://github.com/sahlberg/usmb2) client. At launch RiptOPL writes the menu's network, server and share settings into `config/bsd-smb.toml` in the Neutrino folder, closes its own SMB session and starts Neutrino with `-bsd=smb`.

- Install the **complete latest Neutrino nightly** (with `config/bsd-smb.toml` and both SMB modules) on a memory card or USB, not on the share.
- The server must offer **SMB 3.0** on TCP **445** with NTLM login and no signing or encryption, such as the PS2 Servers **SMBv3** card on port 445\. The **SMB Version** row does not apply.
- Use plain ASCII user names and passwords of at most 31 characters.
- A game with a VMC, a ZSO or UL image, a port other than 445, or a Neutrino folder without the SMB files launches on OPL's core with a warning instead.
- The RetroAchievements kit's ORBIT runtime does not have this backend yet.

Full setup and limits: [SMB through Neutrino](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino-Reference#smb-through-neutrino-experimental). **Not tested on hardware.**

<a name="folder-layout"></a>

## 4\. Game and folder layout

OPL uses the same folder structure on an SMB share as on USB or MMCE:

| Folder | Contents |
| --- | --- |
| `CD\` | PS2 CD-ROM games (ISOs under \~700 MB — blue-bottom discs) |
| `DVD\` | PS2 DVD5 and DVD9 ISOs (up to \~8.5 GB — FAT32 4 GB limit does not apply over SMB) |
| `POPS\` | PS1 `*.VCD` files \+ `POPSTARTER.ELF` (see [PS1 over SMB](#ps1-smb) below) |
| `ART\` | Cover art images |
| `CFG\` | Per-game configuration files |
| `VMC\` | Virtual Memory Card images (`.bin`) |
| `THM\` | Themes |
| `CHT\` | PS2RD cheat files |
| `APPS\` | Homebrew ELFs |

Note that SMB paths use backslashes (`\`) internally — OPL handles this automatically; your folder names on the server should just be plain ASCII without special characters.

<a name="ps1-smb"></a>

## 5\. PS1 games over SMB

The L3 PS1 view works on SMB just like USB: press **L3** on the ETH Games page to toggle between your PS2 disc list and your PS1 `*.VCD` list. Place your VCDs (and `POPSTARTER.ELF`) in the `POPS\` subfolder of the share.

Launching a PS1 game over SMB has one extra requirement: POPSTARTER needs its own copy of the network configuration and its SMB modules on the memory card — it cannot read them from the share at launch time.

### Copy the SMB modules to the memory card

The release package's canonical `POPS/` folder contains the four network IRX modules POPSTARTER needs for SMB: `smbman.irx`, `ps2ip.irx`, `ps2smap.irx`, and `ps2dev9.irx`. They must end up in `mc0:/POPSTARTER/` (or `mc1:/POPSTARTER/`). If the share's own `POPS/` folder holds them, an SMB VCD launch copies any that are missing to the card for you; it never replaces a file already on the card, and it refuses a copy that would fill the card. Otherwise copy them yourself. OPL checks for all four on one card before an SMB VCD launch and warns you rather than hanging if any are missing.

### Set up the POPSTARTER network config

Open **POPSTARTER Network Settings**, from **Settings → Network** or **Settings → PS Emulation Settings**. It edits POPSTARTER's own `mc?:/POPSTARTER/IPCONFIG.DAT` and `SMBCONFIG.DAT` in the format POPSTARTER expects, so you do not need to edit those files by hand.

The screen shows what those files already contain, or says none were found. **Import from SMB POPS Directory** copies both from the connected share's `POPS` folder. On OK, only the values you changed are written, to the card the existing files came from, and replacing an existing configuration asks first. On a first setup, with neither file on the card, saving the SMB values writes `IPCONFIG.DAT` too, as DHCP unless a complete static IP is entered. If writing fails, OPL shows an error message.

**The PS1 leg is SMBv1 regardless of the SMB Version row**

POPSTARTER uses its own SMBv1 modules (the module set OPL checks for on the memory card is `smbman.irx`) and reads its own `SMBCONFIG.DAT`, not OPL's dialect choice. So a PS1 VCD launched over SMB needs a server that answers **SMBv1**, even with OPL set to SMB2 for PS2 games. An SMBv3 card on port 445 that serves Neutrino games does not serve PS1 VCDs.

For deeper PS1 coverage — cover art by PS1 disc ID, the four **PS2/PS1 Game Display** modes, and BDMA module equipping for block devices — see [PS1 Games (VCD)](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games).

**Does the BDMA exFAT equip apply to SMB?**

No. The BDMA equip copies block-device driver modules for POPSTARTER to use when reading an exFAT drive. SMB is a pure network path — there is no block device involved. The BDMA Mode and BDMA Source settings on PS Emulation Settings have no effect on an SMB VCD launch. The only prerequisite for PS1 over SMB is the four network IRX modules above plus the POPSTARTER network config files.



<a name="nic-exclusive"></a>

## 6\. SMB vs. Network Boot — the NIC interlock

The PS2's DEV9 expansion bay contains the Ethernet adapter (SMAP). There is only one, and only one network driver stack can own it at a time.

- **SMB active:** OPL loads its own network stack (NETMAN \+ SMAP \+ PS2IP) and connects to the share. UDPBD/UDPFS cannot load.
- **Network Boot active:** Neutrino's UDPBD or UDPFS driver owns the adapter. The SMB stack will not load (enforced both in the Game Sources UI and by a runtime guard in `ethsupport.c`).

To switch from SMB to Network Boot (or vice versa), go to **Game Sources**, change the **Protocol** row, save, and restart OPL. You do not need to change any hardware.

The two approaches serve different use cases: SMB lets any device on the LAN (NAS, always-on PC, server) host your library with no special server software beyond a standard file share; Network Boot via UDPBD/UDPFS requires a dedicated server process running on a PC during play but streams the disc image at block-device level (Neutrino handles the disc emulation, not OPL's loader core). See [Network Boot (UDPBD/UDPFS)](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) for details.

<a name="troubleshooting-smb"></a>

## 7\. Common problems

| Symptom | Likely cause \& fix |
| --- | --- |
| OPL shows "Network startup error: CONN" or similar | The PS2 cannot reach the server. Check: server IP is correct, server is on and reachable, the server answers the dialect selected in **SMB Version**, no firewall is blocking the configured port, and the PS2 IP is valid. With PS2 Servers, copy the protocol-specific IP and port shown by its launcher rather than assuming RiptOPL's default 1111\. |
| ETH Games tab lists nothing at all after switching to SMB2 | Usually a dialect mismatch: the server speaks only SMBv1, or only SMB 3.1.1, or refuses SMB 2.x and requires signing on SMB 3.x. The session does not negotiate between SMBv1 and SMB2. Set **Network → SMB Version** back to **SMBv1** (needed for the PS2 Servers SMBv1 card), or use a server that offers SMB 2.0.2 or 2.1, such as the PS2 Servers SMBv2 card. If an SMB driver was already loaded when you changed the row, accept the restart. |
| OPL shows "LOGON" error | Wrong username or password. Try `GUEST` / empty password for a guest share, or confirm the account credentials. Check that the Samba user (if Linux) has been added with `smbpasswd`. |
| OPL shows "SHARE" error (open share failed) | The share name does not match. Verify the exact share name on the server (case-sensitive on Linux). RiptOPL's default share name is `games` (stock OPL uses `PS2SMB`). |
| Game list is empty even after connecting | Check that ISOs are in the correct subfolder (`DVD\` or `CD\`) and that the user has read access to those folders. On Windows, NTFS permissions and share permissions are separate — verify both. |
| Games load slowly or stutter | Wired Ethernet is strongly recommended. If using a media bridge or powerline adapter, test with a direct cable run first. Neither dialect compresses or caches on OPL's side; all disc reads go across the wire in real time. |
| DHCP fails / no IP assigned | OPL waits up to 30 seconds for a valid DHCP lease. If it times out, it logs "Unable to get valid IP address via DHCP." Switch to a static IP if your DHCP server is slow or if the PS2's MAC is not being offered a lease. |
| PS1 VCD launch fails or hangs | Check that the four SMB IRX modules (`smbman.irx`, `ps2ip.irx`, `ps2smap.irx`, `ps2dev9.irx`) are present in `mc?:/POPSTARTER/`, and that the network config files (`IPCONFIG.DAT`, `SMBCONFIG.DAT`) have been written. Set them up from **POPSTARTER Network Settings** on **Settings → Network**. Note that this leg is SMBv1 whatever **SMB Version** is set to, so the server must still answer SMBv1 for PS1 VCDs. |
| <a name="smb-idle-freeze"></a>A game freezes at its next disc read after the console sat idle (paused, or waiting on a menu) | Samba sends a NetBIOS keepalive every few minutes. While the game reads nothing, each one waits in the in-game network stack's small buffer pool (8 buffers). After about eight of them the PS2 stops answering, and Samba closes the connection. Turn those keepalives off and let TCP keep the connection alive: in the `[global]` section of `smb.conf` set<pre>keepalive = 0&#10;socket options = SO&#95;KEEPALIVE=1 TCP&#95;NODELAY=1</pre>and restart Samba. A reporter measured the eight keepalives with Wireshark and found these settings held for three hours; this is not yet verified on our side. A read cut off this way now fails instead of locking the game up for good, but the game still cannot continue, so the server settings are the real fix. Diagnosis and workaround documented by [belomaxorka](https://github.com/belomaxorka) / [YAOPL](https://github.com/yaopl/yaopl) (36e07200). |
| Windows: share works from PC but PS2 cannot connect | Use [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers) instead of enabling Windows' built-in SMB1 feature, and match the IP, port, share and credentials shown by its launcher. Confirm its firewall rule allows the selected SMB port on your private LAN. |

<a name="config-keys"></a>

## 8\. Config file keys

The PS2's network identity and the share address are stored in `conf_network.cfg` (saved alongside `settings_riptopl.cfg`). You can edit it directly for values the on-screen number-spinner makes tedious to enter:

| Key | Description |
| --- | --- |
| `ps2_ip_use_dhcp` | `0` \= static, `1` \= DHCP |
| `ps2_ip_addr` | PS2 static IP address |
| `ps2_netmask` | Subnet mask |
| `ps2_gateway` | Default gateway |
| `ps2_dns` | DNS server |
| `eth_linkmode` | `0` \= Auto, `1`–`4` \= 100M FDX / 100M HDX / 10M FDX / 10M HDX |
| `smb_share_use_nbns` | `0` \= IP address mode, `1` \= NetBIOS name mode |
| `smb_share_nb_addr` | NetBIOS name of the server (used when `smb_share_use_nbns=1`) |
| `smb_ip` | Server IP address (used when `smb_share_use_nbns=0`) |
| `smb_port` | SMB TCP port (default `1111`) |
| `smb_share` | Share name (default `games`) |
| `smb_user` | Login username (default `guest`) |
| `smb_pass` | Password (empty for no-password shares) |

Two more keys affect SMB but live in `settings_riptopl.cfg` rather than `conf_network.cfg`, because they belong to OPL's own settings rather than to the share address:

| Key | Description |
| --- | --- |
| `smb_dialect` | The **SMB Version** row. `0` \= SMBv1 (default), `1` \= SMB2. Any other value loads as SMBv1. |
| `eth_prefix` | The **ETH Prefix Path** subfolder inside the share — see below. |

**What about eth\_prefix / ETH Prefix?**

The `eth_prefix` key (set via **Settings → Game Sources → ETH Prefix Path**) is stored in `settings_riptopl.cfg`, not in `conf_network.cfg`. When non-empty, OPL appends it (plus a backslash) between the share root and every path it constructs — so `smb0:PS2\DVD\game.iso` instead of `smb0:DVD\game.iso`. Use this if the share hosts multiple setups and OPL's root is not the share root.



<a name="see-also"></a>

## See also

- [Network Boot UDPBD \& UDPFS — streaming via Neutrino or the OPL core](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [PS1 Games (VCD) PS1 view, POPSTARTER config, BDMA equip](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Neutrino Core External loader core — per-game device \& args](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [NBD Server Expose the internal HDD to a PC over the network](https://github.com/NathanNeurotic/RiptOPL/wiki/NBD-Server)

---

Source: [smb.html @ 3956af632caa](https://github.com/NathanNeurotic/RiptOPL/blob/3956af632caaa48e9bf02460b3567346509195a2/smb.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/smb.html).
