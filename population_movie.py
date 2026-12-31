"""Full disc and aligned switch detail, one frame per observation window."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from movies import canvas, ink, muted, gold, teal, font
from population import observe, stimuli, contact, free

titles = {'hold':'Two approaches to 6.45 V','sweep':'Slow rise and fall','steps':'Power steps and an outage',
          'jumps':'Random jumps every 80 ms'}
bg = '#0c1827'
pink = '#f08c96'
navy = (12,24,39)
cyan = (43,157,157)
bright = (255,223,106)


def draw(v,on,hits,levels,name):
    repeat = (hits>=2).sum((1,2))
    once = (hits==1).sum((1,2))
    width,height = 956,740
    base,d,label = canvas(width,height)
    label(22,12,titles[name],26)
    label(22,57,'Whole sheet   /   radius 50',18,muted)
    label(543,57,'Central 29 × 29 cells',18,muted)
    for pos,colour,txt in [(545,'#78869a','Source'),(695,'#2b9d9d','On'),(794,'#314e69','Off')]:
        d.rectangle((pos,505,pos+15,520),fill=colour)
        label(pos+22,501,txt,16)
    label(544,537,'Closures in the last 20 ms',16,muted)
    for pos,col,txt in [(545,pink,'One'),(702,gold,'Two or more')]:
        d.rectangle((pos,568,pos+15,583),fill=col)
        label(pos+21,564,txt,16)
    label(22,602,'Blue shading shows voltage in open cells (0–1 V). The outer rim is grounded.',15,muted)
    label(22,636,'Supply',16,teal)
    label(22,686,'Repeaters',16,gold)
    n = len(v)
    def xpos(i):
        return 149+718*i/n
    for top in [633,683]:
        d.rectangle((149,top,867,top+36),fill='#142941')
    vmin,vmax = (5.7,7.2) if name=="hold" else (0,9)
    for i,source in enumerate(levels[19::20]):
        xx = xpos(i)
        yy = 669-36*(source-vmin)/(vmax-vmin)
        d.line((xx,yy,xpos(i+1),yy),fill=teal,width=2)
        if i:
            d.line((xx,yy,xx,prev),fill=teal,width=2)
        prev = yy
    label(97,629,f'{vmax:g} V',14,muted)
    label(97,652,f'{vmin:g} V',14,muted)
    limit = 50 if name=='jumps' else 25
    label(113,679,str(limit),14,muted)
    for k in range(n):
        im = base.copy()
        p = ImageDraw.Draw(im)
        def put(xx,yy,s,size=18,c=ink):
            p.text((xx,yy),s,font=font(size),fill=c)
        put(642,15,f'{levels[20*k+19]:.2f} V',22,teal)
        put(794,15,f'{20*(k+1):4d} ms',22)
        shade = np.clip(np.round(v[k]*12),0,12)[...,None]
        rgb = (np.array([17,35,55])+shade*[3,5,7]).astype('uint8')
        rgb[~free]=navy
        rgb[contact]=(120,134,154)
        rgb[on[k]&free]=cyan
        rgb[hits[k]==1]=(240,140,150)
        rgb[hits[k]>=2]=bright
        im.paste(Image.fromarray(rgb).resize((505,505),Image.Resampling.NEAREST),(19,88))
        p.ellipse((19,88,523,592),outline="#647d98",width=2)
        p.rectangle((199,268,343,412),outline='#92a8bd')
        small = Image.fromarray(rgb[36:65,36:65]).resize((406,406),Image.Resampling.NEAREST)
        im.paste(small,(543,88))
        for a in range(0,407,14):
            p.line((543+a,88,543+a,494),fill=bg)
            p.line((543,88+a,949,88+a),fill=bg)
        for i,j in zip(*np.where(hits[k,36:65,36:65]>=2)):
            xx,yy=550+14*j,95+14*i
            p.ellipse((xx-2,yy-2,xx+2,yy+2),fill=bg)
        put(630,563,str(once[k]),18,pink)
        put(863,563,str(repeat[k]),18,gold)
        for m,num in enumerate(repeat[:k+1]):
            if num:
                p.rectangle((xpos(m),719-36*num/limit,xpos(m+1)-1,719),fill=gold)
        xx = xpos(k+1)
        p.line((xx,630,xx,722),fill=ink,width=2)
        put(881,636,f'{levels[20*k+19]:.2f}',16,teal)
        put(881,686,str(repeat[k]),17,gold)
        yield im


def render(name,cache=None):
    levels = stimuli()[name]
    if cache:
        data = np.load(Path(cache)/(name+'.npz'))
        v,on,hits = [data[key] for key in ('v','on','hits')]
    else:
        v,on,hits = map(np.array,zip(*observe(levels)))
    frames = []
    for im in draw(v,on,hits,levels,name):
        if not frames:
            palette = im.quantize(160)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save('studies/'+name+'.gif',save_all=True,append_images=frames[1:],
                   duration=[80]*(len(frames)-1)+[800],loop=0,optimize=False)


if __name__ == '__main__':
    for name in titles:
        render(name)
