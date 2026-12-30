#!/bin/bash
# Builds the start-up screen program for the console: startup/progressbar.
#   build.sh <unpacked system folder>     (the console's own SDL libraries are used)
# Needs g++-aarch64-linux-gnu, libsdl2-dev and libsdl2-ttf-dev, with a glibc no newer than the console's (2.40).
set -euo pipefail
cd "$(dirname "$0")"; R=$(realpath "$1"); I=$(mktemp -d); trap 'rm -rf "$I"' EXIT
cp -r /usr/include/SDL2 "$I/"; cp /usr/include/*/SDL2/_real_SDL_config.h "$I/SDL2/SDL_config.h"
aarch64-linux-gnu-g++ -O2 -mcpu=cortex-a53 -Wall -DSDL_DISABLE_IMMINTRIN_H -DSDL_DISABLE_MMINTRIN_H -DSDL_DISABLE_XMMINTRIN_H -DSDL_DISABLE_EMMINTRIN_H -DSDL_DISABLE_PMMINTRIN_H -isystem "$I" -o progressbar startup.cpp \
    "$R/usr/lib/libSDL2-2.0.so.0" "$R/usr/lib/libSDL2_ttf-2.0.so.0" -static-libstdc++ -static-libgcc -Wl,--allow-shlib-undefined -s
