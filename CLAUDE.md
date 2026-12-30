# NoGGy OS: notes for Claude

NoGGy OS is a faster, simpler system for the **original TrimUI Smart Pro** (Allwinner A133, PowerVR GE8300, 1 GB RAM, 1280x720), built on the official Knulli "Scarab" release of 2026/05/11. This is a public, standalone repository since 2026-12-29. It holds only our own work, in `noggy/`. Changes to Knulli's own files are in `noggy/update/release.patch`. The fork it came from, with the older history, is `noggy35-eng/NoGGy-OS-OLD`. It is archived, nothing needs it, and the owner may delete it.

## Working with the owner

- They're a beginner doing this for fun. Use plain, short language, explain what to press, and say honestly what was and wasn't tested on the real console.
- Make sensible decisions yourself. Commit straight to `main`, and handle the GitHub side, including starting builds.
- Check GitHub before building something, as it may already exist. If something is better than ours, use it and drop ours. muOS (`MustardOS/roux`) and PPSSPP are the first places to look.
- Their SD card can be changed directly when it's in their computer. No spare card is needed.
- Never touch games, saves, cheats or BIOS files. If you see passwords in settings files, ignore them: don't repeat, store or publish them.
- The owner doesn't care about losing saves, so don't remind them to back up. Losing the games and ROMs would be a pain, so be careful with anything that could wipe the SHARE drive.
- Nothing private in this repository: no passwords, email addresses, games or BIOS files.
- Don't open pull requests or tag people in the original projects. The owner sends those.
- Keep Pygame and PortMaster in the system, because EmuDrop needs Pygame.
- EmuDrop: don't work on the part that finds or downloads games.
- Artwork must be original.
- The owner wants everything NoGGy OS needs in this repository, and nothing of it anywhere else. Don't make it depend on another repository of theirs.

## Where things are

| What | Where |
|---|---|
| Drag-and-drop kit: installer, undo, report | `noggy/update` |
| Finished kits and what's new in each | `noggy/download` |
| SD card image, start-up screen, theme, test tools | `noggy/image` |
| How the PSP emulator is built | `noggy/ppsspp`: official PPSSPP 2.0.2 plus `patches/ppsspp`. There is no fork any more |
| YouTube player (never tested on a console) | `noggy/youtube` |

`noggy35-eng/EmuDrop`, if it still exists, is a development copy that NoGGy OS doesn't need. Its fixes were accepted by the original, `ahmadteeb/EmuDrop`, which is what people should download. It shows two version numbers, the app's and the game list's, so "3.1.0" and "2.0.0" together are normal.

## Changing things

**The kit's settings** (which emulator, speeds, menus): the kit is made from the official release plus `noggy/update/release.patch`.
1. `noggy/update/prepare.sh <work>` recreates the source and the emulators.
2. Change and commit in `<work>/tree`. Save it back to `release.patch` with the command in `prepare.sh`.
3. `make-package.sh` builds the zip. From an unchanged tree it gives exactly the files in the 1.1 kit.
4. Put the zip in `noggy/download` and set `KIT` in `.github/workflows/noggy-os.yml`.

**The PSP emulator:** `noggy/ppsspp/build.sh`, then replace `<work>/cores/ppsspp-newest`. `muos-changes.sh` shows what's new in muOS.

**The image:** raise `noggy/image/version.txt`, update `noggy/image/RELEASE.md` (the build fills in `@SIZE@`), push, then start the build with
`gh api -X POST repos/noggy35-eng/NoGGy-OS/actions/workflows/noggy-os.yml/dispatches -f ref=main`. It takes about 15 minutes and publishes a prerelease (add `-F 'inputs[official]=true'` for an official release) with `knulli.update`, the image and checksums.

**Releasing:** consoles on 1.3 or later get updates from the releases (`noggy/image/noggy-update`). A prerelease is only offered to consoles with Update Type set to alpha, like the owner's. **Only when the owner has tried it and it's good**, take the prerelease mark off: that offers it to everyone. (1.5 went out as official before that, because the owner asked for it on 2026-12-30.) If a version ever needs a new kernel or start-up partition, leave `knulli.update` out of the release, because the updater only replaces the system file.

**Tests on a PC:** `noggy/image/test/boot-test.sh` (starts parts of the built system) and `theme-test.sh` (pictures of the theme). They can't test speed, graphics, sound or buttons. Only the console can.

## Putting a new version on the owner's card

Use the computer tools: `list_computer_folders`, then `request_computer_folder` for a folder on the card. The card has two drives, KNULLI (system) and SHARE (games and settings). Check the drive letters each time; they have been E: and F:.

1. Download `knulli.update` from the release to the computer's temp folder and check its SHA256.
2. Look at the card first: `boot/knulli` must exist, with about 2 GB free.
3. Copy it to KNULLI as `boot/noggy-copying.tmp` and check the SHA256 again on the card.
4. In `boot/firmware.sig`, set `version`, `rootfs.squashfs_md5` (lower case) and `rootfs.squashfs_size`.
5. Flush with `Write-VolumeCache`, have the owner eject the card and put it back in, and check the SHA256 once more: Windows can check from its own memory instead of the card. Then rename the copy to `boot/knulli.update`, and flush both drives.
6. If the start-up picture changed, replace `bootlogo.bmp` on KNULLI. `startup/install.py` makes it, and it must stay exactly 3,686,538 bytes.

The next start swaps the new system in. The old overlay is kept as `boot/overlay.old`. An existing card keeps its chosen theme: `ThemeSet` in `system/configs/emulationstation/es_settings.cfg` on SHARE.

