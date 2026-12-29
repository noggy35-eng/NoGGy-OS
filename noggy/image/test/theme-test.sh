#!/bin/bash
# Takes pictures of the theme in a PC build of the menu:  sudo ./theme-test.sh <emulationstation source> <output folder> <Knulli source> [theme]
# Writes to /userdata and /usr/share/emulationstation, so only use it on a throwaway computer (a cloud session is fine).
# Setting up on Ubuntu:
#   apt-get install libsdl2-dev libsdl2-mixer-dev libfreeimage-dev libfreetype-dev libcurl4-openssl-dev rapidjson-dev \
#     libasound2-dev libvlc-dev libgl1-mesa-dev libpulse-dev gettext cmake xvfb xdotool imagemagick libgl1-mesa-dri librsvg2-bin python3-yaml
#   git clone --recursive https://github.com/knulli-cfw/batocera-emulationstation es   # we used commit 10834d0
#   mkdir es/build && cd es/build && cmake .. -DCMAKE_BUILD_TYPE=Release -DGL=ON -DBATOCERA=ON -DKNULLI=ON -DDISABLE_KODI=ON \
#     -DENABLE_FILEMANAGER=OFF -DCMAKE_CXX_FLAGS="-O1 -DA133" && make -j4
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ES=$(realpath "$1"); mkdir -p "$2"; OUT=$(realpath "$2"); KN=$(realpath "$3"); THEME=${4:-es-theme-noggy-os}
U=/userdata/system/configs/emulationstation; [ -d /userdata/roms ] || python3 "$HERE/sample-card.py" "$ES" "$KN"
export HOME=/userdata/system LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy
shots() { # <name> <list style> <keys: "_" takes a picture, w2 waits 2 seconds>
    cat > $U/es_settings.cfg <<S
<?xml version="1.0"?>
<config><string name="ThemeSet" value="$THEME"/><string name="CollectionSystemsAuto" value="all,favorites,recent"/><string name="GamelistViewStyle" value="$2"/><bool name="InvertButtons" value="true"/><int name="ScreenSaverTime" value="0"/><bool name="updates.enabled" value="false"/></config>
S
    timeout 55 "$ES/emulationstation" --windowed --resolution 1280 720 > "$OUT/$1.log" 2>&1 & local e=$! n=0 k
    for k in $3; do case $k in _) sleep .7; import -window root "$OUT/$1-$n.png"; n=$((n+1));; w*) sleep "${k#w}";; *) xdotool key "$k"; sleep .45;; esac; done
    kill $e 2>/dev/null || true; wait $e 2>/dev/null || true
}
Xvfb :71 -screen 0 1280x720x24 >/dev/null 2>&1 & X=$!; trap 'kill $X' EXIT; export DISPLAY=:71; sleep 1
R="Right Right Right Right Right Right Right"
shots detailed detailed "w7 $R w1 _ Return w2 _ x w1 _"    # consoles, games, a menu
shots grid grid "w7 $R w1 Return w2 _"
shots basic basic "w7 $R w1 Return w2 _"
ls "$OUT"
