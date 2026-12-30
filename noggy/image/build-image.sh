#!/bin/bash
# Builds NoGGy OS: the official Knulli image for the TrimUI Smart Pro with NoGGy built in.
#   build-image.sh <official .img.gz> <unpacked NoGGy package> <version> <output folder>
# <unpacked NoGGy package>: the folder that noggy/update/make-package.sh makes (pkg, with KEEP set).
# Makes NoGGy-OS-<version>-smart-pro.img.gz (to flash) and knulli.update (the system alone, to update a card).
# Needs root, squashfs-tools, mtools, ImageMagick, qemu-aarch64-static and about 12 GB free. WORK=<folder> sets the working folder.
set -euo pipefail
SRC=$(realpath "$1"); KIT=$(realpath "$2")/system/noggy; VER=$3; mkdir -p "$4"; OUT=$(realpath "$4")
HERE=$(cd "$(dirname "$0")" && pwd)
[ -n "${WORK:-}" ] || { WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT; }
W=$WORK; R=$W/root; mkdir -p "$W"
OFF=55574528                          # start of the KNULLI (boot-resource) partition
export MTOOLS_SKIP_CHECK=1
die() { echo "FAILED: $*"; exit 1; }
sum() { sha256sum < "$1" | cut -d' ' -f1; }

echo "== Opening the official image"
gzip -dc "$SRC" | dd of="$W/new.img" bs=4M conv=sparse iflag=fullblock status=none
I="$W/new.img@@$OFF"
[ "$(mtype -i "$I" ::/boot/knulli.board | tr -d '[:space:]')" = trimui-smart-pro ] || die "not a Smart Pro image"
mcopy -n -i "$I" ::/boot/knulli "$W/old.sqfs"; mcopy -n -i "$I" ::/boot/firmware.sig "$W/firmware.sig"
rm -rf "$R"; unsquashfs -q -n -d "$R" "$W/old.sqfs"; rm "$W/old.sqfs"

echo "== Checking that both halves fit together"
(cd "$KIT" && sha256sum -c --quiet files.sha256) || die "the NoGGy package is damaged"
PY=$(cd "$R" && ls -d usr/lib/python3*/site-packages/configgen)
while read -r s f; do
    [ "$(sum "$R/${f/@CONFIGGEN@/$PY}")" = "$s" ] || die "$f differs from the release NoGGy was made for"
done < "$KIT/official.sha256"

