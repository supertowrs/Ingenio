"""Generate the original illustrated cover and icon. Run with uv run --with pillow."""
from PIL import Image,ImageDraw,ImageFilter
from random import Random
from math import sin,cos,pi
from pathlib import Path
import json
rng=Random(76)
root=Path(__file__).resolve().parents[1]/'Ingenio'/'Assets.xcassets'
def save_info(folder,images=None):
    info=dict(info={'author':'xcode','version':1})
    if images:info['images']=images
    (folder/'Contents.json').write_text(json.dumps(info,indent=2))
save_info(root)
w,h=2160,1080
im=Image.new('RGB',(w,h))
d=ImageDraw.Draw(im)
def fade(a,b,p):
    return tuple(round(x+(y-x)*max(0,min(1,p))) for x,y in zip(a,b))
for y in range(h):
    color=fade((11,28,44),(51,122,135),y/620) if y<620 else fade((51,122,135),(250,169,96),(y-620)/200)
    d.line((0,y,w,y),color)
def glow(x,y,r,c,a):
    global im,d
    layer=Image.new('L',im.size,0)
    ImageDraw.Draw(layer).ellipse((x-r,y-r,x+r,y+r),fill=a)
    im.paste(c,mask=layer.filter(ImageFilter.GaussianBlur(r*.7)))
    d=ImageDraw.Draw(im)
def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def poly(points,color):d.polygon(points,color)
def star(x,y,r,c):
    poly([(x+cos(i*pi/4)*r*(.18 if i%2 else .75),y+sin(i*pi/4)*r*(.18 if i%2 else 1)) for i in range(8)],c)
glow(1560,610,315,(255,183,89),144)
for _ in range(550):
    x,y=rng.randrange(w),rng.randrange(670)
    r=rng.choice([1,1,1,2,2,3])
    dot(x,y,r,rng.choice(['#fbd995','#a0d4c7','#638e96']))
for x,y,s in [(1130,240,26),(1850,170,22),(1460,87,14),(2080,300,16),(970,450,16),(1325,438,11),(1250,92,9)]:star(x,y,s,'#ffe7a7')
# Moon, with a circular halo
glow(1360,300,113,(255,219,128),80)
for r in [151,160,197]:
    d.ellipse((1360-r,300-r,1360+r,300+r),outline='#a0a983',width=2)
dot(1360,300,122,'#ffdea0')
for i in range(155):
    y=rng.randint(-112,112)
    x=int((122**2-y**2)**.5)
    d.line((1360-x,300+y,1360-x+rng.randrange(1,x),300+y),'#f4c27e',rng.randint(1,3))
for _ in range(85):
    x,y=rng.randrange(w),rng.randrange(395,720)
    length=rng.randrange(28,220)
    d.line((x,y,x+length,y),fade(im.getpixel((x,y)),(255,215,145),.31),rng.randrange(1,6))
for z,c in enumerate(['#477781','#285365','#173847']):
    points=[(x,720+z*46-abs(sin(x/175+z))*rng.uniform(90,115)-78*sin(x/97+z)-30*sin(x/31)) for x in range(0,w+10,9)]
    poly([(0,h),*points,(w,h)],c)
for y in range(810,h):
    d.line((0,y,w,y),fade((49,112,118),(10,32,49),(y-810)/270))
for _ in range(1500):
    x,y=rng.randrange(w),rng.randrange(810,h)
    a=abs(x-1360)<rng.randrange(15,145)
    d.line((x,y,x+rng.randrange(4,90),y),rng.choice(['#ffd78b','#e89558'] if a else ['#679899','#143a4a','#255564']),rng.randint(1,4))
# Beacon beams
beam=Image.new('RGBA',im.size)
bd=ImageDraw.Draw(beam)
for sign in [-1,1]:
    bd.polygon([(1690,301),(1690+sign*900,285),(1690+sign*900,545),(1690,337)],(255,222,140,50))
    bd.line((1690,302,1690+sign*900,285),(255,237,182,110),3)
