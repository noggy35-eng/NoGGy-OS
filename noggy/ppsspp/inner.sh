#!/bin/bash
# Runs inside the build container, called by build.sh: SDL3 and SDL3_ttf, then PPSSPP. Output in /d.
set -euo pipefail
J=$1; F="-O2 -mcpu=cortex-a53 -mbranch-protection=none"
T="-G Ninja -DCMAKE_TOOLCHAIN_FILE=/w/toolchain.cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/w/inst"
cmake -S /w/SDL3-3.4.22 -B /w/b1 $T -DCMAKE_C_FLAGS="$F" -DSDL_SHARED=ON -DSDL_STATIC=OFF -DSDL_TESTS=OFF -DSDL_TEST_LIBRARY=OFF -DSDL_EXAMPLES=OFF -DSDL_RPATH=OFF -DSDL_UNIX_CONSOLE_BUILD=ON -DSDL_X11=OFF -DSDL_WAYLAND=OFF -DSDL_RPI=OFF -DSDL_VIVANTE=OFF -DSDL_OPENVR=OFF -DSDL_OPENGL=OFF -DSDL_OPENGLES=ON -DSDL_VULKAN=ON -DSDL_RENDER_VULKAN=OFF -DSDL_RENDER_GPU=OFF -DSDL_JACK=OFF -DSDL_SNDIO=OFF -DSDL_OSS=OFF -DSDL_LIBURING=OFF -DSDL_FRIBIDI=OFF -DSDL_LIBTHAI=OFF -DSDL_IBUS=OFF -DSDL_DBUS=OFF -DSDL_LIBUDEV=ON -DSDL_HIDAPI_LIBUSB=OFF -DSDL_MALI=ON -DSDL_KMSDRM=OFF -DSDL_OFFSCREEN=OFF
ninja -C /w/b1 -j$J install
cmake -S /w/SDL3_ttf-3.2.2 -B /w/b2 -G Ninja -DCMAKE_TOOLCHAIN_FILE=/w/toolchain.cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/w/inst -DCMAKE_PREFIX_PATH=/w/inst -DSDL3_DIR=/w/inst/lib/cmake/SDL3 -DCMAKE_C_FLAGS="$F" -DBUILD_SHARED_LIBS=ON -DSDLTTF_SAMPLES=OFF -DSDLTTF_VENDORED=OFF -DSDLTTF_HARFBUZZ=OFF -DSDLTTF_PLUTOSVG=OFF
ninja -C /w/b2 -j$J install
F="-pipe -fsigned-char -mcpu=cortex-a53 -mtune=cortex-a53 -g0 -mbranch-protection=none -fno-stack-clash-protection -U_FORTIFY_SOURCE -D_LARGEFILE_SOURCE -D_LARGEFILE64_SOURCE -D_FILE_OFFSET_BITS=64 -O2 -fno-pie -fno-stack-protector -fno-plt -fno-semantic-interposition -ffunction-sections -fdata-sections"
L="-no-pie -Wl,-z,relro -Wl,-z,now -Wl,-O1 -Wl,--as-needed -Wl,--gc-sections -static-libstdc++ -static-libgcc"
L="$L -Wl,--version-script=/w/export.map"
setup() { # <extra compiler flags> <extra linker flags>
cmake -S /w/src -B /w/b -G Ninja -DCMAKE_TOOLCHAIN_FILE=/w/toolchain.cmake -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF -DSDL3_DIR=/w/inst/lib/cmake/SDL3 -DSDL3_ttf_DIR=/w/inst/lib/cmake/SDL3_ttf -DCMAKE_SKIP_RPATH=ON \
 -DUSE_SYSTEM_FFMPEG=OFF -DUSE_FFMPEG=ON -DUSING_FBDEV=ON -DUSING_EGL=ON -DUSING_GLES2=ON -DARM=ON -DARM64=ON -DVULKAN=ON -DARM_NO_VULKAN=OFF -DUSE_VULKAN_DISPLAY_KHR=ON -DUSING_X11=OFF -DUSING_X11_VULKAN=OFF -DUSE_WAYLAND_WSI=OFF -DCMAKE_DISABLE_FIND_PACKAGE_X11=ON -DCMAKE_DISABLE_FIND_PACKAGE_Fontconfig=ON -DUSE_DISCORD=OFF -DUNITTEST=OFF -DSIMULATOR=OFF -DUSE_CCACHE=OFF -DCMAKE_DISABLE_FIND_PACKAGE_Git=ON -DHEADLESS=ON \
 -DCMAKE_C_FLAGS="$F $1" -DCMAKE_CXX_FLAGS="$F $1" -DCMAKE_ASM_FLAGS="-mcpu=cortex-a53" -DCMAKE_CXX_STANDARD_LIBRARIES="-lGLESv2 -lEGL" -DCMAKE_EXE_LINKER_FLAGS="$L $1 $2 -Wl,-rpath-link,/w/inst/lib"
}
# 1. A version that keeps count of what it runs. 2. It plays a small game we wrote, without a real graphics driver.
# 3. The final version, arranged around what was used most.
rm -rf /w/prof; setup "-fprofile-generate=/w/prof -fprofile-update=prefer-atomic" ""
ninja -C /w/b -j$J PPSSPPHeadless
aarch64-linux-gnu-gcc-13 -w -O2 -shared -fPIC -o /tmp/stub.so /w/train/stub.c
HOME=/tmp PPSSPP_BENCH=1 timeout 1200 qemu-aarch64 -L / -E LD_LIBRARY_PATH=/w/inst/lib -E LD_PRELOAD=/tmp/stub.so \
  /w/b/PPSSPPHeadless --graphics=gles --timeout=1000 /w/train/bench60.prx | tee /tmp/train.log
grep -q "a133bench frames=60 cpu=331ab3eb" /tmp/train.log || { echo "The training game went wrong"; exit 1; }
setup "-fprofile-use=/w/prof -fprofile-partial-training -fprofile-correction -Wno-missing-profile -Wno-coverage-mismatch -flto=$J" "-O2"
ninja -C /w/b -j$J PPSSPPSDL
S=aarch64-linux-gnu-strip
$S -s -o /d/PPSSPP /w/b/PPSSPPSDL; for l in libSDL3 libSDL3_ttf; do $S -s -o /d/lib/$l.so.0 /w/inst/lib/$l.so.0; done
cd /tmp; apt-get update -q; apt-get download -q libvulkan1:arm64; dpkg -x libvulkan1*.deb x; $S -s -o /d/lib/libvulkan.so.1 "$(find x -name 'libvulkan.so.1.*' -type f)"
