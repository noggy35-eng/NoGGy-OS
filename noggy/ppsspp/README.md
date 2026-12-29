# NoGGy's PPSSPP build

`./build.sh` builds PPSSPP 2.0.2 with SDL3 for the TrimUI Smart Pro, from the [official source](https://github.com/hrydgard/ppsspp/tree/v2.0.2) and the changes in `patches/ppsspp`. Needs docker with ARM64 emulation (qemu binfmt) and patchelf. Copy `out/ppsspp-newest` into the core folder for `noggy/update/make-package.sh`.

It is built twice. The first version plays a small game we wrote (`train`) and counts which code is used. The second is arranged around that, for this processor. In a test with another game, that meant 42% fewer waits for code to load.

On top of the official 2.0.2, `patches/ppsspp` has:

- the speed-ups from [muOS](https://github.com/MustardOS/roux), by lcdyk0517, Ganimoth and the muOS team. Each one is its own patch, with its source and authors at the top
- from us: "Slow PSP clock when lagging", a faster reader for a common 3D format, and "Knulli button layout" in the Controls settings
- what Knulli and this console need

`patches/sdl3` has the console's screen driver for SDL3, also from muOS, and our fix that makes SDL3 recognise the console's own buttons.

PPSSPP is licensed under the GPL, version 2 or later, and so are our changes. Those from muOS are GPL version 3.

## Following muOS

`./muos-changes.sh` lists what [muOS](https://github.com/MustardOS/roux) changed for this chip, the TrimUI Smart Pro and its PSP emulator since we last took something over. Add `-d` to see the changes themselves. `muos-base.txt` holds the commit it compares with.
