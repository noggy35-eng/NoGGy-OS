import random,re,sys,math
MOVE=len(sys.argv)>1
exec(open(__file__.rsplit('/',1)[0]+'/hero.py').read().split('G=\'#d9ffe0\'')[0])
D2='''
<linearGradient id="hel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b79a6b"/><stop offset=".5" stop-color="#7f6844"/><stop offset="1" stop-color="#33291a"/></linearGradient>
<linearGradient id="fab" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#34363a"/><stop offset="1" stop-color="#111316"/></linearGradient>
<linearGradient id="ves" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d6b49"/><stop offset="1" stop-color="#2c2517"/></linearGradient>
<linearGradient id="slv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5e563f"/><stop offset="1" stop-color="#1e1a12"/></linearGradient>
<linearGradient id="len" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".35" stop-color="#ffae3d"/><stop offset="1" stop-color="#a2380f"/></linearGradient>
<linearGradient id="blk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4d52"/><stop offset="1" stop-color="#121417"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a2c"/><stop offset=".45" stop-color="#b3612f"/><stop offset=".72" stop-color="#f3b05a"/><stop offset="1" stop-color="#d98f48"/></linearGradient>'''
K='stroke="#0c0b09" stroke-width="4"'
OP=f'''
<path d="M-10 300H70L112 372L180 372L320 420L388 500L420 680H-10Z" fill="url(#slv)" {K}/>
<path d="M214 392L318 424L380 500L392 600L300 560L226 470Z" fill="url(#slv)" {K}/>
<path d="M252 446L330 474L342 520L270 494Z" fill="#23262a" {K}/>
<path d="M60 372L120 366L176 384L190 470L186 680H-10V420Z" fill="url(#ves)" {K}/>
<path d="M108 366L160 378L168 470L122 470Z" fill="#8c7851" {K}/>
<path d="M-10 486H150V508H-10ZM-10 524H150V546H-10Z" fill="#231d12"/>
<path d="M20 556H78V680H20ZM92 556H150V680H92Z" fill="url(#ves)" {K}/><path d="M20 580H78M92 580H150" stroke="#0c0b09" stroke-width="4"/>
<path d="M-10 130H116L118 250C112 318 66 372 40 384L-10 392Z" fill="url(#fab)" {K}/>
<path d="M-10 384L44 376L98 336L112 372L70 410L-10 424Z" fill="url(#fab)" {K}/>
<path d="M-10 262C26 262 40 270 52 292M-10 300C20 302 34 310 44 326M100 262C92 292 80 312 66 324M-10 340C14 341 24 346 32 354" fill="none" stroke="#54575c" stroke-width="4" stroke-linecap="round"/>
<path d="M118 206L132 206C128 270 112 330 60 372L40 384L34 372C84 336 110 280 118 206Z" fill="#6b5b3c" {K}/>
<path d="M-10 0C84 0 146 44 156 122L160 168L122 178L112 146L-10 132Z" fill="url(#hel)" {K}/>
<path d="M-10 120L114 134L126 178L110 172L100 150L-10 140Z" fill="#241e13"/>
<path d="M44 14C92 26 126 58 138 104L104 98C96 60 78 34 44 14Z" fill="#d1b887" opacity=".45"/>
<path d="M96 92L152 104L160 146L112 138Z" fill="url(#blk)" {K}/><path d="M108 108L148 117M112 122L152 131" stroke="#767b82" stroke-width="4"/>
<path d="M-10 34H22L34 60V108L24 118H-10Z" fill="url(#blk)" {K}/><path d="M-10 56H16V92H-10Z" fill="#0d0e10"/>
<rect x="124" y="160" width="62" height="94" rx="20" fill="url(#blk)" {K}/><rect x="138" y="176" width="34" height="62" rx="12" fill="#5d5138" {K}/>
<path d="M-10 136H70C116 136 130 160 128 190C126 226 96 244 66 242C38 240 28 224 -1 222Z" fill="url(#blk)" {K}/>
<path d="M112 164L126 160V206L116 214Z" fill="#7a6845"/>'''
LV='M-1 150H68C100 150 114 166 112 190C110 216 90 229 66 227C42 225 30 210 -1 208Z'
def operator(im,cx,cy,k,rim=(255,190,110),halo=(200,90,30),dark=1):
    g=f'<g transform="translate({cx} {cy}) scale({k})">'; two=lambda b:g+f'<clipPath id="hf"><rect x="-.7" y="-40" width="500" height="800"/></clipPath><g clip-path="url(#hf)">{b}</g><g transform="scale(-1 1)"><g clip-path="url(#hf)">{b}</g></g></g>'
    mic=g+'<path d="M-160 246C-150 300 -104 322 -66 316" fill="none" stroke="#1a1c1f" stroke-width="9"/><rect x="-74" y="304" width="34" height="20" rx="9" fill="#1a1c1f"/></g>'
    body=svg(two(OP)+mic,D2); v=svg(two(f'<path d="{LV}" fill="url(#len)"/>'),D2)
    town=svg(g+'<path d="M-112 206V192H-88V178H-70V192H-50V184A14 14 0 0 1 -22 184V196H-4V186H14V200H40V176H56V200H76V188H112V206L66 228H-66Z" fill="#5a1d08" opacity=".7"/><path d="M-100 158L-66 152L-84 222L-104 208Z M-50 152H-38L-54 226L-68 226Z" fill="#fff" opacity=".45"/></g>')
    a=body.getchannel('A'); hl=Image.new('RGB',(W,H)); hl.paste(halo,(0,0),a); im=ImageChops.screen(im,hl.filter(ImageFilter.GaussianBlur(34)))
    if dark<1: body=Image.merge('RGBA',[c.point(lambda x:int(x*dark)) for c in body.split()[:3]]+[a])
    im.paste(body,(0,0),body); e=ImageChops.subtract(a,a.filter(ImageFilter.MinFilter(5))); im.paste(Image.new('RGB',(W,H),rim),(0,0),e.point(lambda x:int(x*.85)))
    town.putalpha(ImageChops.multiply(town.getchannel('A'),v.getchannel('A'))); im=glow(im,v,16,1,(255,120,30)); im.paste(town,(0,0),town); return im
