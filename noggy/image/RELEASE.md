> ⚠️ **In alpha testing. It may not run.** NoGGy OS 1.5 runs on one real console so far, as an update and on a new card. Games are still being tested. Keep a copy of your card if you try it.

**NoGGy OS for the original TrimUI Smart Pro.** This is Knulli (scarab, 2026/05/11) with NoGGy built in: faster emulator settings, PPSSPP 2 for PSP, 79 systems in the menus, and its own start-up screen and theme. **It only works on the original TrimUI Smart Pro**, not on the Smart Pro S, the Brick or anything else.

**New in 1.5:** the start-up screen says what it's doing, such as "Setting up NoGGy OS 1.5. This only happens once...". If the menu can't open, the screen says so after a few minutes and leaves notes in `boot-check.txt` on the KNULLI drive. **Storage Device** set to "Any external" no longer stops the menu from opening when no USB drive is plugged in: it uses the SD card then.

**New in 1.4:** 1.8 GB smaller. Emulators that weren't in the menus, the Carbon theme and files for other devices are gone, and the download is about 30% smaller. This doesn't change the speed of games.

**New in 1.3:** updates over Wi-Fi from this page, and an easy move from official Knulli by copying one file.

**Releases marked "Pre-release" are still being tested on a real console.** So far that is one Smart Pro.

### Already using Knulli or NoGGy OS? Copy one file
Your games, saves, Wi-Fi and accounts stay.

1. Coming from Knulli, it must be the release of 2026/05/11. Put the card in a computer and open the drive called KNULLI. Copy the file `knulli` from its `boot` folder to your computer. That's your way back.
2. Download `knulli.update` below and copy it into the same `boot` folder. It needs about 2 GB of free space there.
3. Check that the copy has the right size: @SIZE@ bytes.
4. Eject both KNULLI and SHARE, put the card in the console and switch it on. Leave it alone until the menu opens.

Coming from Knulli, emulator settings go back to NoGGy's once. Your old ones are kept in `system/noggy`.

**Back to Knulli:** copy the `knulli` file you saved back into `boot`, renamed to `knulli.update`. Your old settings files are in `system/noggy/before-noggy-os`.

### New card
1. Download `NoGGy-OS-…-smart-pro.img.gz`. Don't unpack it.
2. Write it to a card with [balenaEtcher](https://etcher.balena.io) or Raspberry Pi Imager. **This erases the whole card.**
3. Put the card in the console and switch it on. The first start takes longer, as it makes room for your games.
4. Copy your games to `roms` and your BIOS files to `bios` on the drive called SHARE.

If it doesn't start, put your old card back in. Nothing is written to the console itself. There's more help in the [README](https://github.com/noggy35-eng/NoGGy-OS#if-something-goes-wrong).

### Later updates
From 1.3 on: **Start > Updates & Downloads > Start Update**, with Wi-Fi on. Set **Update Type** to alpha to get test versions too.
**On 1.1 and 1.2, don't use that menu:** it would put official Knulli back. Copy the file as above.

No games or BIOS files are included. NoGGy OS is unofficial: please don't report its problems to Knulli. Thanks to [Knulli](https://knulli.org), Batocera, PPSSPP and [muOS](https://github.com/MustardOS/roux), whose work this is built on.
