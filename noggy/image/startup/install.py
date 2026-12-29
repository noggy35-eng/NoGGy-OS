"""Puts the NoGGy OS start-up screens and theme in an unpacked system, for build-image.sh.
   install.py <system folder> <boot logo to make>
First comes the boot logo, before Linux is running. Then progressbar shows the same picture, and
the menu shows it while it loads, with its own bar in the same place."""
import pathlib, shutil, struct, subprocess, sys

here = pathlib.Path(__file__).parent
root, logo = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
es, art = root / 'usr/share/emulationstation', root / 'usr/share/noggy/startup'


def convert(name, fmt):
    return subprocess.run(['convert', here / name, '-alpha', 'on', '-depth', '8', fmt], check=True, capture_output=True).stdout


# The same kind of file as the official logo, as the console's start-up chip reads it:
# 32 bits a pixel, bottom row first, with a 124 byte header.
w, h = 1280, 720
raw, row = convert('startup.png', 'bgra:-'), w * 4
assert len(raw) == row * h
head = struct.pack('<IiiHHIIiiII', 124, w, h, 1, 32, 3, row * h, 2835, 2835, 0, 0)
head += struct.pack('<4I', 0xff0000, 0xff00, 0xff, 0xff000000) + b'BGRs' + bytes(48) + struct.pack('<I', 4) + bytes(12)
assert len(head) == 124
logo.write_bytes(b'BM' + struct.pack('<IHHI', 138 + row * h, 0, 0, 138) + head + b''.join(raw[i:i + row] for i in range(row * (h - 1), -1, -row)))

# While Linux starts. Knulli's own program is kept, for when ours can't run.
art.mkdir(parents=True)
subprocess.run(['convert', here / 'startup.png', '-type', 'TrueColor', f"BMP3:{art / 'startup.bmp'}"], check=True)
bar = root / 'usr/bin/progressbar'
bar.rename(bar.with_name('progressbar.knulli'))
shutil.copyfile(here / 'progressbar', bar)
bar.chmod(0o755)

shutil.copyfile(here / 'startup.png', es / 'resources/logo.png')

# Knulli's standard theme hides the picture off the edge of the screen and shows a bar in the middle.
f = es / 'themes/es-theme-art-book-next/splash.xml'
s = f.read_text()
for old, new in [
    ('<origin>0 0</origin>\n         <pos>1 1</pos>', '<origin>0.5 0.5</origin>\n         <pos>0.5 0.5</pos>'),
    ('<pos>0.5 0.5</pos>\n         <color>${splashProgressBarColor}</color>\n         <colorEnd>${splashProgressBarColorEnd}</colorEnd>',
     '<pos>0.5 0.9236</pos>\n         <size>0.922 0.0139</size>\n         <color>282624</color>\n         <colorEnd>282624</colorEnd>'),
    ('<color>${splashProgressBarActiveColor}</color>\n         <colorEnd>${splashProgressBarActiveColorEnd}</colorEnd>',
     '<color>FF9A2E</color>\n         <colorEnd>FF9A2E</colorEnd>'),
    ('<pos>0.5 0.6</pos>', '<pos>0.5 0.885</pos>'), ('<fontSize>0.04</fontSize>', '<fontSize>0.028</fontSize>'),
    ('<forceUppercase>true</forceUppercase>', '<forceUppercase>false</forceUppercase>'),
]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
f.write_text(s)

# The theme that goes with it. New cards start with it, and cards in use keep the one that was chosen.
shutil.copytree(here.parent / 'theme/es-theme-noggy-os', es / 'themes/es-theme-noggy-os')
f = root / 'usr/share/knulli/datainit/system/configs/emulationstation/es_settings.cfg'
s = f.read_text()
old = '<string name="ThemeSet" value="es-theme-art-book-next" />'
assert s.count(old) == 1, 'the standard settings have changed'
f.write_text(s.replace(old, old.replace('art-book-next', 'noggy-os')))
