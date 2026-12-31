"""One synchronized contact sheet per coupling plus the broadband extension."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from screen import cache,root
from register import couplings
from functools import lru_cache

navy='#0a1828'
white='#f3f5ef'
dim='#aec6d6'
gold='#ffcf77'
teal='#62dacc'
labels=['Relay','Exhaustion','Slow positive','Slow negative','Goldilocks','Competition','Sensitivity','Storage']
world=['Uniform','Gradient','Periodic','Random','Moving','Two spots','Omission','Decline']
short=['Resistive','Capacitive','Inductive','Thermal','Resource','Nonlinear','Adaptive','Mechanical']
@lru_cache(None)
def font(n):
    return ImageFont.truetype('DejaVuSans.ttf',n)


def canvas(w,h):
    im=Image.new('RGB',(w,h),navy)
    d=ImageDraw.Draw(im)
    def label(x,y,msg,n=16,color=white):
        d.text((x,y),msg,font=font(n),fill=color)
    return im,d,label


def color(a):
    t=np.linspace(0,1,16)
    table=np.array([np.interp(t,[0,.48,1],p) for p in ([20,31,255],[43,143,218],[67,154,116])]).T
    return table[np.rint(np.clip(a,0,1)*15).astype(int)].astype('uint8')


def save(name,images,ms=90):
    # One shared palette prevents brightness flicker between frames.
    frames=[]
    for im in images:
        if not frames:
            palette=im.copy()
            ImageDraw.Draw(palette).rectangle((0,0,80,40),fill=gold)
            palette.paste(Image.fromarray(color(np.linspace(0,1,16)[None,:])).resize((320,20),0),(90,0))
            palette=palette.quantize(128)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save(root/(name+'.gif'),save_all=True,append_images=frames[1:],
                   duration=[ms]*(len(frames)-1)+[950],loop=0,optimize=False)


def atlas(a):
    base,d,label=canvas(994,861)
    title=couplings[a][0]+' coupling' if a<8 else 'Broadband energy   /   coupling by column'
    label(18,9,title,24)
    label(18,50,'Cell law',15,dim)
    ids=np.arange(64).reshape(8,8)+1+a*64
    if a==8:ids=ids.T
    data=np.array([[np.load(cache/f'{i:03}.npy') for i in row] for row in ids])
    for j,key in enumerate(world if a<8 else short):
        label(150+105*j,50,key,15,teal)
    for i,law in enumerate(labels):
        label(15,107+i*92,law,16)
        for j in range(8):
            label(209+105*j,136+i*92,f'{ids[i,j]:03}',12,dim)
    label(17,818,'Mean activity   0',14,dim)
    base.paste(Image.fromarray(color(np.linspace(0,1,16)[None,:])).resize((118,13),0),(145,821))
    label(270,818,'1',14,dim)
    label(328,818,'Each frame averages 2 time units. Numbers identify registered cases.',15,dim)
    for k in range(100):
        im=base.copy()
        p=ImageDraw.Draw(im)
        phase='History' if k<40 else 'Common drive' if k<60 else 'Input cut' if k in [*range(60,70),*range(80,90)] else 'Recovery'
        if a==8 and phase in ('History','Common drive'):phase='Broadband'
        p.text((667,15),phase,font=font(18),fill=gold)
        p.text((880,15),f't = {2*k+2:3}',font=font(18),fill=white)
        cells=color(data[:,:,k]/255)
        for i in range(8):
            for j in range(8):
                im.paste(Image.fromarray(cells[i,j]).resize((60,60),0),(151+105*j,79+92*i))
        yield im


if __name__=='__main__':
    for a in range(9):
        save(f'grid-{a+1}',atlas(a))
        print(a,flush=True)
