#!/usr/bin/env python3
"""Takes out what NoGGy OS on the TrimUI Smart Pro can't use:  slim.py <unpacked system>
PortMaster, Pygame, network sharing and everything in the menus stay."""
import os, shutil, sys
from pathlib import Path
import xml.etree.ElementTree as ET

root, freed = Path(sys.argv[1]), {}


def drop(why, path):
    size = sum(f.lstat().st_size for f in path.rglob('*') if not f.is_dir()) if path.is_dir() else path.lstat().st_size
    freed[why] = freed.get(why, 0) + size
    shutil.rmtree(path) if path.is_dir() and not path.is_symlink() else path.unlink()


def named(folder, *patterns):
    found = [p for pattern in patterns for p in (root / folder).glob(pattern)]
    assert found, f'nothing called {patterns} in {folder}'
    return found


# Emulators that no menu entry can start.
systems = ET.parse(root / 'usr/share/emulationstation/es_systems.cfg').getroot()
offered = {(e.get('name'), c.text) for e in systems.iter('emulator') for c in e.iter('core')}
cores = {core for emulator, core in offered if emulator == 'libretro'}
for so in named('usr/lib/libretro', '*_libretro.so'):
    if so.name[:-len('_libretro.so')] not in cores:
        drop('emulators', so)
standalone = {emulator for emulator, core in offered}
for name, files in {
    'amiberry': ['amiberry'], 'hatari': ['hatari'], 'dosbox_x': ['dosbox-x'], 'dosbox_staging': ['dosbox-staging'],
    'gzdoom': ['gzdoom'], 'raze': ['raze'], 'thextech': ['thextech'], 'cgenius': ['CGeniusExe'], 'simcoupe': ['simcoupe'],
    'vice': ['x128', 'x64', 'x64sc', 'x64dtv', 'xscpu64', 'xvic', 'xpet', 'xplus4', 'xcbm2', 'xcbm5x0', 'vsid'],
}.items():
    if name not in standalone:
        for p in named('usr/bin', *files):
            drop('emulators', p)
# Data for them. The first is for the big MAME core, the second for an old one.
if 'mame' not in cores:
    drop('emulator data', root / 'usr/share/lr-mame')
if 'mame0139' not in cores:
    drop('emulator data', root / 'usr/share/knulli/datainit/bios/mame2010')
for name in ('dosbox-x', 'dosbox-staging', 'gzdoom', 'raze', 'corsix-th', 'vice'):
    drop('emulator data', root / 'usr/share' / name)

drop('Carbon theme', root / 'usr/share/emulationstation/themes/es-theme-carbon')
for p in named('usr/bin', 'mariadb*', 'mysql*', 'mytop', 'my_print_defaults', 'replace'):
    drop('database tools', p)
drop('other consoles', root / 'lib/modules/4.9.191_v90s')
# Firmware for chips it doesn't have. The loose files, the built-in Wi-Fi (XR829) and Realtek USB adapters stay.
for p in (root / 'lib/firmware').iterdir():
    if p.is_dir() and not p.is_symlink() and p.name not in ('rtlwifi', 'rtl_bt', 'rtlbt', 'rtl_nic', 'realtek', 'xr819', 'powervr'):
        drop('other consoles', p)
# A file server nobody asked for. Sharing with Windows (Samba) and SSH stay.
drop('background programs', root / 'etc/init.d/S60nfs')

# Links that now lead nowhere.
for folder in ('usr/bin', 'lib/firmware'):
    for p in list((root / folder).iterdir()):
        if p.is_symlink() and not os.readlink(p).startswith('/') and not p.exists():
            drop('leftover links', p)

for core in cores:
    assert (root / f'usr/lib/libretro/{core}_libretro.so').exists(), f'{core} is in the menus but missing'
for f in ('boot_xr829.bin', 'etf_xr829.bin', 'fw_xr829.bin', 'fw_xr829_bt.bin', 'sdd_xr829.bin', 'rtlwifi/rtl8192cufw.bin'):
    assert (root / 'lib/firmware' / f).exists(), f'{f} is missing'
for why, size in freed.items():
    print(f'  {why}: {size >> 20} MB')
print(f'  Together: {sum(freed.values()) >> 20} MB')
