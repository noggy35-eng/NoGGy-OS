import sys,os,numpy as np
from PIL import Image,ImageFilter
SRC=os.path.dirname(os.path.abspath(__file__))+'/../../theme/icon-originals/'  # the console icons to recolour, for the theme
def ramp(l,stops):
    p=[s[0] for s in stops]; return np.stack([np.interp(l,p,[s[1][c] for s in stops]) for c in range(3)],-1)
OLIVE=[(0,(8,9,8)),(.18,(26,27,24)),(.45,(74,66,44)),(.72,(122,108,74)),(.92,(178,160,118)),(1,(214,198,158))]
FIRE=[(0,(10,8,6)),(.2,(48,20,6)),(.5,(168,72,15)),(.75,(255,154,46)),(1,(255,232,180))]
def load(n,size=384):
    im=Image.open(SRC+n+'.png').convert('RGBA'); return im.resize((size,size),Image.LANCZOS)
def solid(im):  # the console without its soft shadow
    a=np.asarray(im)[...,3]/255.; rgb=np.asarray(im)[...,:3]/255.
    return rgb,np.clip((a-.55)/.4,0,1)
def outline(a,r,col,glow=0):
    A=Image.fromarray((a*255).astype('uint8')); w=A.filter(ImageFilter.MaxFilter(2*r+1)).filter(ImageFilter.GaussianBlur(.9))
    out=Image.new('RGBA',A.size,(0,0,0,0))
    if glow: g=w.filter(ImageFilter.GaussianBlur(glow)).point(lambda v:int(v*.6)); out.paste(Image.new('RGBA',A.size,col+(255,)),(0,0),g)
    o=Image.new('RGBA',A.size,col+(0,)); o.putalpha(w); return Image.alpha_composite(out,o)
def gear(n,sel=False):   # olive, with anything colourful turned orange
    im=load(n); rgb,a=solid(im); l=rgb@[.3,.59,.11]; mx,mn=rgb.max(-1),rgb.min(-1); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,.01),0)*(mx>.35)
    k=np.clip((sat-.32)/.2,0,1)[...,None]; c=ramp(np.clip(l*1.0,0,1),OLIVE)*(1-k)+ramp(np.clip(l*1.25+.1,0,1),FIRE)*k
    o=Image.fromarray(np.dstack([c,a*255]).astype('uint8'),'RGBA'); return Image.alpha_composite(outline(a,4,(255,150,50) if sel else (150,92,36),14 if sel else 0),o)
def fire(n,sel=False):
    im=load(n); rgb,a=solid(im); l=rgb@[.3,.59,.11]; o=Image.fromarray(np.dstack([ramp(l,FIRE),a*255]).astype('uint8'),'RGBA'); return Image.alpha_composite(outline(a,3,(255,170,80),12 if sel else 0),o)
def stencil(n,sel=False):   # one flat colour, lines cut out
    im=load(n); rgb,a=solid(im); l=rgb@[.3,.59,.11]; e=np.asarray(Image.fromarray((l*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)).filter(ImageFilter.FIND_EDGES)).astype(float)/255
    e=np.asarray(Image.fromarray((np.clip(e*7-.35,0,1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1)))/255.
    al=a*(1-e); c=(255,154,46) if sel else (214,205,190); o=Image.new('RGBA',im.size,c+(0,)); o.putalpha(Image.fromarray((al*255).astype('uint8'))); return o
if __name__=='__main__':
    N=['snes','megadrive','psx','psp','n64','dreamcast','gba','ports']; sh=Image.new('RGB',(8*190,3*190),(9,12,17))
    for r,f in enumerate((gear,fire,stencil)):
        for i,n in enumerate(N):
            o=f(n,i==3).resize((176,176),Image.LANCZOS); sh.paste(o,(7+i*190,7+r*190),o)
    sh.save('styles.png')
