# NoGGy 1.1

**Looking for NoGGy? Get [NoGGy OS](https://github.com/noggy35-eng/NoGGy-OS/releases) instead.** It has all of this built in and is easier to install. This drag-and-drop version is what NoGGy OS is built from, and won't get new features of its own.

For the **TrimUI Smart Pro**. It goes on top of the official Knulli release of 2026/05/11, or over an older NoGGy, using drag and drop. Unzip it and start with `READ ME FIRST.txt`.

The first full version. It has been tested on one TrimUI Smart Pro so far. If it won't start, put the SD card in a computer and delete `boot/overlay` on the KNULLI drive.

New in 1.1:
- Made alongside the first NoGGy OS image. If you have 1.0.1, there is nothing new for you here

New in 1.0.1:
- Every game you play for over a minute gets its own log in `system/noggy/game-logs`, not only the last PSP game. The newest 20 are kept

New in 1.0:
- PPSSPP 2 is now built around this processor: it plays a small training game first, then is arranged so that the code used most is quick to reach. In our tests it did 2 to 10% less work per picture and waited much less for code to load

New in 0.9:
- PPSSPP 2 is now the standard for PSP games, after it did well on a real Smart Pro. Our older PPSSPP 1.19.3 build is gone. Knulli's original is still there: PPSSPP VERSION, Original
- Vulkan works on a real Smart Pro, but stuttered more there, so it stays a test option
- FASTER 3D MATHS is gone from the menu, because PPSSPP 2 always works that way

New in 0.8.3, for PPSSPP Newest (test), which now runs on a real Smart Pro:
- The buttons were mixed up there, which is fixed. Settings, Controls, Knulli button layout puts them back if they ever get changed
- Slow PSP clock when lagging is a plain switch
- Vulkan looked for the wrong driver file, so it always used OpenGL. It now points to the right one. Not tested on a real console yet

New in 0.8.1:
- The retro desktop theme is gone, and installing NoGGy no longer changes your theme. If you still used it, you get Knulli's standard one

New in 0.8:
- PPSSPP 2.0.2 to try out: set PPSSPP BUILD to Newest (test) in the PSP settings. It has the speed-ups made for [muOS](https://github.com/MustardOS/roux) and two of ours. The one from 0.7 is still the standard. Save states made in Newest won't load in the others, normal in-game saves do
- Newest, Vulkan (test) is the same one with another way of drawing. It uses OpenGL if Vulkan doesn't work
- Clearer names: PSP ENGINE is now FASTER 3D MATHS (EXPERIMENTAL), and Adaptive is now PSP CLOCK: Slow down when lagging. Your choices are kept

New in 0.7:
- Our own build of the PSP emulator (PPSSPP 1.19.3), tuned for this processor, with small speed-ups and a crash fix. The original stays installed as PSP EMULATOR VERSION: Original
- PSP ENGINE: New runs game code with PPSSPP's newer engine, with later upstream fixes added. Off by default
- PSP CLOCK: Adaptive slows the emulated PSP down a little while a game can't keep up. Off by default
- A log of what limits a PSP game, for NoGGy Report
- The theme uses one font and one text size everywhere. Since 0.6.2 it shows a drawing of the real console for 51 systems

New in 0.6:
- The first install clears all saved emulator settings, so these defaults are used everywhere. Undo brings the old ones back

New in 0.5, for PlayStation, PSP and N64, all at normal resolution:
- PlayStation also runs at 2000 MHz, and drops a picture when the sound is about to break up
- PSP checks unchanged textures less often, draws curves with fewer triangles and uses a bigger sound buffer
- N64 has a bigger sound buffer, and its backup emulator drops late pictures
- No borders or screen filters in PlayStation and N64 games

New in 0.4:
- CPU at 2000 MHz in Dreamcast, Naomi, Atomiswave, N64, PSP and Saturn games. The chip's own table has this speed; Knulli normally stops at 1608 MHz
- GPU BOOST: the graphics chip holds its normal top speed (700 MHz) in Dreamcast, Naomi, Atomiswave, N64 and PSP games. Knulli's own `gpu_boost` service can't work on this chip
- Both can be changed per system or per game in the menus
- Wi-Fi power saving is off, for a connection that answers faster
- Knulli's anonymous usage report is off (Undo turns it back on)
- NoGGy Report shows the real speeds and heat one minute into the last game

New in 0.3:
- The installer shows its progress and says clearly whether it worked
- Shorter emulator list: the best one for each system, with a backup only where it helps
- Old picks for emulators that are gone go back to automatic
- Saturn uses the emulator that is actually on this console

From 0.2:
- Dreamcast, Naomi and Atomiswave use standalone Flycast, set up for speed over looks: late pictures are skipped so sound and controls don't wait, slower emulated CPU, lower resolution, no shadows
- Those options are in the menus, so you can change them
- CPU boost in Dreamcast and N64 games

From 0.1:
- Newer PlayStation emulator, with working frame skip and drawing on a second CPU core
- Full CPU speed in Dreamcast, N64 and PlayStation games
- Small PSP and N64 speed tweaks
- NoGGy XP theme
- Shorter system list (dropped emulators are hidden, not erased)

Emulator source: [PCSX ReARMed](https://github.com/libretro/pcsx_rearmed) at `739260736b4d6ab22921ffd2391762476199c434` and [Flycast Xtreme](https://github.com/metallic77/flycast) at `603814c9f73b773c455d9a497f389d2f93a257fd`, and [PPSSPP](https://github.com/hrydgard/ppsspp) 2.0.2 with the changes in `noggy/ppsspp/patches/ppsspp` (GPL 2 or later, with parts under GPL 3), with the patches and build settings in this repository (the `noggy/update` folder has the build script).

# YouTube add-on

`NoGGy-YouTube.zip` adds a YouTube player to Ports. It works with or without NoGGy. Drag its `roms` and `system` folders onto the console's shared folder, restart, and open Ports > YouTube with Wi-Fi on. Not tested on a real console yet. It's an unofficial player built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) and Knulli's own mpv.
