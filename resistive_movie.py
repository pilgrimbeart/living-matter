"""Animations of whole plates and differences from unperturbed trajectories."""
import numpy as np
from PIL import Image,ImageDraw
from movies import canvas,ink,muted,gold,teal,font
from resistive import free,patch,distance
import csv

bg = (12,24,39)
rose = '#ff879c'


def cached(tag):
    with np.load('/tmp/'+tag+'.npz') as a:
        return {key:a[key] for key in a.files}


def disc(im,left,top,pixels,scale=3,mark=False):
    a = np.empty((*free.shape,3),np.uint8)
    a[:] = bg
    a[free] = pixels
    size = scale*101
    im.paste(Image.fromarray(a).resize((size,size),Image.Resampling.NEAREST),(left,top))
    d = ImageDraw.Draw(im)
    d.ellipse((left,top,left+size-1,top+size-1),outline='#70859d')
    if mark:
        xx,yy = left+72.5*scale,top+50.5*scale
        r = 6*scale
        d.ellipse((xx-r,yy-r,xx+r,yy+r),outline=ink,width=2)


def cells(a,k):
    rgb = np.where(a['s'][k,:,None],[35,143,150],[32,55,83])
    rgb[a['h'][k]==1] = (242,133,156)
    rgb[a['h'][k]>=2] = (255,223,105)
    return rgb


def save(name,images,ms=90):
    # Quantize each frame independently, including silent startup frames.
    frames = []
    for im in images:
        frames.append(im.quantize(128,dither=Image.Dither.NONE))
    frames[0].save('studies/'+name+'.gif',save_all=True,append_images=frames[1:],
                   duration=[ms]*(len(frames)-1)+[900],loop=0,optimize=False)


def overview():
    data = [(rp,cached('rp%d'%rp)) for rp in (0,10,100)]
    for k in range(100):
        im,d,label = canvas(996,845)
        label(22,12,'How far does the power reach?',25)
        label(831,13,f'{(k+1)*5:3d} ms',22,teal)
        label(22,52,'Upper plate    /    brighter means higher voltage    /    6.2 V at the rim',17,muted)
        for i,(rp,a) in enumerate(data):
            xx = 19+328*i
            label(xx+3,84,'Ideal conductor' if not rp else f'{rp} Ω per link',19)
            sag = a['d'][k]
            z = np.sqrt(np.clip(sag/3,0,1))[:,None]
            disc(im,xx,117,[241,234,170]-z*[215,190,103])
            label(xx+8,425,f'Minimum   {6.2-sag.max():.3f} V',17,ink)
            disc(im,xx,495,cells(a,k),mark=40<=k<44)
            label(xx+6,804,f'{(a["h"][k]>=2).sum():,} repeaters',17,gold)
        label(22,463,'Cells   /   blue off    •    teal on    •    pink fired once    •    yellow fired twice or more in 5 ms',17,muted)
        if 40<=k<44:
            label(561,15,'Local load applied',20,rose)
        yield im


def measure():
    with open('studies/resistive.csv','w') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('trial end_ms min_V peak_extra_sag_mV repeaters excess_in_patch excess_5_10 excess_10_15 excess_15_20 excess_beyond20'.split())
        for tag in ['rp0','rp5','rp10','rp100','check17_50_1','check23_50_0','check17_25_0']:
            a = cached(tag)
            delta = a['h'].astype(int)-a['b']
            zones = np.digitize(distance[free],[5,10,15,20],right=True)
            print(tag,'before repeaters', (a['h'][39]>=2).sum(), 'max extra mV',
                  (a['d']-a['z']).max()*1000)
            def late(h):
                return (h[60:80].sum(0)>=2)&(h[80:].sum(0)>=2)
            active,base = late(a['h']),late(a['b'])
            print('late sites, gained, lost, closures, baseline, absolute bin differences',
                  active.sum(),(active&~base).sum(),(base&~active).sum(),
                  a['h'][60:].sum(),a['b'][60:].sum(),abs(delta[60:]).sum())
            for k in range(100):
                out.writerow([tag,5*k+5,round(6.2-a['d'][k].max(),7),
                              round((a['d'][k]-a['z'][k]).max()*1000,7),
                              (a['h'][k]>=2).sum(),*[delta[k,zones==q].sum() for q in range(5)]])


def differences(tag='rp10'):
    a = cached(tag)
    diff = a['h'].astype(int)-a['b']
    drop = 1e6*(a['d']-a['z'])
    scale = max(1,int(np.ceil(np.abs(drop).max()/10)*10))
    for k in range(32,100):
        im,d,label = canvas(920,675)
        label(20,12,'What did the pulse change?',25)
        label(748,14,f'{5*k+5:3d} ms',21,teal)
        label(20,56,'Extra plate voltage drop',19)
        label(484,56,'Change in cell closures',19)
        z = np.clip(drop[k]/scale,-1,1)[:,None]
        color = [32,51,74]+np.maximum(z,0)*[221,168,28]+np.maximum(-z,0)*[49,153,163]
        disc(im,20,94,color,4,40<=k<44)
        rgb = np.zeros((free.sum(),3),np.uint8)
        rgb[:] = (32,51,74)
        rgb[diff[k]>0] = (255,223,105)
        rgb[diff[k]<0] = (81,204,237)
        disc(im,484,94,rgb,4,40<=k<44)
        label(20,507,f'Peak drop  {max(0,drop[k].max()):.1f} µV',18,gold)
        label(486,507,f'More  {(diff[k]>0).sum()} cells',18,gold)
        label(690,507,f'Fewer  {(diff[k]<0).sum()}',18,'#51cced')
        label(20,550,f'Left   /   yellow = lower voltage, blue = higher    •    full scale ±{scale} µV',17,muted)
        label(20,580,'Right   /   closures in the last 5 ms compared with the undisturbed sheet',17,muted)
        label(20,625,'Load on' if 40<=k<44 else 'Load off',18,rose if 40<=k<44 else ink)
        for lo,hi,c in [(32,40,muted),(40,44,rose),(44,100,muted)]:
            d.rectangle((145+(lo-32)*11,634,145+(hi-32)*11,641),fill=c)
        xx = 145+(k-31)*11
        d.line((xx,624,xx,650),fill=ink,width=3)
        yield im


if __name__ == '__main__':
    measure()
    save('resistive',overview())
    save('pulse',differences(),130)
    save('pulse100',differences('rp100'),130)
