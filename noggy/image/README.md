# NoGGy OS image

Builds a complete SD card image: the official Knulli release for the TrimUI Smart Pro with NoGGy built in. No compiling.

**On GitHub:** Actions > Build NoGGy OS > Run workflow. It publishes the image under Releases. `version.txt` holds the version, and `noggy/download` must have the package with the same number.

**On your own Linux computer:** `sudo ./build-image.sh <official .img.gz> <unpacked NoGGy package> <version> <output folder>`

How it differs from the drag-and-drop version:

- NoGGy is part of the system file. The drag-and-drop version keeps its system changes in memory.
- PPSSPP 2 is in `/usr/share/noggy`, not on the card. Reports and game logs are still in `system/noggy` on the card.
- `slim.py` takes out what this console can't use. It goes by the menus, so an emulator that is offered always stays.
- There's no install or undo. `S13noggy` gets the card ready on the first start. On a card that comes from official Knulli it also clears old emulator settings and switches to our theme and first picture, and keeps the old settings in `system/noggy`.
- `noggy-update` replaces Knulli's updater, which would put official Knulli back. It gets `knulli.update` from the newest release here. Pre-releases are only offered when Update Type is alpha or development.
- `knulli.update` is the system file alone. Knulli's start-up code swaps it in when it's in the `boot` folder.

## Theme

`theme/es-theme-noggy-os` goes with the start-up screen, and new cards start with it. On a card that's already in use, choose it under **Start > User Interface Settings > Theme Set**. `startup/art/icons.py` recolours its console icons from the drawings in `theme/icon-originals`, which were made for an earlier NoGGy theme. Licence: CC BY-NC-SA 4.0, and the SIL Open Font License for the two fonts.

## Start-up screen

| File in `startup` | What it does |
|---|---|
| `startup.png` | The picture |
| `startup.cpp`, `build.sh` | The program that shows it while Linux starts. `progressbar` is the finished program |
| `../S10noggycheck` | Watches whether the menu opens. If not, it says so on the screen and leaves `boot-check.txt` on the KNULLI drive |
| `install.py` | Puts all of it in the system, the boot logo and the menu's load screen. Used by `build-image.sh` |
| `art` | Draws the picture: run `visor.py` in an empty folder. The soldier and town are original drawings |

The program ends before the menu opens, which shows the same picture with a progress bar. If it can't run, Knulli's own progress bar is used.

## Tests

`test/boot-test.sh` starts parts of a built system on a PC, including the first start on a Knulli card and an update from a pretend GitHub, and `test/theme-test.sh` takes pictures of the theme. Speed, graphics, sound and buttons can only be tested on the console.
