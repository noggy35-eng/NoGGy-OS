#!/bin/sh
# The part of boot-test.sh that runs in the console's own system.
cat /usr/share/knulli/knulli.version
echo "theme for new cards: $(grep ThemeSet /usr/share/knulli/datainit/system/configs/emulationstation/es_settings.cfg)"
echo "console icons: $(ls /usr/share/emulationstation/themes/es-theme-noggy-os/icons | wc -l)"
# Every emulator in the menus can load its libraries.
python3 - <<'P' || exit 1
import os, subprocess, xml.etree.ElementTree as E
r = E.parse('/usr/share/emulationstation/es_systems.cfg').getroot()
cores = sorted({c.text for e in r.iter('emulator') if e.get('name') == 'libretro' for c in e.iter('core')})
files = [f'/usr/lib/libretro/{c}_libretro.so' for c in cores] + ['/usr/bin/' + p for p in (
    'retroarch', 'PPSSPP', 'flycast', 'mupen64plus', 'scummvm', 'emulationstation', 'mpv', 'moonlight', 'python3')]
bad = []
for f in files:
    out = subprocess.run(['/lib/ld-linux-aarch64.so.1', '--list', f], capture_output=True, text=True)
    if not os.path.exists(f) or 'not found' in out.stdout + out.stderr:
        bad.append(f)
print(f'FAILED: these cannot load: {bad}' if bad else f'ok: all {len(files)} emulators and programs can load')
raise SystemExit(bool(bad))
P
# A new card, then one that comes from official Knulli, then an update of a card with NoGGy OS.
D=/usr/share/knulli/datainit/system; U=/userdata/system; E=configs/emulationstation; n=0
is() { if eval "$2"; then echo "ok: $1"; else echo "FAILED: $1"; n=1; fi; }
card() { rm -rf $U /userdata/roms; mkdir -p $U/$E; cp $D/knulli.conf $U/; cp $D/$E/es_settings.cfg $U/$E/; }
card; sh /etc/init.d/S13noggy start
is "new card: nothing to move" "[ ! -e $U/noggy/moved-in.txt ] && cmp -s $D/knulli.conf $U/knulli.conf"
is "new card: the report is in Ports" "[ -f \"/userdata/roms/ports/NoGGy Report.sh\" ]"
card; echo old > /boot/bootlogo.bmp; sed -i -e "s/^system.telemetry=0/system.telemetry=1/" $U/knulli.conf
printf "%s\n" "psp.emulator=gone" "psp.core=gone" "n64.ratio=16/9" "wifi.ssid=test" "global.retroachievements.username=me" >> $U/knulli.conf
sed -i s/noggy-os/art-book-next/ $U/$E/es_settings.cfg; mkdir -p $U/configs/ppsspp/PSP/SYSTEM; echo x > $U/configs/ppsspp/PSP/SYSTEM/ppsspp.ini
sh /etc/init.d/S13noggy start; cat $U/noggy/moved-in.txt
is "from Knulli: the usage report is off, and our update check is on" "grep -q ^updates.enabled=1 $U/knulli.conf && grep -q ^system.telemetry=0 $U/knulli.conf"
is "from Knulli: old emulator settings are gone" "! grep -qE \"^psp.(emulator|core)|^n64.ratio\" $U/knulli.conf && [ ! -e $U/configs/ppsspp/PSP/SYSTEM/ppsspp.ini ]"
is "from Knulli: Wi-Fi and accounts stay" "grep -q ^wifi.ssid=test $U/knulli.conf && grep -q ^global.retroachievements.username=me $U/knulli.conf"
is "from Knulli: our theme" "grep -q es-theme-noggy-os $U/$E/es_settings.cfg"
is "from Knulli: our first picture" "cmp -s /usr/share/noggy/bootlogo.bmp /boot/bootlogo.bmp"
is "from Knulli: the old settings are kept" "grep -q ^psp.emulator=gone $U/noggy/before-noggy-os/knulli.conf"
echo psp.ratio=16/9 >> $U/knulli.conf; sed -i s/es-theme-noggy-os/es-theme-other/ $U/$E/es_settings.cfg; echo 0 > $U/noggy/os-version; cp $U/knulli.conf /tmp/before
sh /etc/init.d/S13noggy start
is "update of NoGGy OS: settings and theme stay" "cmp -s /tmp/before $U/knulli.conf && grep -q es-theme-other $U/$E/es_settings.cfg && cmp -s /usr/share/knulli/noggy.version $U/noggy/os-version"
is "the first start is done before the menu opens" "grep -q \"S13noggy)\" /etc/init.d/rcS"

export NOGGY_API=http://127.0.0.1:8099/releases; M="$(cat /usr/share/knulli/noggy.version)"
python3 /userdata/sdl/fake-github.py "$M" & W=$!; sleep 4
is "updates: test versions are not offered" "[ -z \"$(knulli-update-check)\" ]"
knulli-settings-set updates.type alpha
is "updates: test versions are offered if wanted" "[ \"$(knulli-update-check)\" = \"NoGGy OS 99.1\" ]"
knulli-upgrade > /tmp/up; r=$?; tail -1 /tmp/up
is "updates: a damaged download changes nothing" "[ $r = 1 ] && [ ! -e /boot/boot/knulli.update ] && grep -q \"NoGGy OS 0\" /boot/boot/firmware.sig"
touch /tmp/good; knulli-upgrade > /tmp/up; r=$?; grep -c ">>>" /tmp/up; tail -1 /tmp/up
is "updates: works, also when the connection drops" "[ $r = 0 ] && [ -e /tmp/dropped ] && cmp -s /tmp/new-system /boot/boot/knulli.update"
is "updates: the version file fits" "grep -q \"NoGGy OS 99.1 (scarab\" /boot/boot/firmware.sig && grep -q $(md5sum < /tmp/new-system | cut -d\  -f1) /boot/boot/firmware.sig && grep -q boot.img_md5=1 /boot/boot/firmware.sig"
is "updates: no leftovers" "[ -z \"$(ls $U/upgrade)\" ] && [ $(ls /boot/boot | wc -l) = 3 ]"
b=$(wc -l < /tmp/downloads); knulli-upgrade > /tmp/up
is "updates: nothing is downloaded twice" "tail -1 /tmp/up | grep -q ready && [ $b = $(wc -l < /tmp/downloads) ]"
kill $W
is "updates: no internet gives a clear message" "knulli-upgrade | tail -1 | grep -q reach"

cd /userdata/sdl; [ -e libSDL2-2.0.so.0 ] || ln -s "$(ls | grep libSDL2 | head -1)" libSDL2-2.0.so.0
export LD_LIBRARY_PATH=/userdata/sdl SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software
echo /etc/init.d/S12populateshare > /tmp/status.txt; /usr/bin/progressbar & P=$!; sleep 4
[ -d /proc/$P ] && echo "start-up screen: running" || { echo "FAILED: the start-up screen stopped by itself"; exit 1; }
echo /etc/init.d/S99userservices > /tmp/status.txt; sleep 3
[ -d /proc/$P ] && { echo "FAILED: the start-up screen did not end"; exit 1; }
wait $P && echo "start-up screen: ended properly" || n=1; exit $n
