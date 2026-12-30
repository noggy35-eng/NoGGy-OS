#!/bin/bash
# Starts parts of a built system on a PC, with the console's own programs:  sudo ./boot-test.sh <knulli.update>
# Checks the version, the theme, the first start on new and used cards, updates, and the start-up screen. It can't test the graphics chip, sound, buttons or the menu.
# Needs root, squashfs-tools, unzip, and qemu-user-static with ARM64 registered in binfmt_misc.
set -euo pipefail
SDL=https://files.pythonhosted.org/packages/py2.py3/p/pysdl2-dll/pysdl2_dll-2.32.10-py2.py3-none-manylinux_2_28_aarch64.whl
IMG=$(realpath "$1"); T=$(mktemp -d); mkdir "$T"/{o,u,w,n}
trap 'umount -R "$T/n" 2>/dev/null || true; umount "$T/o" 2>/dev/null || true; umount "$T/s" 2>/dev/null || true; rm -rf --one-file-system "$T"' EXIT
mount -o loop,ro "$IMG" "$T/o" 2>/dev/null || { rmdir "$T/o"; unsquashfs -q -n -d "$T/o" "$IMG"; }
mkdir "$T/s"; mount -t tmpfs tmpfs "$T/s"; mkdir "$T/s"/{u,w}
mount -t overlay overlay -o "lowerdir=$T/o,upperdir=$T/s/u,workdir=$T/s/w" "$T/n"
mount -t tmpfs tmpfs "$T/n/userdata"; mount -t tmpfs tmpfs "$T/n/tmp"; mount --bind /dev "$T/n/dev"
# The console's SDL only draws on the console's own chip, so borrow one that can draw nowhere.
mkdir "$T/n/userdata/sdl"; curl -sfL --retry 3 -o "$T/sdl.whl" "$SDL"; unzip -qj "$T/sdl.whl" '*libSDL2-2.0.so*' -d "$T/n/userdata/sdl"
mount -t tmpfs tmpfs "$T/n/boot"; mkdir "$T/n/boot/boot"; echo trimui-smart-pro > "$T/n/boot/boot/knulli.board"
printf '%s\n' '[metadata]' 'version="NoGGy OS 0 (scarab 2026/05/11 21:44)"' '[partitions]' 'rootfs.squashfs_md5=0' 'rootfs.squashfs_size=0' 'boot.img_md5=1' > "$T/n/boot/boot/firmware.sig"
cp "$(dirname "$(realpath "$0")")"/{in-console.sh,fake-github.py} "$T/n/userdata/sdl/"
# In a process space of its own, so that nothing keeps running and the tests can only stop their own programs.
timeout 200 unshare -pf --kill-child --mount-proc="$T/n/proc" chroot "$T/n" /bin/sh /userdata/sdl/in-console.sh
