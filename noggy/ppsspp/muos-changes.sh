#!/bin/bash
# Shows what muOS changed for the TrimUI Smart Pro and its PSP emulator since we last took something from it.
#   ./muos-changes.sh          the list of changes
#   ./muos-changes.sh -d       the changes themselves as well
# After taking something over, put muOS's new commit in muos-base.txt.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); BASE=$(cat "$H/muos-base.txt"); C=${MUOS:-$H/work/muos}
[ -d "$C/.git" ] || git clone -q --filter=blob:none --no-checkout https://github.com/MustardOS/roux "$C"
git -C "$C" fetch -q origin HEAD; NEW=$(git -C "$C" rev-parse FETCH_HEAD)
OURS=(packages/patches/ppsspp packages/patches/sdl3-video packages/recipes/emulator/ppsspp.roux device/tui-spoon device/platform/a133 packages/patches/sdl2-video/a133)
echo "muOS, from ${BASE:0:8} to ${NEW:0:8}"
[ "$BASE" != "$NEW" ] || { echo "Nothing new."; exit 0; }
echo; echo "== Touching this console or its PSP emulator"
git -C "$C" log --date=short --format='%h %ad %s' "$BASE..$NEW" -- "${OURS[@]}" | cut -c1-300
git -C "$C" diff --stat "$BASE" "$NEW" -- "${OURS[@]}" | cat
echo; echo "== Other changes that name the chip or console"
git -C "$C" log --date=short --format='%h %ad %s %b' -i -E --grep='a133|smart pro|trimui|spoon' "$BASE..$NEW" | cut -c1-300
[ "${1:-}" != -d ] || git -C "$C" diff "$BASE" "$NEW" -- "${OURS[@]}"
