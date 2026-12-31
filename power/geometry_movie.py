"""Use the first geometry replication seed. Display triangular neighbours as staggered rows."""
from symmetry_geometry import trial,np,root
from PIL import Image,ImageDraw
from movies import font
import csv


def draw():
    streams=[]
    with (root/'symmetry_geometry.csv').open() as f:ref=list(csv.reader(f))[1:]
    for tri in [False,True]:
        frames=[]
        rows=list(trial(32,tri,True,frames))
        assert list(map(str,rows[0]))==ref[60 if tri else 12]
        stream=np.asarray(frames)
        streams.append(stream)
    frames=[]
    windows=[(t,4) for t in range(4,85,2)]+[(t,24) for t in range(108,1201,48)]+[(t,24) for t in range(1224,1681,24)]
    for t,w in windows:
        im=Image.new('RGB',(812,482),'#081926')
        d=ImageDraw.Draw(im)
        def label(x,y,msg,size=16,c='#ebf5f9'):d.text((x,y),msg,font=font(size),fill=c)
        label(20,12,'Same rule, different neighbours',24)
        label(572,17,f'Steps {t-w+1}–{t}',18,'#99bacc')
        for q,(title,stream) in enumerate(zip(['Four neighbours','Six neighbours'],streams)):
            offset=27+398*q
            label(offset,57,title,19)
            b,f,net=stream[t-w:t].mean(0)
            for i,j in np.ndindex(32,32):
                x=offset+16+10*j if not q else offset+11+10*((j-i/2)%32)
                y=94+10*i if not q else 114+8.66*i
                v=net[i,j]
                frac=min(1.,abs(v)/.32)
                target=[255,190,69] if v<0 else [76,218,206]
                col=tuple(int(a+(z-a)*frac) for a,z in zip([35,62,81],target))
                d.ellipse((int(x)-4,int(y)-4,int(x)+4,int(y)+4),fill=col)
            label(offset,420,f'Switching at {100*f.mean():.2f}% of capacity',17)
        label(24,454,'● Net exporter',15,'#ffbe45')
        label(181,454,'● Net importer',15,'#4cdace')
        label(350,454,'Dim = little net flow     /     Seed 301',15,'#adc6d6')
        frames.append(im.quantize(96,dither=Image.Dither.NONE))
    frames[0].save(root/'geometry.gif',save_all=True,append_images=frames[1:],loop=0,
                   duration=[140]*(len(frames)-1)+[1800],optimize=False)


if __name__=='__main__':draw()
