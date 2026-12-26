# ZSO Format

For ISO, CHD, CSO and server-decoded ZSO, see [Game image formats](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Formats).

ZSO is a compressed variant of the standard ISO disc image. OPL decompresses each sector
on the fly using LZ4, so the PS2 sees a normal disc — but your storage device holds a smaller file.
Support was added in OPL 1.2.0 and works on native OPL backends that implement ZSO; HTTP is ISO-only.

**Neutrino does not support ZSO**

If a game is configured to launch via the [Neutrino core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino) but its image is a
`.zso` file, OPL shows an on-screen warning. For most backends (USB, MX4SIO, iLink, MMCE,
SMB, and the internal HDD) it then falls back to its own built-in core and the game still launches —
just via the OPL core instead of Neutrino. **Exception:** for games sourced from [UDPBD or UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)
the launch is aborted entirely rather than falling back, because those network transports have no
built-in OPL core — Neutrino is their only launch path. To use Neutrino, supply ISO data: decompress locally or use PS2-Servers UDPFS virtual ISO decoding (see [Game image formats](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Formats)).

<a name="requirements"></a>

## Requirements

ZSO conversion is done on your PC before copying files to the PS2's storage device. You need:

- **Python 3** — any recent 3.x release.
- **lz4 Python library** — install once with `pip install lz4`.
- **ziso.py** — included in the `pc/` folder of the Open-PS2-Loader source repository.

<a name="compress"></a>

## Compressing an ISO to ZSO

Pass `-c 2` to compress. The `2` selects high-compression mode (LZ4 HC), which
gives the best ratio. Values 1–12 all compress; values above 1 use LZ4 high-compression. Compression
level 1 uses standard LZ4 (faster, slightly larger output).

```
python ziso.py -c 2 "input.iso" "output.zso"
```

The script prints a running percentage and a final summary showing the compressed size and
compression ratio. Blocks that do not compress well (within 5% of the original size) are stored
uncompressed inside the ZSO file automatically — no manual tuning needed.

### Optional flags

| Flag | Default | Effect |
| --- | --- | --- |
| `-c <1–12>` | required | Compression level. 1 \= standard LZ4, 2–12 \= LZ4 high-compression. |
| `-c 0` | — | Decompress a ZSO back to ISO. |
| `-b <size>` | 2048 | Block size in bytes. Must be a multiple of 2048\. Default matches a CD/DVD sector. |
| `-m` | off | Enable multiprocessing — uses all CPU cores; significantly faster on large ISOs. |
| `-t <percent>` | 95 | Compression threshold. If a compressed block is larger than this percentage of the original, it is stored uncompressed. |
| `-a <align>` | 0 | Padding alignment. 0 \= smallest output (slower seek). 6 \= faster random access (slightly larger file). |
| `-h` | — | Print usage help. |

<a name="decompress"></a>

## Decompressing a ZSO back to ISO

Pass `-c 0` to decompress. This produces a local ISO for Neutrino or another tool that does not understand ZSO. PS2-Servers UDPFS can also expose a server-decoded virtual ISO without permanently extracting the image.

```
python ziso.py -c 0 "input.zso" "output.iso"
```

<a name="using-zso"></a>

## Using ZSO files on your PS2

### USB, MMCE, MX4SIO, iLink, and SMB

Place the `.zso` file in the same folder as your ISOs — OPL scans for both
`.iso` and `.zso` extensions in the same directory sweep. No extra
configuration is required; OPL detects the ZSO magic header at launch time and initialises the
LZ4 decompressor automatically.

**File naming**

ZSO files follow the same naming conventions as ISO files. A game named
`SLES_123.45.GameTitle.zso` (OPL legacy GameID format) or a free-form name ending in
`.zso` are both recognised. The extension comparison is case-insensitive, so
`.ZSO` and `.zso` are treated identically by the file scanner.

### Internal HDD (APA)

Use the latest version of [HDL-Dump](https://github.com/ps2homebrew/hdl-dump)
to install a ZSO image to the internal HDD in the same way you would install a plain ISO. The APA
partition will contain the compressed data; OPL reads the ZSO magic from the partition header and
initialises the decompressor before any sector reads.

### Internal HDD (exFAT / BDM)

Copy the `.zso` file to the mass storage area of the exFAT drive exactly as you would
a plain ISO. OPL's BDM path scans for `.iso` and `.zso` together.

<a name="neutrino-limitation"></a>

## Neutrino and ZSO

The Neutrino external core does not implement ZSO decompression. When a game is set to use
Neutrino in per-game settings and the image is a `.zso` file, OPL detects this before
launch and:

- Displays a brief on-screen warning.
- For USB, MX4SIO, iLink, MMCE, SMB, and the internal HDD: overrides the core selection back to the built-in OPL core for that launch.
- Launches the game normally using OPL — **except** for [UDPBD/UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) games, where the launch is cancelled instead, since those transports have no built-in OPL core to fall back to.

The per-game Neutrino setting is not permanently changed — it will still show as enabled next
time you open per-game settings. To use Neutrino for the game permanently, decompress the image
to ISO first (see [above](#decompress)), then copy the `.iso` in place of
the `.zso`.

The same fallback applies on the [internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD): a ZSO partition that has
Neutrino selected will fall back to OPL with a warning.

<a name="quick-reference"></a>

## Quick reference

| Task | Command |
| --- | --- |
| Install dependency | `pip install lz4` |
| Compress ISO → ZSO | `python ziso.py -c 2 game.iso game.zso` |
| Compress, multicore | `python ziso.py -c 2 -m game.iso game.zso` |
| Decompress ZSO → ISO | `python ziso.py -c 0 game.zso game.iso` |
| HDD install | Use HDL-Dump (same as ISO) |

**How does the on-the-fly decompression work?**

A ZSO file starts with a 24-byte header (magic `ZISO`, total uncompressed size,
block size, version, and alignment). Following the header is an index table — one 32-bit entry
per 2048-byte sector — that stores the file offset of each compressed block. The MSB of each
index entry is a "plain" flag: when set, that block is stored uncompressed (it did not meet the
compression threshold).

OPL's IOP-side ZSO module reads the header and index table at mount time. On every sector
read request from cdvdman, it looks up the block offset in the index, reads the compressed bytes,
and decompresses them with LZ4 into a per-sector buffer before handing the data to the EE.
Because LZ4 decompression is fast, the impact on load times is typically small — and the smaller
file size can reduce seek times on slower devices, partially offsetting the decompression cost.

For images larger than 2 GB, the script automatically sets the alignment field so that block
offsets shifted by the alignment value still fit in the 31-bit non-flag portion of each index
entry.

---

Source: [zso.html @ 0095e8192a4b](https://github.com/NathanNeurotic/RiptOPL/blob/0095e8192a4b4a2932e13a4b4dd495fd055cc015/zso.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/zso.html).
