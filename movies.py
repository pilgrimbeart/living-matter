"""Generate study animations with Pillow."""
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont
import numpy as np

from cell import single, C, R
from sheet import run, x, y, contact, free, inside


def capture(low):
    frames = []
    hits = np.zeros(x.shape, bool)

    def sample(k, dt, v, fired, on, power):
        hits[inside] |= fired
        if k % 250:
            return
        closed = np.zeros_like(hits)
        closed[inside] = on
        frames.append((v.copy(), hits.copy(), closed, power))
        hits.fill(False)

    run(3, 17, low, .0001, frame=sample)
    return frames


@lru_cache(None)
def font(size):
    return ImageFont.truetype('DejaVuSans.ttf', size)


ink, muted, gold, teal = '#f6f7ed', '#a8bdd0', '#ffca64', '#68decb'


def canvas(w,h):
    im = Image.new("RGB",(w,h),'#0c1827')
    d = ImageDraw.Draw(im)
    def label(x,y,s,size=16,c=ink):
        d.text((x,y),s,font=font(size),fill=c)
    return im,d,label


def save(name,frames):
    frames[0].save('studies/'+name+'.gif',save_all=True,append_images=frames[1:],
                   duration=[80]*(len(frames)-1)+[1100],loop=0)


def lone():
    traces = [single(s)[0] for s in (.8,1.15,1.6)]
    frames = []
    for k in range(1,61):
        im,d,label = canvas(790,480)
        label(20,12,'One cell   /   10 kΩ feed',24)
        label(640,16,f'{k*2:3d} ms',21,gold)
        label(20,53,'Dashed lines at 0.9 and 1 V     •     Solid bar below trace = conducting',16,muted)
        for i,(a,s) in enumerate(zip(traces,(.8,1.15,1.6))):
            base = 180+125*i
            label(20,base-80,f'{s:g} V',22)
            label(20,base-48,'ON' if a[k*200,2] else 'OFF',17,gold if a[k*200,2] else muted)
            for h in (.9,1):
                for xx in range(110,770,10):
                    d.line((xx,base-80*h,xx+5,base-80*h),fill='#728396')
            d.line((110,base,770,base),fill=muted)
            z = a[:k*200+1:10]
            d.line([(110+5500*t,base-80*v) for t,v,_ in z],fill=teal,width=3)
            for t,_,state in z:
                if state:
                    xx = 110+5500*t
                    d.line((xx,base+5,xx,base+11),fill=gold)
        label(105,450,'0',15,muted)
        label(386,450,'Time (ms)',15,muted)
        label(738,450,'120',15,muted)
        frames.append(im)
    save('cell',frames)


def disc(rows):
    frames = []
    crop = np.s_[39:62,39:62]
    for k,pair in enumerate(zip(*rows),1):
        im,d,label = canvas(976,662)
        label(19,10,'3 V centre   /   grounded rim   /   seed 17',23)
        label(820,10,f'{25*k:4d} ms',23,gold)
        for i,t in enumerate(['Voltage  ·  0–3 V','Switches  ·  ×4 zoom','Stored  ·  0–4.5 µJ','Outflow  ·  0–2 mW']):
            label(19+i*240,53,t,18)
        for j,(v,hits,closed,power) in enumerate(pair):
            top = 117+j*267
            label(19,top-30,f'Reopens at {(.9,.99)[j]} × closing voltage      |      Input {power*1000:.2f} mW',17,teal)
            flow = sum(v*np.maximum(v-np.roll(v,shift,axis),0)/R
                       for axis in (0,1) for shift in (-1,1))
            for col,data in enumerate([v/3,None,C*v*v/9e-6,flow/.002]):
                if data is None:
                    rgb = np.zeros((*x.shape,3),np.uint8)
                    rgb[free] = (30,49,66)
                    rgb[closed] = (50,147,148)
                    rgb[hits] = (255,246,170)
                    rgb[contact] = (117,125,148)
                    rgb = rgb[crop]
                else:
                    intensity = np.sqrt(np.clip(data,0,1))[...,None]
                    rgb = (np.array([17,35,54])+intensity*[238,210,144]).astype('uint8')
                    rgb[~(free|contact)] = (12,24,39)
                    if col==2:
                        rgb[contact] = (17,35,54)
                im.paste(Image.fromarray(rgb).resize((230,230),Image.Resampling.NEAREST),
                         (19+240*col,top))
        label(19,622,'Switches    dark = open    •    teal = on    •    bright = closed in last 25 ms    •    grey = supply',17)
        frames.append(im)
    save('disc',frames)


def raster(data):
    sites,intact,alone = data
    frames = []
    for k in range(1,51):
        im,d,label = canvas(850,394)
        label(18,12,'Who still fires when the other switches freeze?',23)
        label(18,52,'Each tick is a closure. Each lower row is a separate copy of the sheet.',16,muted)
        for i,(a,b) in enumerate(sites):
            pos = 94+i*50
            label(16,pos,f'({a}, {b})',17)
            for offset,arr,col in [(0,intact,teal),(16,alone,gold)]:
                d.line((102,pos+offset,802,pos+offset),fill='#344559')
                for t in np.flatnonzero(arr[:20*k,i]):
                    xx = 102+.7*t
                    d.line((xx,pos+offset-6,xx,pos+offset+6),fill=col,width=2)
        label(95,332,'0',15)
        label(318,332,'Time after intervention (ms)',15)
        label(780,332,'100',15)
        label(100,361,'Upper   /   intact',17,teal)
        label(360,361,'Lower   /   only this switch free',17,gold)
        frames.append(im)
    save('freeze',frames)


def partners(rows,seed=17):
    frames = []
    for k in range(1,81):
        im,d,label = canvas(884,476)
        label(18,10,'Can two cells keep each other firing?',24)
        label(215,53,'Change one switch',18,gold)
        label(568,53,'Release',18,teal)
        first = 'Change A (0, −7)   /   watch B (3, −6)' if seed==17 else 'Change A (−7, −1)   /   watch B (−7, 1)'
        for i,title in enumerate([first,
                                  'Change B   /   watch A']):
            top = 88+171*i
            label(18,top,title,17)
            for j,name in enumerate(['Intact','Held open','Held closed','Mean load']):
                pos = top+43+32*j
                label(18,pos-11,name,16,muted)
                d.line((160,pos,860,pos),fill='#344559')
                for t in np.flatnonzero(rows[4*i+j,:25*k]):
                    xx = 160+.35*t
                    d.line((xx,pos-9,xx,pos+9),fill=gold if t<1000 else teal,width=2)
        d.line((510,78,510,418),fill=ink)
        label(153,434,'0',16)
        label(490,434,'100',16)
        label(822,434,'200 ms',16)
        label(202,434,'One tick per closure',16,muted)
        frames.append(im)
    save('pair' if seed==17 else 'pair23',frames)


if __name__ == '__main__':
    from freeze import compare
    from pair import pair
    lone()
    disc([capture(l) for l in (.9,.99)])
    raster(compare(17,.0001))
    partners(pair(.0001))
    partners(pair(.0001,23),23)
