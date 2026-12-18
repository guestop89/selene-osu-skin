"""Generate SELENE 2.2.1 game sprites and package. Python 3, numpy, Pillow with FreeType."""
import math, json, sys, zipfile, io
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src, target, signature, art=sys.argv[1:]
with zipfile.ZipFile(src) as z:
    files={n:z.read(n) for n in z.namelist()}
# Lazer expects lowercase coordinates in the legacy layout.
hud=json.loads(files['MainHUDComponents.json'])
for component in hud['DrawableInfo']['osu']:
    for field in ('Position','Scale'):
        component[field]={key.lower():value for key,value in component[field].items()}
files['MainHUDComponents.json']=json.dumps(hud,indent=2).encode()
S=6
def save(name,im):
    for k,suffix in [(1,'.png'),(2,'@2x.png')]:
        out=io.BytesIO()
        im.resize((im.width*k//S,im.height*k//S),Image.Resampling.LANCZOS).save(out,'PNG')
        files[name+suffix]=out.getvalue()
def blank(w,h):
    return Image.new('RGBA',(w*S,h*S))
def rgba(rgb,a):
    a=np.clip(a,0,1)
    arr=np.empty((*a.shape,4),np.uint8)
    arr[...,:3]=np.clip(rgb,0,255)
    arr[...,3]=np.rint(a*255)
    return Image.fromarray(arr)
def mix(a,b,t):
    return np.array(a)+(np.array(b)-np.array(a))*np.clip(t,0,1)[...,None]
def grid(w,h):
    y,x=(np.indices((S*h,S*w))+.5)/S
    return x-w/2,y-h/2
def star(d,x,y,w,h,fill):
    path=[]
    for a in np.linspace(0,math.tau,160):
        path.append((S*(x+w*math.cos(a)**3),S*(y+h*math.sin(a)**3)))
    d.polygon(path,fill)
def bloom(img,blur,opacity):
    glow=img.filter(ImageFilter.GaussianBlur(blur*S))
    glow.putalpha(glow.getchannel('A').point(lambda p:int(p*opacity)))
    return Image.alpha_composite(glow,img)
def line(d,xy,col,width=1):
    d.line([(x*S,y*S) for x,y in xy],col,max(1,round(width*S)),joint='curve')
def poly(d,xy,col):
    d.polygon([(x*S,y*S) for x,y in xy],col)
def disc(d,x,y,r,col):
    d.ellipse(tuple(v*S for v in (x-r,y-r,x+r,y+r)),col)
def spline(d,p,col,w):
    pts=[]
    for t in np.linspace(0,1,80):
        a,b,c,e=p
        pts.append([a[i]*(1-t)**3+3*b[i]*(1-t)**2*t+3*c[i]*(1-t)*t*t+e[i]*t**3 for i in [0,1]])
    for x,y in pts: disc(d,x,y,w/2,col)
# Two concentric refractive surfaces, with a bright core and an unambiguous aim point.
x,y=grid(96,96)
r=np.hypot(x,y)
t=np.arctan2(y,x)
orb=rgba(mix((175,162,255),(145,227,255),.5+.5*np.cos(t+2.6)),.48*np.exp(-((r-17)/8.6)**2)+.18*np.exp(-(r/27)**2))
def add(color,mask):
    orb.alpha_composite(rgba(color,mask))
add((26,20,61),(r<=20.9)*.95)
add(mix((161,242,255),(245,177,255),.5+.5*np.sin(t+.3)),r<19.7)
add((255,255,255),r<18.85)
add(mix((255,255,255),(170,161,241),(r/17)**4*.92),r<17.45)
add((255,255,255),np.exp(-((x+1)**2+(y+2)**2)/132)*.99)
add((241,255,255),((np.hypot(x-1,y-2.7)<15.8)&(r>13.2)&(r<17.3))*.75)
add((255,255,255),((np.hypot(x+6.6,y+8.8)<4.0)|(np.hypot(x+1.4,y+12.4)<1.25))*.96)
add((255,255,255),np.exp(-((r-22.9)/.45)**2)*(.5+.5*np.cos(2*t-1.6))**5*.96)
d=ImageDraw.Draw(orb)
star(d,64,34,5.3,7.2,'#ffffff')
star(d,31,61,3,4,'#e1fbff')
# Light scattered around the edge. A short warm bloom gives way to diffuse, cooler light.
dist=np.maximum(0,r-18.8)
key=np.hypot(x-15.5,y+13.8)
rim=np.clip((r-17.8)/2.3,0,1)
fade=np.clip((47.5-r)/9,0,1)
light=(.32*np.exp(-(dist/4.6)**2)+.18*np.exp(-(dist/11.0)**2)+.14*np.exp(-(dist/19)**2))*rim
light+=.27*np.exp(-(key/9)**2)+.12*np.exp(-((x+15)**2+(y-12)**2)/70)
orb.alpha_composite(rgba(mix((255,250,242),(216,226,255),dist/14),light*fade))
save('cursor',orb)
x,y=grid(52,52)
r=np.hypot(x,y)
trail=rgba(mix((241,232,255),(149,99,255),r/9),.48*np.exp(-(r/6)**2)+.27*np.exp(-(r/13)**2))
save('cursortrail',trail)
# New-style lazer HUD. Origin of the fill is (7.5, 7.8) * 1.6.
# Keep the original SELENE ornament from AzuRT's layered SVG.
import base64,xml.etree.ElementTree as ET
with zipfile.ZipFile(art) as z:
    obj=ET.fromstring(z.read('scorebar-bg.svg'))[0]
    wing=Image.open(io.BytesIO(base64.b64decode(obj.get('{http://www.w3.org/1999/xlink}href').split(',')[1]))).convert('RGBA')
W=412
cx,cy=12,36.5
bg=blank(444,108)
bg.alpha_composite(wing.resize((250*S,91*S),Image.Resampling.LANCZOS),(0,12*S))
d=ImageDraw.Draw(bg)
def box(x1,y1,x2,y2,rad,c):
    d.rounded_rectangle(tuple(i*S for i in [x1,y1,x2,y2]),rad*S,c)
box(8,29,428,44,7.5,'#110e23dc')
box(10,30.5,426,42.5,6,'#a796d9dd')
box(10.7,31.2,425.3,41.8,5.3,'#302643ff')
orn=blank(444,108)
d=ImageDraw.Draw(orn)
d.text((319*S,23*S),'AzuRT',font=ImageFont.truetype(signature,21*S),anchor='ls',fill='#f9edff',stroke_width=2,stroke_fill='#251738')
bg.alpha_composite(bloom(orn,1.3,2))
save('scorebar-bg',bg)
x,y=grid(W,48)
u=x/W+.5
colors=np.array([[171,177,255],[208,186,255],[185,160,255],[222,199,255],[242,217,255]])
rgb=np.stack([np.interp(u,np.linspace(0,1,len(colors)),c) for c in colors.T],axis=-1)
d=np.hypot(np.maximum(abs(x)-(W/2-4),0),y)
bar=rgba([165,124,255],(.76*np.exp(-(d/7)**2)+.22*np.exp(-(d/11)**2))*np.clip((W/2-abs(x))/10,0,1))
bar.alpha_composite(rgba(rgb*(1-.18*np.clip(y/4,0,1)[...,None]),d<=4))
bar.alpha_composite(rgba([255,255,255],(d<=4)*(.8*np.exp(-((y+2.35)/.88)**2)+.22*np.exp(-(y/3)**2))))
save('scorebar-colour',bar)
mark=blank(28,32)
d=ImageDraw.Draw(mark)
disc(d,14,16,4,'#eee4ff')
disc(d,14,16,2.1,'#fffcff')
save('scorebar-marker',bloom(mark,1.7,2))
# The two eyes and double curve of :3 are drawn as strokes, keeping them clear at small sizes.
def judgment(name,top,bottom,miss=False):
    face=blank(100,100)
    for w,col in [(7.6,'#1b132bd9'),(4.8,top)]:
        layer=blank(100,100)
        d=ImageDraw.Draw(layer)
        if miss:
            for a,b in [(42,58),(58,42)]:
                line(d,[(a,42),(b,58)],col,w-1)
                for x,y in [(a,42),(b,58)]:disc(d,x,y,(w-1)/2,col)
        else:
            for y in (44.5,55.5):
                disc(d,38,y,w/2+.38,col)
            for sign in (-1,1):
                spline(d,[(47,50+sign*8.6),(59,50+sign*17),(67,50+sign*.7),(51,50)],col,w)
                disc(d,47,50+sign*8.6,w/2,col)
            disc(d,51,50,w/2,col)
        if w<5:
            _,y=grid(100,100)
            layer=rgba(mix(top,bottom,(y+8)/18),np.asarray(layer)[...,3]/255.)
        face.alpha_composite(layer)
    d=ImageDraw.Draw(face)
    if not miss:
        for y in (44.5,55.5):disc(d,37.4,y-.9,.95,'#ffffff')
    face=bloom(face,1.3,.7)
    for i in range(-1,42):
        t=max(0,i)/41 if i>=0 else .19
        scale=1+.13*math.sin(math.pi*min(1,t/.36))-.10*max(0,t-.4)
        sz=round(100*S*scale)
        f=blank(100,100)
        f.alpha_composite(face.resize((sz,sz),Image.Resampling.LANCZOS),((100*S-sz)//2,(100*S-sz)//2-round(t*t*8*S)))
        d=ImageDraw.Draw(f)
        twinkle=max(0,math.sin(math.pi*min(1,t/.6)))
        if twinkle>.03:
            for x,y,k in [(62+12*t,37-9*t,1),(33-12*t,59+5*t,.64)]:
                star(d,x,y,k*3.6*twinkle,k*5*twinkle,top)
        f.putalpha(f.getchannel('A').point(lambda p:round(p*min(1,.58+9*t,max(0,(1-t)/.55)))))
        save(name+('' if i<0 else '-'+str(i)),f)
judgment('hit100',(206,255,232),(101,226,172))
judgment('hit50',(215,238,255),(126,177,255))
judgment('hit0',(255,211,228),(255,106,155),True)
for n in list(files):
    if n.startswith('hit100k'):
        files[n]=files[n.replace('hit100k','hit100')]
# Navigation marks
guide=blank(20,14)
star(ImageDraw.Draw(guide),10,7,5.1,3.6,'#e3dbffc0')
save('followpoint',bloom(guide,1.3,1.1))
tick=blank(16,16)
star(ImageDraw.Draw(tick),8,8,5,5,'#f9f2ff')
save('sliderscorepoint',bloom(tick,1.1,1))
reverse=blank(52,52)
d=ImageDraw.Draw(reverse)
poly(d,[(19,5),(47,26),(19,47),(31,26)],'#fefaff')
poly(d,[(8,11),(25,26),(8,41),(17,26)],'#c6b7ff')
star(d,9,26,4.5,6,'#f4fcff')
save('reversearrow',bloom(reverse,1.8,1))
x,y=grid(256,256)
r=np.hypot(x,y)
follow=rgba(mix((137,236,255),(226,184,255),.5+x/136),
     .7*np.exp(-((r-59)/1.15)**2)+.20*np.exp(-((r-59)/6.7)**2)+.35*np.exp(-((r-63)/.6)**2))
save('sliderfollowcircle',follow)
# Keep both white numbers and the existing pastel rims unobstructed.
files['skin.ini']=files['skin.ini'].replace(b'2.1 / AzuRT',b'2.2.1 / AzuRT').replace(b'SELENE V2.1',b'SELENE V2.2.1').replace(b'SliderBorder: 245,247,247',b'SliderBorder: 220,213,248').replace(b'SliderTrackOverride: 23,24,25',b'SliderTrackOverride: 25,22,38')
release=json.loads(files['release.json'])
release.update(version='2.2.1',name='SELENE V2.2.1',changes='Orbe blanche à lumière diffuse, barre de vie lavande agrandie, repères étoilés et jugements :3.',cursor_px=96,trail_px=52)
files['release.json']=json.dumps(release,ensure_ascii=False,indent=2).encode()
files['LISEZ-MOI.txt']=files['LISEZ-MOI.txt'].replace(b'V2.1',b'V2.2.1')+'\nLes :3 menthe et bleu indiquent les 100 et les 50. La croix rose indique un raté.\n'.encode()
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
    for n,data in files.items():
        info=zipfile.ZipInfo(n,(2026,12,18,0,0,0))
        z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED)