def town(seed=2,hor=470):
    random.seed(seed); sky='<rect width="1280" height="720" fill="url(#sky)"/>'
    im=svg(sky,D2).convert('RGB'); sun=svg('<circle cx="575" cy="350" r="74" fill="#fff0c0"/>'); im=glow(im,sun,60,2,(255,190,90))
    def row(y0,col,mn,mx,dome):
        o='';x=-20
        while x<1300:
            w=random.randint(70,170);h=random.randint(mn,mx);o+=f'<path d="M{x} 720V{y0-h}H{x+w}V720Z"/>'
            if random.random()<dome: o+=f'<path d="M{x+w*.2} {y0-h}A{w*.3} {w*.34} 0 0 1 {x+w*.8} {y0-h}Z"/><rect x="{x+w*.5-2}" y="{y0-h-w*.34-20}" width="4" height="24"/>'
            elif random.random()<.6: o+=''.join(f'<rect x="{x+i*16}" y="{y0-h-9}" width="9" height="10"/>' for i in range(int(w/16)))
            if random.random()<.25: o+=f'<rect x="{x+w*.4}" y="{y0-h-95}" width="26" height="96"/><path d="M{x+w*.4-5} {y0-h-92}H{x+w*.4+31}L{x+w*.4+13} {y0-h-126}Z"/>'
            x+=w-4
        return f'<g fill="{col}">{o}</g>'
    im.paste(*(lambda s:(s,(0,0),s))(svg(row(hor,'#c97a3f',60,130,.35))))
    b=Image.new('RGB',(W,H),(243,170,95)); m=Image.new('L',(W,H),70); im.paste(b,(0,0),m)
    im.paste(*(lambda s:(s,(0,0),s))(svg(row(hor+60,'#7c4526',50,150,.25))))
    wins=svg('<g fill="#ffcf7a" opacity=".55">'+''.join(f'<path d="M{(x:=random.randint(0,52)*24)} {(y:=random.choice([505,535,565]))}v-16a7 7 0 0 1 14 0v16z"/>' for _ in range(34))+'</g>'); im.paste(wins,(0,0),wins)
    return im
def dust(im,seed,n=260):
    if MOVE: return im
    random.seed(seed); l=Image.new('RGB',(W,H)); d=ImageDraw.Draw(l)
    for _ in range(n):
        x,y,r=random.randint(0,W),random.randint(0,H),random.choice([1,1,1,2,3]); c=random.randint(60,190); d.ellipse((x-r,y-r,x+r,y+r),fill=(c,int(c*.7),int(c*.4)))
    return ImageChops.screen(im,l.filter(ImageFilter.GaussianBlur(1)))