The owner's laptop checks commands strictly: do deletes and edits as separate, simple steps, not in one long script.

If the card won't eject, the attached folder may be holding it: the owner closes the Claude app.

## Things learned the hard way

- The start-up program must end before the menu opens. Closing SDL on this console switches the screen, which can upset the menu.
- The console's own SDL2 can only draw on the console's chip.
- Vulkan doesn't work here: the driver has no way to show a picture on this console. PPSSPP uses OpenGL.
- `/boot/boot-custom.sh` on KNULLI runs at every start, which helps with testing.
- `system/noggy/game-logs` on SHARE has speed, heat and load for each of the last 20 games. It doesn't record frame rates.
- The console slows itself down at 80 °C.
- `system/noggy/os-version` on SHARE shows which version last finished its first-start setup.

## Where we are

- The plan since 2026-12-29: one NoGGy OS. New cards get the image, and Knulli cards get one file. The drag-and-drop kit is only a building block now.
- **1.1** runs on the real console. It froze once, on the very first start, and never since. The cause isn't proven.
- **1.2** and **1.3** were never started on the console. 1.3 added the Wi-Fi updater and the move from official Knulli.
- **1.4** is 1.8 GB smaller (`noggy/image/slim.py`) and has everything from 1.2 and 1.3, such as the still start-up picture and the matching theme. It is the first release in this repository. On 2026-12-30 it was copied to the owner's card over 1.1, with the new theme and Update Type alpha set. It didn't start for two reasons, both on the card and not in the published file:
  - The first copy of `boot/knulli` was damaged (65 MB short). Windows logged disk controller errors (event 11) around the time, so the card, reader or USB port may be bad. A good copy is on the card since 2026-12-30, checked before and after a start on the console.
  - With the good copy it stayed on "Loading...", with green lights and nothing new written on SHARE. `knulli-boot.conf` on KNULLI said `sharedevice=ANYEXTERNAL` (Storage Device in the menu; we don't know who or what chose it). Then `S11share` takes the first storage that isn't on the card. The internal memory is off in our device tree, so most likely that was the system file itself (squashfs on a loop device), read-only. Set back to `INTERNAL` on 2026-12-30, and **1.4 has started on the console since then**: the menu opens, the games are there, and our theme works.
  - The card had `es-theme-art-book-next` as its theme. The owner chose ours in the menu, and likes it.
  - Still to hear: how games run (PSP too), sound, buttons, saving, and a second start.
- **1.5** (made on 2026-12-30, not started on the console yet): the start-up screen says what it's doing, `S10noggycheck` watches whether the menu opens and leaves `boot-check.txt` on KNULLI (it must never stop a healthy menu: `test/in-console.sh` has a busy menu and a slow set-up for that; a short sleep during start-up was only tested by hand), and "any external" storage only takes USB drives. With the read-only system file as storage, the menu program quits after a few seconds and is started again forever; that was the endless "Loading...".
- The Wi-Fi updater gets its first real test with 1.5.
- All of these have the same emulators in the menus and the same settings.
- NoGGy OS is only for the original Smart Pro, by the owner's choice. Other devices may come later.

Next:
1. Hear how 1.4 runs on the owner's console, and fix whatever it shows up. Then compare frame rates with official Knulli in 3 or 4 games, for the table in `README.md`. Only publish measured numbers.
2. The flashed image has never been tried on a real card. Do that before calling it finished.
3. When both are good, take the prerelease mark off, and update `README.md` and `RELEASE.md`.
4. Then offer to remove the old copies in the computer's temp folder (`noggy-os-11`, `noggy-os-12`, `noggy-os-14`, `noggy-before-os`, `emudrop-card-7`, `EmuDrop-old-backup`). Until then they're the way back.
5. The YouTube player still needs a test on the console.

Ideas: optional emulators as downloads on the console, starting with the ones `slim.py` removes (the owner's idea; emulators only, with their licences and source links, never games or BIOS files). Only if asked: a sharpening filter for PSP games, and a regular check for new muOS speed-ups.

## Side project: building on TrimUI's own system

The owner's idea of 2026-12-30, for fun and separate from NoGGy OS. They'd like it inside the console, with the SD card only for games, and know that's risky. Nothing has been built or tried yet.

- Official firmware 1.1.1: `trimui_tg5040_20251128_v1.1.1.zip` in the releases of `trimui/firmware_smartpro`. `sd_recovery_tg5040_smart_pro_v1.1.1_20251128.zip` (2 GB) there is their recovery card; not opened yet. Don't put TrimUI's files in this repository.
- The `.awimg` isn't encrypted (`IMAGEWTY`, version 0x300, 38 files). `rootfs.fex` is a 540 MB ext4 disk: Tina Linux (OpenWrt), glibc 2.33, kernel 4.9.191. It has no RetroArch or game emulators, so those come from the SD card.
- `usr/trimui/bin/runtrimui.sh` runs every `System/starts/*.sh` on the SD card, and starts `trimui/app/MainUI` from the card instead of the built-in menu if the folder `trimui` is there. So a replacement menu can be tried without flashing. CrossMix-OS uses this.
- Our PPSSPP needs glibc 2.38 and `libpng16.so.16`, so it has to be rebuilt for this system.
- Order: try everything from the card first. Before any flashing: a checked backup of the internal memory, a charged battery, and a tested way back. Never write the bootloader. The owner has to agree to each flash.
