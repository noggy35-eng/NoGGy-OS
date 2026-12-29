#!/bin/bash
# NoGGy OS start-up check, for a console that doesn't reach the menu.
# Copy it to the top folder of the KNULLI drive, start the console, wait 3 minutes. Delete it from the card afterwards.
# After 60 seconds it notes how far the console got. If the menu isn't there, it ends the start-up picture and the menu
# program once, so that the menu starts again, and looks once more after 120 seconds.
# The notes are in system/noggy/boot-check.txt on SHARE, or in boot-check.txt on KNULLI if SHARE didn't open.
[ "$1" = start ] || exit 0
ready() { [ -e /tmp/emulationstation.ready ]; }
look() {
    echo "######## about $1 seconds after start-up began"
    cat /usr/share/knulli/knulli.version
    echo "last step: $(cat /tmp/status.txt)"
    echo "menu ready: $(ready && echo yes || echo no)"
    echo "first start done for: $(cat /userdata/system/noggy/os-version)"
    grep ThemeSet /userdata/system/configs/emulationstation/es_settings.cfg
    echo "== steps"; cat /var/run/boot.log
    echo "== programs: number, state, what it waits for, name"
    for p in /proc/[0-9]*; do
        n=$(tr '\0' ' ' < "$p/cmdline" | cut -c1-90); [ -n "$n" ] || continue
        echo "${p#/proc/} $(sed 's/.*) \(.\).*/\1/' "$p/stat") $(cat "$p/wchan") $n"
    done
    echo "== waiting in the kernel"
    for n in progressbar emulationstation S13noggy pvrsrvctl; do
        for i in $(pidof -x $n); do echo "-- $n $i"; cat "/proc/$i/stack"; done
    done
    echo "== space and memory"; df -h; free
    echo "== menu log"; ls -l /userdata/system/configs/emulationstation/es_log.txt; tail -30 /userdata/system/configs/emulationstation/es_log.txt
    echo "== kernel"; dmesg | tail -150
}
keep() {
    if grep -q ' /userdata ' /proc/mounts; then
        mkdir -p /userdata/system/noggy; cp /tmp/boot-check.txt /userdata/system/noggy/boot-check.txt
    else
        mount -o remount,rw /boot; cp /tmp/boot-check.txt /boot/boot-check.txt; sync; mount -o remount,ro /boot
    fi
    sync
}
(
    sleep "${FIRST:-60}"; look 60 > /tmp/boot-check.txt 2>&1; keep
    ready && exit
    echo "######## starting the menu again" >> /tmp/boot-check.txt
    killall -9 progressbar emulationstation >> /tmp/boot-check.txt 2>&1
    sleep "${SECOND:-60}"; look 120 >> /tmp/boot-check.txt 2>&1; keep
) > /dev/null 2>&1 &