def shade(im,k0=.35):  # dark top and bottom, like a film picture
    m=Image.new('L',(1,H)); [m.putpixel((0,y),int(min(255,max(0,(y-560)*3.2)+max(0,(70-y)*1.6)))) for y in range(H)]
    return Image.composite(im.point(lambda v:int(v*k0*.5)),im,m.resize((W,H)))
def cross(x,y,k,c,w=4): return f'<g transform="translate({x} {y}) scale({k})" stroke="{c}" stroke-width="{w}"><path d="M0 -34V-12M0 12V34M-34 0H-12M12 0H34"/><circle r="2.5" fill="{c}" stroke="none"/></g>'
F="font-family='DejaVu Sans Condensed' font-weight='bold'"
def hud(c='#ffd38a',y=612):
    t=lambda x,yy,s,z,a='start',o=1:f'<text x="{x}" y="{yy}" {F} font-size="{z}" fill="{c}" text-anchor="{a}" opacity="{o}">{s}</text>'
    return (f'<g fill="{c}"><path d="M56 {y-18}h7v-7h8v7h7v8h-7v7h-8v-7h-7z"/><path d="M196 {y-26}l13 5v10c0 9-6 14-13 18c-7-4-13-9-13-18v-10z"/></g>'
      +t(90,y,'100',28)+t(220,y,'100',28)+t(1180,y,'30',34,'end')+t(1190,y,'/ 90',20,o=.7)+''.join(f'<path d="M{1040+i*11} {y}v-17l3-6l3 6v17z" fill="{c}"/>' for i in range(8))
      +f'<path d="M560 0H720L704 44H576Z" fill="#000" opacity=".45"/>'+('' if MOVE else t(640,32,'1:55',26,'middle')))
# stencil letters: the same shapes with the gaps of a spray stencil
def sten(x,y,k,col,sw=21):
    cut=''.join(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" fill="black"/>' for a,b,w,h in [(31,-30,7,190),(135,20,7,100),(237,-20,7,140),(353,-20,7,140)])
    return f'<mask id="s"><rect x="-60" y="-60" width="700" height="260" fill="white"/>{cut}</mask><g transform="translate({x} {y}) scale({k})"><g mask="url(#s)" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="bevel">{WX}</g></g>'
O='#ff9a2e'; CR='#fff1d6'
def sh(im,s,r=8,k=200):
    a=svg(s).getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*1.6)*k//255)); im.paste((10,6,4),(0,0),a); l=svg(s); im.paste(l,(0,0),l); return im
# I: operator left, town behind
i=dust(town(),1); i=operator(i,300,104,1.18); i=shade(i); i=sh(i,sten(640,238,1.1,CR)+f'<path d="M632 418H790V470H632Z" fill="{O}"/>'+word(676,425,.72,'#1b120a',12,OS)+('' if MOVE else cross(1010,444,1,CR))); i=sh(i,hud(),4,160)
# J: through a scope
j=dust(town(7,430),4); z=j.resize((W*2,H*2),Image.LANCZOS).crop((760,420,760+W,420+H)); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).ellipse((1280-590,720-590,1280+590,720+590),fill=255); m=m.resize((W,H),Image.LANCZOS)
j=Image.composite(z,Image.new('RGB',(W,H),(7,6,5)),m); vg=Image.new('L',(W,H),0); ImageDraw.Draw(vg).ellipse((640-230,360-230,640+230,360+230),fill=255); j=Image.composite(j,j.point(lambda v:int(v*.45)),vg.filter(ImageFilter.GaussianBlur(50)))
tick=''.join(f'<path d="M{640+s*q*42} 352v16M632 {360+s*q*42}h16"/>' for q in range(2,7) for s in(-1,1)); j=sh(j,f'<g stroke="#120c08" stroke-width="3" fill="none"><circle cx="640" cy="360" r="294" stroke-width="7"/><path d="M345 360H590M690 360H935M640 65V310M640 410V655"/>{tick}</g><circle cx="640" cy="360" r="4" fill="#ff3b24"/>',1,60)
j=sh(j,sten(640-251*1.3,196,1.3,CR,22),10); j=sh(j,word(640-53,428,1,O,11,OS),8); 
# K: night raid
k=Image.new('RGB',(W,H),(9,12,17)); bg=svg('<g stroke="#1b2430" stroke-width="2">'+''.join(f'<path d="M{x} 0V720"/>' for x in range(0,1280,40))+''.join(f'<path d="M0 {y}H1280"/>' for y in range(0,720,40))+'</g><path d="M760 -40L1010 -40L560 760L260 760Z" fill="#ff8a1f" opacity=".12"/>'); k.paste(bg,(0,0),bg)
k=operator(k,960,92,1.22,(255,150,50),(190,80,10),.62); k=shade(k); k=sh(k,sten(76,226,1.12,'#f6f3ee')+f'<path d="M66 410H224V462H66Z" fill="{O}"/>'+word(110,417,.72,'#14100b',12,OS)+f'<path d="M244 436H640" stroke="{O}" stroke-width="4"/>'+('' if MOVE else cross(660,392,.8,O,5))); k=dust(k,9,120)
if not MOVE:
    for n,x in zip('IJK',(i,j,k)): x.save(n+'.png'); bar(x.copy()).save('m'+n+'.png')
    raise SystemExit