im=Image.alpha_composite(im.convert('RGBA'),beam).convert('RGB')
d=ImageDraw.Draw(im)
ink='#0b2130'
def tree(x,y,s,c):
    d.line((x,y,x,y-s),c,max(2,int(s/35)))
    for i in range(55):
        f=rng.uniform(.05,1)
        half=s*f*rng.uniform(.08,.22)
        top=y-s*(1-f)
        poly([(x,top-s*.08),(x-half,top+s*.04),(x,top),(x+half,top+s*.04)],c)
for i in range(40):
    x=rng.randint(1850,2200)
    tree(x,781-(x-1850)*.35,rng.randrange(60,300),'#102e38')
poly([(1340,1080),(1430,938),(1515,882),(1505,825),(1603,741),(1754,716),(1872,757),(2014,673),(2160,613),(2160,h)],ink)
for _ in range(125):
    x,y=rng.randint(1430,w-2),rng.randint(711,1060)
    if im.getpixel((x,y))==(11,33,48):
        d.line((x,y,x-45,y+22),'#1c4149',rng.randint(2,7))
# Lighthouse, lit face and shadow
poly([(1642,385),(1738,385),(1781,750),(1599,750)],'#ffe1a3')
poly([(1696,385),(1738,385),(1781,750),(1701,750)],'#9e7561')
poly([(1720,385),(1738,385),(1781,750),(1745,750)],'#473f42')
for y in (446,604):
    r=int(48+(y-385)*.116)
    poly([(1690-r,y),(1690+r,y),(1690+r+8,y+65),(1690-r-8,y+65)],'#cf523f')
    poly([(1698,y),(1690+r,y),(1690+r+8,y+65),(1698,y+65)],'#78363a')
for y in [410,542,696]:
    d.rounded_rectangle((1655,y,1674,y+36),8,ink)
for i in range(64):
    y=rng.randrange(390,750)
    x=int(1690+45+(y-385)*.11)
    d.line((x-20,y,x,y),ink,2)
poly([(1601,353),(1779,353),(1738,399),(1642,399)],ink)
d.rectangle((1630,278,1750,352),ink)
d.rectangle((1640,284,1740,345),'#ffbc58')
for x in [1643,1666,1714,1737]:
    d.line((x,276,x,350),ink,6)
for x in range(1602,1781,18):d.line((x,331,x,361),ink,4)
d.line((1602,331,1781,331),ink,5)
poly([(1611,277),(1690,215),(1769,277)],ink)
poly([(1611,277),(1690,215),(1655,277)],'#d77646')
d.line((1690,219,1690,175),ink,7)
dot(1690,171,10,'#ffc471')
glow(1690,314,60,(255,181,49),200)
dot(1690,314,21,'#fff6b8')
star(1690,314,56,'#fff3b0')
for x,y in [(1030,541),(1090,496),(970,489),(1460,520)]:
    d.line((x-25,y-10,x-9,y-8,x,y,x+8,y-10,x+20,y-16),ink,5)
for i in range(14):
    x=rng.randrange(1900,2170)
    tree(x,980,rng.randrange(230,520),'#081c26')
# Fine grain
noise=Image.effect_noise(im.size,22).convert('RGB')
im=Image.blend(im,noise,.085)
folder=root/'Bahia.imageset'
folder.mkdir(exist_ok=True)
im.resize((1620,810),Image.Resampling.LANCZOS).save(folder/'Bahia.jpg',quality=92)
save_info(folder,[dict(filename='Bahia.jpg',idiom='universal',scale='1x')])
icon=im.crop((1050,0,2130,1080)).resize((1024,1024),Image.Resampling.LANCZOS)
icon.save(root/'AppIcon.appiconset'/'Icon.png')
save_info(root/'AppIcon.appiconset',[dict(filename='Icon.png',idiom='universal',platform='ios',size='1024x1024')])