echo "== Building NoGGy in"
S=$W/stage; rm -rf "$S"; mkdir -p "$S/$PY" "$S/usr/share/noggy/card/system/noggy" "$S/usr/share/noggy/card/roms/ports" "$S/etc/init.d"
cp -r "$KIT/files/." "$S/"; cp -r "$KIT/configgen/." "$S/$PY/"
cp -r "$KIT/emulators/ppsspp-newest" "$S/usr/share/noggy/"
cp -r "$KIT/screen.sh" "$KIT/screen.py" "$KIT/threads.sh" "$KIT/fonts" "$S/usr/share/noggy/card/system/noggy/"
cp "$KIT/../../roms/ports/NoGGy Report.sh" "$S/usr/share/noggy/card/roms/ports/"
cp "$HERE/S10noggycheck" "$HERE/S13noggy" "$S/etc/init.d/"
cp "$KIT/choices.py" "$S/usr/share/noggy/"
mkdir -p "$S/usr/bin"; cp "$HERE/noggy-update" "$S/usr/bin/knulli-upgrade"; cp "$HERE/noggy-update" "$S/usr/bin/knulli-update-check"
# With the console's own Python, as the compiled files only work for the version that made them.
qemu-aarch64-static -L "$R" "$R/$(cd "$R" && ls usr/bin/python3.[0-9]* | grep -E 'python3\.[0-9]+$' | head -1)" -I -m compileall -q -s "$S" -p / --invalidation-mode checked-hash "$S/$PY" || die "the settings scripts don't compile"
find "$S" -type d -exec chmod 755 {} +; find "$S" -type f -exec chmod 644 {} +
chmod 755 "$S"/usr/bin/* "$S"/usr/lib/libretro/*.so "$S"/usr/share/knulli/configgen/scripts/*.sh "$S"/etc/init.d/S1?noggy* "$S/usr/share/noggy/ppsspp-newest/PPSSPP" "$S"/usr/share/noggy/ppsspp-newest/lib/*.so*
echo "$VER" > "$S/usr/share/knulli/noggy.version"
BASE=$(cat "$R/usr/share/knulli/knulli.version")
echo "NoGGy OS $VER ($BASE)" > "$S/usr/share/knulli/knulli.version"
chown -R root:root "$S"; cp -a "$S/." "$R/"
# Knulli's anonymous usage report is off. The update check looks at NoGGy's own page.
C=$R/usr/share/knulli/datainit/system/knulli.conf
sed -i 's/^system.telemetry=1/system.telemetry=0/' "$C"
grep -q '^updates.enabled=1' "$C" && grep -q '^system.telemetry=0' "$C" || die "the first settings file has changed"
# S13noggy has to finish before the menu starts, and the start-up runs most scripts side by side.
sed -i 's/| \*S12populateshare)/| *S12populateshare | *S13noggy)/' "$R/etc/init.d/rcS"
grep -q 'S13noggy)' "$R/etc/init.d/rcS" || die "the start-up order has changed"

# "Any external" storage took the first disk that isn't the card, which can be the system file itself: read-only, so the menu
# couldn't open. Only USB drives count now. Without one, Knulli's own code goes back to the card.
F=$R/etc/init.d/S11share
sed -i -e 's/| grep -F TYPE= | grep -F UUID= | grep -vE "^${PARTPREFIX}" |/| grep -E "^\/dev\/sd" | grep -F TYPE= | grep -F UUID= |/' \
       -e 's/LDEVICE=$(blkid | grep -vE "^${PARTPREFIX}" |/LDEVICE=$(blkid | grep -E "^\/dev\/sd" | grep -F TYPE= | grep -F UUID= |/' "$F"
[ "$(grep -c 'blkid | grep -E "^/dev/sd"' "$F")" = 2 ] && ! grep -q 'grep -vE' "$F" || die "the storage script has changed"

python3 -I "$HERE/startup/install.py" "$R" "$W/bootlogo.bmp" || die "the start-up screen doesn't fit this release"
cp "$W/bootlogo.bmp" "$R/usr/share/noggy/"

echo "== Taking out what this console can't use"
python3 -I "$HERE/slim.py" "$R" || die "could not slim the system down"

echo "== Packing the system"
U=$OUT/knulli.update; rm -f "$U"
mksquashfs "$R" "$U" -noappend -comp zstd -b 131072 -no-progress -quiet
[ -n "${KEEP_ROOT:-}" ] || rm -rf "$R"
sed -i -e "s/^rootfs.squashfs_md5=.*/rootfs.squashfs_md5=$(md5sum "$U" | cut -d' ' -f1)/" \
       -e "s/^rootfs.squashfs_size=.*/rootfs.squashfs_size=$(stat -c%s "$U")/" \
       -e "s|^version=.*|version=\"NoGGy OS $VER ($BASE)\"|" "$W/firmware.sig"

echo "== Making the image"
# Blank the old system file first, or its leftovers double the download size.
# FAT32 layout of the official image: 4 KiB clusters, 32 reserved sectors, two FATs of 10224.
[ "$(minfo -i "$I" :: | awk -F'[ =]+' '/^cluster size/{print $3} /^Big fatlen/{print $3}' | tr '\n' ' ')" = "8 10224 " ] || die "unexpected partition layout"
DATA=$((OFF + (32 + 2 * 10224) * 512))
mshowfat -i "$I" ::/boot/knulli | grep -oE '<[0-9]+(-[0-9]+)?>' | tr -d '<>' | while IFS=- read -r a b; do
    fallocate -p -o $((DATA + (a - 2) * 4096)) -l $(((${b:-$a} - a + 1) * 4096)) "$W/new.img"
done
[ "$(mtype -i "$I" ::/bootlogo.bmp | wc -c)" = "$(stat -c%s "$W/bootlogo.bmp")" ] || die "the boot logo has changed size"
mdel -i "$I" ::/boot/knulli ::/boot/firmware.sig ::/bootlogo.bmp
mcopy -i "$I" "$W/bootlogo.bmp" ::/bootlogo.bmp
mcopy -i "$I" "$U" ::/boot/knulli; mcopy -i "$I" "$W/firmware.sig" ::/boot/firmware.sig
N=NoGGy-OS-$VER-smart-pro.img.gz
$(command -v pigz || echo gzip) -c "$W/new.img" > "$OUT/$N"
(cd "$OUT" && sha256sum "$N" knulli.update > SHA256SUMS && ls -l "$N" knulli.update)