def anim(name,base,op,area,clock,col,fps=12,secs=5):
    N=fps*secs; random.seed(7); fr=[]; SZ=(960,540)
    P=[(random.random()*W,random.random()*H,random.choice([1,1,2,2,3]),random.randint(1,3),random.randint(70,200),random.random()*6.28) for _ in range(120)]
    cx,cy,sc=op; g=f'<g transform="translate({cx} {cy}) scale({sc})">'
    lens=svg(g+f'<path d="{LV}" fill="#fff"/><path d="{LV}" transform="scale(-1 1)" fill="#fff"/></g>').getchannel('A')
    f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',26); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
    msgs=['Setting up system date...','Loading system modules...','Starting network manager...','Populating SHARE partition...','Launching Emulation Station...']
    for n in range(N):
        u=n/N; im=base.copy(); l=Image.new('RGB',(W,H)); d=ImageDraw.Draw(l)
        for x,y,r,v,c,ph in P:  # each speck crosses the screen a whole number of times, so the loop has no jump
            X=(x+v*u*W)%W; Y=y+14*math.sin(6.283*u*v+ph); d.ellipse((X-r,Y-r,X+r,Y+r),fill=(c,int(c*.7),int(c*.4)))
        im=ImageChops.screen(im,l.filter(ImageFilter.GaussianBlur(1)))
        q=(u*2)%1*1.9-.35; X=cx+(-130+260*q)*sc; sw=Image.new('L',(W,H),0); D=ImageDraw.Draw(sw); t=cy+130*sc; b_=cy+240*sc
        D.polygon([(X,t),(X+46*sc,t),(X+6*sc,b_),(X-40*sc,b_)],fill=150); D.polygon([(X+62*sc,t),(X+74*sc,t),(X+34*sc,b_),(X+22*sc,b_)],fill=110)
        im.paste((255,250,230),(0,0),ImageChops.multiply(sw.filter(ImageFilter.GaussianBlur(2)),lens))
        x0,y0,rx,ry=area; A=6.283*u; k_=1+.16*max(0,math.sin(A*3)); c=svg(cross(x0+rx*math.sin(A),y0+ry*math.sin(2*A),k_,col,4)); im.paste(c,(0,0),c)
        D=ImageDraw.Draw(im)
        if clock: s_=f'1:{55-int(u*secs):02}'; D.text((640,20),s_,font=f1,fill='#ffd38a',anchor='mm')
        D.rectangle((50,660,1229,669),fill=(40,40,40)); D.rectangle((50,660,50+int(1179*min(1,u*1.08)),669),fill=(82,91,24)); D.text((50,632),msgs[int(u*5)],font=f2,fill='white')
        fr.append(im.resize(SZ,Image.LANCZOS))
    pal=fr[0].quantize(200,Image.MEDIANCUT); q_=[f.quantize(palette=pal,dither=Image.NONE) for f in fr]
    q_[0].save(name,save_all=True,append_images=q_[1:],duration=1000//fps,loop=0,optimize=True); fr[20].save(name+'.png')
from multiprocessing import Process
ps=[Process(target=anim,args=a) for a in [('noggy-os-moving-I.gif',i,(300,104,1.18),(985,470,130,26),1,CR),('noggy-os-moving-K.gif',k,(960,92,1.22),(330,540,190,20),0,O)]]
[p.start() for p in ps]; [p.join() for p in ps]
