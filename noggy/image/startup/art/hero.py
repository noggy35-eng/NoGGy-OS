import random, subprocess, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720
JP='/usr/share/fonts/truetype/fonts-japanese-gothic.ttf'
CH='アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワン0123456789NOGGYXZ<>+*='
def rain(seed,size=20,dens=1.0,base=(40,220,90),dim=1.0,w=W,h=H):
    random.seed(seed); im=Image.new('RGB',(w,h),(0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(JP,size)
    for x in range(0,w,size):
        for _ in range(2):
            if random.random()>dens: continue
            n=random.randint(8,26); y0=random.randint(-10,h//size); a=random.uniform(.35,1)*dim
            for i in range(n):
                y=(y0-i)*size
                if 0<=y<h:
                    k=(1-i/n)**1.3*a; c=tuple(int(v*k) for v in base)
                    if i==0: c=tuple(int(v*a) for v in (205,255,215))
                    d.text((x,y),random.choice(CH),font=f,fill=c)
    im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return ImageChops.screen(im,im.filter(ImageFilter.GaussianBlur(6)))
def svg(body,defs=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>'
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=s.encode(),capture_output=True,check=True).stdout)).convert('RGBA')
WD='<path d="M0 100V0L72 100V0"/><circle cx="143" cy="65" r="35"/><path d="M298 17A50 50 0 1 0 312 54H272"/><path d="M434 17A50 50 0 1 0 448 54H408"/><path d="M486 30L520 98M554 30L506 132"/>'
# sharper letters, cut from straight lines
WX='<path d="M0 100V0L70 100V0"/><path d="M116 42H160L172 54V88L160 100H116L104 88V54Z"/><path d="M288 14L274 0H224L206 18V82L224 100H270L288 82V54H252"/><path d="M404 14L390 0H340L322 18V82L340 100H386L404 82V54H368"/><path d="M438 40L470 96M502 40L456 130"/>'
OS='<path d="M8 0H34L42 8V42L34 50H8L0 42V8Z"/><path d="M106 0H72L64 8V18L72 25H98L106 32V42L98 50H64"/>'
def word(x,y,k,col,sw,p=WX,cap='butt'): return f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="bevel">{p}</g>'
def glow(base,layer,r,times=1,tint=(60,255,120)):
    bg=Image.new('RGB',(W,H)); bg.paste(tint,(0,0),layer.getchannel('A')); b=bg.filter(ImageFilter.GaussianBlur(r))
    for _ in range(times): base=ImageChops.screen(base,b)
    base.paste(layer,(0,0),layer); return base
def vignette(im,cx,cy,rx,ry,k):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255); m=m.filter(ImageFilter.GaussianBlur(70))
    return Image.composite(im.point(lambda v:int(v*k)),im,m)
def foot(im):  # darker behind the bar and its text
    m=Image.new('L',(1,H)); [m.putpixel((0,y),max(0,min(200,int((y-590)*3)))) for y in range(H)]
    return Image.composite(Image.new('RGB',(W,H),(2,6,4)),im,m.resize((W,H)))
