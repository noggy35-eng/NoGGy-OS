import sys,math; sys.argv=['x','move']
src=open(__file__.rsplit('/',1)[0]+'/tac.py').read(); exec(src[:src.index("if not MOVE:")])
# the picture (k) and the part of it that moves
CX,CY,SC=960,92,1.22; X0,Y0,PW,PH=816,264,288,116; N=64; Z=4
def big(body,defs=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW*Z}" height="{PH*Z}" viewBox="{X0} {Y0} {PW} {PH}"><defs>{D2}{defs}</defs>{body}</svg>'
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=s.encode(),capture_output=True,check=True).stdout)).convert('RGBA')
g=f'<g transform="translate({CX} {CY}) scale({SC})">'
MASK=big(g+f'<path d="{LV}"/><path d="{LV}" transform="scale(-1 1)"/></g>').getchannel('A')
L0,R0=CX-112*SC,CX+112*SC; T0,B0=CY+150*SC,CY+227*SC; WD_=R0-L0
def sky(seed,n,lo,hi,per,base):
    random.seed(seed); x=0; o=''; ws=[random.uniform(.6,1.4) for _ in range(n)]; t=sum(ws)
    for w in ws:
        w=w/t*per; h=random.uniform(lo,hi); o+=f'M{x:.1f} {base+60}V{base-h:.1f}H{x+w:.1f}V{base+60}Z'
        if random.random()<.3: o+=f'M{x+w*.2:.1f} {base-h+.5:.1f}A{w*.3:.1f} {w*.3:.1f} 0 0 1 {x+w*.8:.1f} {base-h+.5:.1f}Z'
        elif random.random()<.4: o+=f'M{x+w*.4:.1f} {base-h+1:.1f}v-13h4v13z'
        x+=w
    return o
FAR,NEAR=sky(3,11,6,22,WD_,T0+50),sky(8,8,4,22,WD_,T0+68)
ease=lambda u:u*u*(3-2*u)
SPOTS=[(.20,.50),(.74,.40),(.50,.62),(.20,.50)]
def frame(n):
    u=n/N; s=''
    for d,col,o,sp in ((FAR,'#a8480f',.75,1),(NEAR,'#4a1605',.95,2)):
        off=(u*sp)%1*WD_; s+=''.join(f'<path d="{d}" transform="translate({L0-off+i*WD_:.2f} 0)" fill="{col}" opacity="{o}"/>' for i in range(3))
    s+=''.join(f'<path d="M{L0+((i/24-u*.5)%1)*WD_:.2f} {T0+3}v{7 if i%3==0 else 4}" stroke="#4a1605" stroke-width="1.6"/>' for i in range(24))   # compass
    # the target: glides to a spot, closes in, turns red and blinks
    q=u*3; i=int(q); v=q-i; a,b=SPOTS[i],SPOTS[i+1]; mv=ease(min(1,v/.45)); lk=ease(min(1,max(0,(v-.45)/.15))) if v<.92 else 1-(v-.92)/.08
    tx=L0+(a[0]+(b[0]-a[0])*mv)*WD_; ty=T0+(a[1]+(b[1]-a[1])*mv)*(B0-T0); r=19-7*lk; c='#e3170a' if lk>.6 else '#fffbe8'
    if not (.66<v<.70 or .75<v<.79):
        s+=f'<g transform="translate({tx:.2f} {ty:.2f})" fill="none" stroke="{c}" stroke-width="2.6">'+''.join(f'<path d="M{sx*r} {sy*(r-7)}V{sy*r}H{sx*(r-7)}"/>' for sx in(-1,1) for sy in(-1,1))+f'<circle r="1.8" fill="{c}" stroke="none"/></g>'
        if lk>.6: s+=f'<path d="M{tx+(r+4)*(1 if tx<CX else -1):.2f} {ty:.2f}h{26 if tx<CX else -26}" stroke="{c}" stroke-width="2.2"/>'
    # scan line
    sc=(1-math.cos(2*math.pi*u))/2; x=L0+sc*WD_; di=1 if u<.5 else -1
    s+=f'<linearGradient id="tr" x1="{0 if di>0 else 1}" x2="{1 if di>0 else 0}"><stop offset="0" stop-color="#fff6c9" stop-opacity="0"/><stop offset="1" stop-color="#fff6c9" stop-opacity=".6"/></linearGradient><rect x="{x-46 if di>0 else x:.2f}" y="{T0}" width="46" height="{B0-T0}" fill="url(#tr)"/><path d="M{x:.2f} {T0}V{B0}" stroke="#fffdf0" stroke-width="2"/>'
    lens=big(f'<rect x="{X0}" y="{T0}" width="{PW}" height="{B0-T0}" fill="url(#len)"/>'+s+f'<path d="M{L0+14} {T0-4}h30l-34 100h-30z" fill="#fff" opacity=".22"/>')
    out=Image.composite(lens.convert('RGB'),EDGE,MASK).resize((PW,PH),Image.LANCZOS)
    return out
PATCH=k.crop((X0,Y0,X0+PW,Y0+PH)); EDGE=PATCH.resize((PW*Z,PH*Z),Image.LANCZOS)
still=k.copy(); still.paste(frame(0),(X0,Y0)); still.save('startup.png',optimize=True)
