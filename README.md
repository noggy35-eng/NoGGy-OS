# NoGGy OS for the TrimUI Smart Pro

> ⚠️ **In alpha testing. It may not run.** NoGGy OS 1.5 runs on one real console so far, as an update and on a new card. The first games ran well on it, and more are still being tested. Keep a copy of your card if you try it.

A faster, simpler system made for one console: the original **TrimUI Smart Pro**, built on [Knulli](https://knulli.org).

**It only works on the original TrimUI Smart Pro**, not on the Smart Pro S, the Brick or anything else.

![NoGGy OS start-up screen](noggy/image/startup/startup.png)

![NoGGy OS theme](noggy/image/theme/consoles.png)

## Get it

**Everything is under [Releases](https://github.com/noggy35-eng/NoGGy-OS/releases), with instructions.**

| You have | What to do |
|---|---|
| A new or empty card | Write the NoGGy OS image to it, and switch on |
| A card with Knulli (release of 2026/05/11) or NoGGy OS | Copy one file, `knulli.update`, into the `boot` folder on the KNULLI drive, and switch on. Games and saves stay |

From version 1.3, later updates come over Wi-Fi: **Start > Updates & Downloads > Start Update**.

NoGGy OS is new. Versions marked "Pre-release" are still being tested, on one TrimUI Smart Pro so far, so back up your saves first.

## What's different

**Faster games**
- The processor runs at up to 2000 MHz in the heavy systems. Knulli normally stops at 1608 MHz.
- The graphics chip holds its normal top speed in 3D games.
- **PSP:** PPSSPP 2, much newer than the one in Knulli, [built here](noggy/ppsspp). It has the speed-ups made for muOS and a few of our own, and is built around this processor.
- **Dreamcast, Naomi and Atomiswave:** Flycast, set up for speed over looks.
- **PlayStation:** a newer PCSX ReARMed that draws on a second processor core.
- **Nintendo 64:** tuned for steadier sound and speed.

**Simpler**
- 79 systems in the menus instead of 184, most with one good emulator each.
- What this console can't use is taken out: other emulators, a second big theme, and files for other devices. That is 1.8 GB less, and a download about 30% smaller. Your games stay on the card.

**Extras**
- Its own start-up screen, which says what the console is doing, and a matching theme.
- Updates over Wi-Fi from this page.
- NoGGy Report, and a log for each of the last 20 games, which show how fast and how warm the console really ran.
- An optional [YouTube player](noggy/download/README.md#youtube-add-on) for Ports. Not tested on a real console yet.
- Wi-Fi power saving and Knulli's anonymous usage report are turned off.

## How it runs so far

On a real Smart Pro. The first games on 1.5 ran well too. The games in this list were tested on versions before 1.4, with the same emulators and settings:

| Game | Result |
|---|---|
| Colin McRae Rally 2.0 (Dreamcast) | Smooth |
| 18 Wheeler (Dreamcast) | Much better, with its own setting built in |
| California Speed (Nintendo 64) | Good |
| GTA: Liberty City Stories (PSP) | Good and smoother than before, with PPSSPP 2 |

**Compared with the original Knulli:**

| | Knulli | NoGGy OS | Change |
|---|---|---|---|
| Top processor speed in the heavy systems | 1608 MHz | 2000 MHz | 24% higher |
| Systems in the menus | 184 | 79 | 57% fewer |
| Size of the system, unpacked (from 1.4) | about 4.5 GB | about 2.7 GB | about 40% smaller |

These are not frame rates. A 24% faster processor doesn't make every game 24% faster, and we haven't measured the same games on both yet.

The console gets warm at these speeds: a long PSP drive reached 77 °C inside. It slows itself down at 80 °C. For less heat, set **CPU BOOST** to 1800 MHz in a game's settings.

## If something goes wrong

- **It won't start:** put your old card back in, or copy your saved `knulli` file back as described under Releases. NoGGy OS 1.5 doesn't write anything to the console itself.
- **It freezes on the first start:** wait 5 minutes, hold the power button for 12 seconds, and try again.
- **It stays on the first picture:** the copy may be damaged. Put the card in a computer and look at `knulli` in the `boot` folder on KNULLI: it should have exactly the size given on the release page (1,374,613,504 bytes for 1.4). If it isn't, copy `knulli.update` again, and eject both KNULLI and SHARE before you take the card out.
- **It says that the menu didn't open (from 1.5):** hold the power button until it's off, and put the card in a computer. `boot-check.txt` on the KNULLI drive says how far it got. You can attach that file to an [issue](https://github.com/noggy35-eng/NoGGy-OS/issues) here. Read it first, as it can have names of games in it.
- **1.4 stays on "Loading...":** open `knulli-boot.conf` on the KNULLI drive in a text editor. If it says `sharedevice=ANYEXTERNAL` and you don't use a USB drive for your games, change that to `sharedevice=INTERNAL`. In the menu this is **Storage Device**. "Internal" means the SD card.
- **The menu still has its old look:** a card that was already in use can keep its theme. Choose ours under **Start > User Interface Settings > Theme Set**.

## For developers

NoGGy OS is made from the official [Knulli](https://github.com/knulli-cfw/knulli-linux) release of 2026/05/11 plus what is in this repository. GitHub builds it: Actions > Build NoGGy OS.

| Folder | What's in it |
|---|---|
| `noggy/update` | NoGGy's settings and emulators as a package, which goes into the image. Until 1.1 it was also a [drag-and-drop download](noggy/download/README.md) |
| `noggy/ppsspp` | How the PSP emulator is built, and our changes to it |
| `noggy/youtube` | The YouTube player |
| `noggy/image` | Builds NoGGy OS, with its theme, start-up screen and updater |
| `noggy/update/release.patch` | All our changes to Knulli's own files: settings, menus and emulator patches |

Everything else works as described in Knulli's own [documentation](https://knulli.org).

## Credits

- [Knulli](https://knulli.org) and [Batocera](https://batocera.org), which this is built on
- [muOS](https://github.com/MustardOS/roux), lcdyk0517 and Ganimoth, for the PPSSPP 2 speed-ups and the SDL3 screen driver for this chip
- [PPSSPP](https://github.com/hrydgard/ppsspp), [Flycast](https://github.com/flyinghead/flycast) and its [Xtreme version](https://github.com/metallic77/flycast), [PCSX ReARMed](https://github.com/libretro/pcsx_rearmed) and the teams behind all the other emulators
- Made with help from [Claude Code](https://claude.com/claude-code)

NoGGy is a free fan project. It isn't made by or connected to Knulli, TrimUI or any console maker, so please don't ask them for help with it. No games or BIOS files are included.

Licences are the same as Knulli's: see [COPYING](COPYING) and the licence of each package. The parts from muOS are GPL version 3.