DEFS='''
<linearGradient id="ar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d8f86"/><stop offset=".45" stop-color="#43524b"/><stop offset="1" stop-color="#17201c"/></linearGradient>
<linearGradient id="hi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a3b5ab"/><stop offset="1" stop-color="#4b5c54"/></linearGradient>
<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26322d"/><stop offset="1" stop-color="#0b110e"/></linearGradient>
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d6f66"/><stop offset="1" stop-color="#0f1613"/></linearGradient>
<linearGradient id="vi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaffd8"/><stop offset=".3" stop-color="#6cff7d"/><stop offset="1" stop-color="#0b7a3a"/></linearGradient>'''
HALF='''
<path d="M-1 330H50L120 372L188 356L330 404L392 480L420 640H-1Z" fill="url(#dk)"/>
<path d="M196 366L318 408L384 482L404 590L318 566L228 470Z" fill="url(#sh)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M214 384L312 418L368 486L300 470Z" fill="url(#hi)" opacity=".75"/>
<path d="M0 424L96 396L176 424L214 500L176 640H0" fill="url(#sh)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M0 446L84 424L142 446L120 500L0 516" fill="url(#hi)" opacity=".55"/>
<path d="M30 540H120" stroke="#6cff7d" stroke-width="5"/>
<path d="M0 0C74 0 132 30 154 98L172 196L158 286L104 352L62 380H0" fill="url(#ar)" stroke="#0a0f0c" stroke-width="5"/>
<path d="M150 104L186 122L198 178L190 236L164 262L158 190Z" fill="url(#dk)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M172 152L186 158V200L174 206Z" fill="#6cff7d"/>
<path d="M34 4C84 10 118 34 136 84L146 128L112 116L40 96Z" fill="url(#hi)"/>
<path d="M0 -16L24 -8L36 92L22 122L0 128" fill="url(#ar)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M0 134L26 128L44 108L118 126L160 152L164 206L146 232L104 250L70 230L30 262H0" fill="#070c09"/>
<path d="M0 254L26 252L66 222L102 244L128 262L116 318L70 366L0 374" fill="url(#dk)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M108 262L156 238L148 284L104 340L84 330Z" fill="url(#hi)" stroke="#0a0f0c" stroke-width="4"/>
<path d="M0 286H40M0 304H46M0 322H42M0 340H34" stroke="#5a6d63" stroke-width="7"/>
<path d="M70 262L88 276L74 330L60 322Z" fill="#33413b"/>'''
VIS='M0 146L32 140L50 120L114 137L148 158L152 200L138 222L106 236L70 214L26 246H0Z'
def hero(cx,cy,k,vis=VIS): 
    g=f'<g transform="translate({cx} {cy}) scale({k})">'
    body=svg(g+f'<g transform="translate(-.6 0)">{HALF}</g><g transform="translate(.6 0) scale(-1 1)">{HALF}</g></g>',DEFS)
    v=svg(g+f'<path d="{vis}" fill="url(#vi)"/><path d="{vis}" transform="scale(-1 1)" fill="url(#vi)"/></g>',DEFS)
    shine=svg(g+'<path d="M-112 146L-52 131L-96 232L-108 232L-140 214Z" fill="#fff" opacity=".45"/><path d="M-34 146L-20 143L-56 214L-68 212Z" fill="#fff" opacity=".35"/></g>')
    return body,v,shine
def put_hero(im,cx,cy,k,seed=3):
    body,v,shine=hero(cx,cy,k)
    halo=Image.new('RGB',(W,H)); halo.paste((30,150,70),(0,0),body.getchannel('A')); im=ImageChops.screen(im,halo.filter(ImageFilter.GaussianBlur(38)))
    # bright edge where the light behind catches the armour
    a=body.getchannel('A'); e=ImageChops.subtract(a,a.filter(ImageFilter.MinFilter(5))); 
    im.paste(body,(0,0),body); im.paste(Image.new('RGB',(W,H),(130,255,150)),(0,0),e.point(lambda x:int(x*.75)))
    r=rain(seed,14,1,(200,200,200)); vv=v.convert('RGB'); vv=ImageChops.subtract(vv,r.point(lambda x:int(x*.8)))
    v2=vv.convert('RGBA'); v2.putalpha(v.getchannel('A')); im=glow(im,v2,18,1); im.paste(shine,(0,0),shine); return im
def bar(im):
    d=ImageDraw.Draw(im); d.rectangle((50,660,1229,669),fill=(40,40,40)); d.rectangle((50,660,640,669),fill=(82,91,24)); d.text((50,632),'Loading system modules...',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18),fill='white'); return im
G='#d9ffe0'
# E: code rain and the name
e=vignette(rain(11,20,.95),640,330,520,190,.16); e=glow(e,svg(word(640-251*1.55,235,1.55,G,20)),16,2); e=foot(glow(e,svg(word(640-53*1.1,490,1.1,'#4dff88',9,OS)),10,1))
# F: soldier in the middle, name across the chest
f=vignette(rain(5,20,.85,dim=.8),640,330,330,330,.35); f=put_hero(f,640,62,1.12); f=foot(f)
f.paste((3,12,7),(0,0),svg(word(640-251*.9,508,.9,'#fff',36)).getchannel('A').filter(ImageFilter.GaussianBlur(4))); f=glow(f,svg(word(640-251*.9,508,.9,G,17)),12,1)
# G: soldier on the left, name on the right
g=vignette(rain(8,20,.8,dim=.7),900,330,380,200,.22); g=put_hero(g,320,92,1.3,6); g=foot(g); g=glow(g,svg(word(640,240,1.08,G,20)),14,2); g=glow(g,svg(word(640,412,1.0,'#4dff88',9,OS)+'<path d="M770 437H1180" stroke="#2f9c56" stroke-width="4"/>'),9,1)
import colorsys
hh,ss,vv=g.convert('HSV').split(); h_=Image.merge('HSV',(hh.point(lambda v:(v+52)%256),ss,vv)).convert('RGB')
for n,i in zip('EFGH',(e,f,g,h_)): i.save(n+'.png'); bar(i.copy()).save('m'+n+'.png')
