#!/bin/bash
# Gets ready to build the drag-and-drop kit:  prepare.sh <work folder>
#   <work folder>/tree   the official release (2026/05/11) with release.patch on top
#   <work folder>/cores  the emulators, taken from our last kit
# Then:  make-package.sh <work>/tree c1c7de479e56691c6665723046d9f25500e5ee74 <work>/cores <version> <out.zip>
# To change the kit's settings, commit in tree, then save them again:
#   git -C <work>/tree diff --binary c1c7de479e56691c6665723046d9f25500e5ee74 HEAD > release.patch
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); REL=c1c7de479e56691c6665723046d9f25500e5ee74
KIT=${KIT:-$(ls "$HERE"/../download/NoGGy-[0-9]*-smart-pro.zip | sort -V | tail -1)}
mkdir -p "$1"; W=$(cd "$1" && pwd); [ ! -e "$W/tree" ] && [ ! -e "$W/cores" ] || { echo "$W already has a tree or cores"; exit 1; }
git init -q "$W/tree"; cd "$W/tree"
git fetch -q --depth 1 "${KNULLI:-https://github.com/knulli-cfw/knulli-linux}" $REL; git checkout -q FETCH_HEAD
git apply --index "$HERE/release.patch"
git -c user.name=NoGGy -c user.email=noggy@localhost commit -qm "NoGGy's changes"
mkdir "$W/cores" "$W/kit"; unzip -q "$KIT" 'system/noggy/*' -d "$W/kit"; N=$W/kit/system/noggy
cp "$N/files/usr/lib/libretro/"*.so "$W/cores/"; cp -r "$N/emulators/ppsspp-newest" "$W/cores/"; rm -r "$W/kit"
echo "Ready: $W/tree and $W/cores"
