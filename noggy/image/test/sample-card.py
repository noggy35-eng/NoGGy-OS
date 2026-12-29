# Makes a pretend card with sample games for theme-test.sh:  sample-card.py <EmulationStation source> <Knulli source, such as the tree from noggy/update/prepare.sh>
import yaml,os,subprocess,html,sys
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/theme/'; ES=os.path.abspath(sys.argv[1]); K=os.path.abspath(sys.argv[2])+'/'
d=yaml.safe_load(open(K+'package/emulationstation/knulli-es-system/es_systems.yml'))
use='nes snes n64 megadrive psx dreamcast gba gb psp nds mame neogeo dos amiga500 scummvm prboom ports'.split()
os.makedirs('/usr/share/emulationstation/themes',exist_ok=True); os.makedirs('/userdata/system/configs/emulationstation',exist_ok=True); os.makedirs('/userdata/system/logs',exist_ok=True); os.makedirs('/userdata/themes',exist_ok=True)
for a,b in [(ES+'/resources','/usr/share/emulationstation/resources'),(T+'es-theme-noggy-os','/usr/share/emulationstation/themes/es-theme-noggy-os')]:
    if not os.path.lexists(b): os.symlink(a,b)
o='<systemList>\n'
games=["Rocket Rally (Europe)","Castle of Storms","Pixel Racer 2 (USA) [v1.1]","Super Block Party","Moon Miner","Galaxy Patrol","Dungeon Tales: The Very Long Subtitle Of The Lost Kingdom Chronicles","Bubble Bay","Speedway 98","Turbo Golf","Ninja Night","Puzzle Pier","Sky Fortress","Dino Dash","Robo Boxing","Aqua Quest"]
for k in use:
    s=d[k]; ext=' '.join('.'+e for e in s.get('extensions') or ['sh'])
    o+=f"<system><fullname>{html.escape(s['name'])}</fullname><name>{k}</name><manufacturer>{s.get('manufacturer')}</manufacturer><release>{s.get('release')}</release><hardware>{s.get('hardware')}</hardware><path>/userdata/roms/{k}</path><extension>{ext}</extension><command>true</command><platform>{k}</platform><theme>{s.get('theme') or k}</theme></system>\n"
    p=f'/userdata/roms/{k}'; os.makedirs(p+'/images',exist_ok=True); g='<gameList>'
    e=(s.get('extensions') or ['sh'])[0]
    n=16 if k in('n64','psx') else 6
    for i,t in enumerate(games[:n]):
        open(f'{p}/g{i}.{e}','w').write('x')
        im=''
        if i!=1:
            f=f'{p}/images/g{i}.png'
            if not os.path.exists(f): subprocess.run(['convert','-size','400x300',f'plasma:hsl({i*23},60%,40%)-hsl({i*23+60},60%,60%)',f])
            im=f'<image>./images/g{i}.png</image>'
        g+=f'<game><path>./g{i}.{e}</path><name>{html.escape(t)}</name>{im}<desc>Race across snowy hills, muddy farm tracks and dusty deserts in this fast sample game. This text is only here to check that long descriptions fit nicely and scroll.</desc><rating>0.8</rating><releasedate>19980101T000000</releasedate><developer>Sample Studio</developer><genre>Racing, Driving</genre><players>1-2</players>{"<favorite>true</favorite>" if i<3 else ""}<lastplayed>20261220T000000</lastplayed><playcount>3</playcount></game>'
    open(p+'/gamelist.xml','w').write(g+'</gameList>')
open('/usr/share/emulationstation/es_systems.cfg','w').write(o+'</systemList>')
open('/userdata/system/knulli.conf','a').close()
open('/userdata/system/configs/emulationstation/es_input.cfg','w').write('''<?xml version="1.0"?>
<inputList><inputConfig type="keyboard" deviceName="Keyboard" deviceGUID="-1"><input name="a" type="key" id="13" value="1"/><input name="b" type="key" id="8" value="1"/><input name="x" type="key" id="120" value="1"/><input name="y" type="key" id="121" value="1"/><input name="start" type="key" id="115" value="1"/><input name="select" type="key" id="101" value="1"/><input name="up" type="key" id="1073741906" value="1"/><input name="down" type="key" id="1073741905" value="1"/><input name="left" type="key" id="1073741904" value="1"/><input name="right" type="key" id="1073741903" value="1"/><input name="pageup" type="key" id="108" value="1"/><input name="pagedown" type="key" id="114" value="1"/><input name="hotkey" type="key" id="104" value="1"/></inputConfig></inputList>
''')
