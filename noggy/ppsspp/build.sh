#!/bin/bash
# Builds PPSSPP 2.0.2 (the official one plus patches/ppsspp: muOS's speed-ups and ours), with SDL3, for the TrimUI Smart Pro.
#   ./build.sh [out_dir] [jobs]
# Needs docker (dockerd running), ARM64 emulation, patchelf and internet access for the first run.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); O=$(realpath -m "${1:-$H/out}"); J=${2:-3}; K=$H/work; mkdir -p "$K" "$O"
if [ ! -f "$K/src/.complete" ]; then
  if [ ! -f "$K/src/.patched" ]; then
    rm -rf "$K/src"; git clone --depth 1 -b v2.0.2 https://github.com/hrydgard/ppsspp.git "$K/src"
    for p in "$H"/patches/ppsspp/*.patch; do git -C "$K/src" apply --index --whitespace=nowarn "$p"; done
    touch "$K/src/.patched"
  fi
  git -C "$K/src" submodule update --init --depth 1 $(git -C "$K/src" ls-tree -r HEAD | grep '^160000' | cut -f2 | grep -v 'macOS\|frametests\|pspautotests\|oboe')
  git -C "$K/src/ext/armips" submodule update --init --depth 1
  # The build box can't read the version from git.
  sed -i 's/"unknown"/"v2.0.2"/; s/^find_package(Git)/# &/' "$K/src/git-version.cmake"
  patch -d "$K/src" -p1 -N -s < "$H/patches/train/headless-train-settings.patch"   # only for the training
  touch "$K/src/.complete"
fi
get() { # <name> <address> <sha256>
  [ -d "$K/$1" ] && return; curl -fsSL -o "$K/$1.tar.gz" "$2"; echo "$3  $K/$1.tar.gz" | sha256sum -c -; tar xzf "$K/$1.tar.gz" -C "$K"
  [ "$1" != SDL3-3.4.22 ] || for p in "$H"/patches/sdl3/*.patch; do patch -d "$K/$1" -p1 -N -s < "$p"; done; }
get SDL3-3.4.22 https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-3.4.22.tar.gz 60311d7eb782ba4db8dcf29c01c25e04071973a464a31dd96016dcdbe3ec9427
get SDL3_ttf-3.2.2 https://github.com/libsdl-org/SDL_ttf/releases/download/release-3.2.2/SDL3_ttf-3.2.2.tar.gz 63547d58d0185c833213885b635a2c0548201cc8f301e6587c0be1a67e1e045d
docker image inspect ppsspp-a133 >/dev/null 2>&1 || docker build --network host \
  --build-arg http_proxy="${http_proxy:-}" --build-arg https_proxy="${https_proxy:-}" -t ppsspp-a133 "$H/docker"
cp -r "$H/toolchain.cmake" "$H/inner.sh" "$H/export.map" "$H/train" "$K/"
D=$O/ppsspp-newest; rm -rf "$D"; mkdir -p "$D/lib"
docker run --rm -v "$K:/w" -v "$D:/d" ppsspp-a133 bash /w/inner.sh "$J"
# Every graphics function it needs has to be in the console's driver.
missing=$(docker run --rm -v "$D:/d" ppsspp-a133 aarch64-linux-gnu-nm -D --undefined-only /d/PPSSPP | awk '{print $2}' | sed 's/@.*//' | grep '^e\?gl' | sort -u | comm -23 - "$H/console-gl-symbols.txt")
[ -z "$missing" ] || { echo "Not in the console's graphics driver: $missing"; exit 1; }
patchelf --set-rpath '$ORIGIN/lib' "$D/PPSSPP"; patchelf --set-rpath '$ORIGIN' "$D"/lib/libSDL3*.so.0
printf '{\n    "file_format_version": "1.0.0",\n    "ICD": {\n        "library_path": "libVK_IMG.so.1",\n        "api_version": "1.3.225"\n    }\n}\n' > "$D/lib/vulkan.json"
cp -r "$K/src/assets" "$D/"; rm -rf "$D/assets/debugger" "$D/assets/upload"
echo "done: $D"
