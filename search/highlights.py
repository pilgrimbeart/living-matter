"""Recorded model states (no interpolated animation)."""
from gallery import canvas,color,white,teal,gold,dim,save,Image,root,np
from challenges import thermal,interrupt,axes
from outline import response,shapes
from voltage import free


def panel(im,left,top,z,size):
    im.paste(Image.fromarray(color(z)).resize((size,size),0),(left,top))


def geometry():
    names=['disc2','disc4','square','bar']
    data=[response(name) for name in names]
    for k in [*range(770,830,2),*range(830,1010,6),*range(1010,2000,25)]:
        im,d,label=canvas(944,408)
        label(20,12,'238    /    A filled pulse leaves an outline',24)
        label(757,13,f't = {(k+1)/10:5.1f}',20,teal)
        label(20,54,'Writing the filled shapes' if 780<=k<800 else 'Uniform background' if k>=800 else 'Before the pulse',18,gold)
        for j,(z,t) in enumerate(zip(data,['Small disc','Large disc','Square','Thin bar'])):
            left=20+231*j
            label(left,96,t,17,dim)
            panel(im,left,126,z[k],210)
            label(left,346,f'{(z[k]>.5).sum()} high sites',16,white)
        label(20,380,'Each panel is a separate 20 × 20 sheet. Playback speeds up after the pulse. Yellow means high activity.',15,dim)
        yield im


def loss():
    pairs=[('live','Heat exchange'),('isolated','Isolated'),('cut','Cut links at 120'),('erase-one','Erase one at 120')]
    data=[[thermal(i,cond) for cond,_ in pairs] for i in [210,238]]
    for k in [*range(0,760,20),*range(760,840,4),*range(840,1160,16),*range(1160,1260,5),*range(1260,2000,20)]:
        im,d,label=canvas(945,586)
        label(20,12,'Do the high sites need their neighbours?',23)
        label(766,13,f't = {(k+1)/10:5.1f}',20,teal)
        label(20,53,'Original inputs' if k<800 else 'Uniform background' if k<1200 else 'Uniform background after intervention',17,gold)
        for j,(_,t) in enumerate(pairs):
            left=127+j*203
            label(left,92,t,17)
            for i,key in enumerate(['210','238']):
                top=126+210*i
                if j==0:
                    label(16,top+66,key,21,teal)
                    label(16,top+100,['Gradient','Two spots'][i],16,dim)
                panel(im,left,top,data[i][j][k],185)
        label(20,549,'Dark = low activity     •     Yellow = high activity     •     Slower playback around t = 80 and 120',16,dim)
        yield im


def electricity():
    keys=['dc','broad','narrow','rectified']
    frames=[np.load('/tmp/volts_'+s+'.npz') for s in keys]
    hits=[a['h'] for a in frames]
    for k in range(100):
        im,d,label=canvas(950,520)
        label(18,12,'Same 3 V RMS    /    different waveforms',24)
        label(767,13,f'{10*(k+1):4d} ms',21,teal)
        label(18,54,'Top traces show the applied voltage over the last 10 ms. The discs count switch closures.',17,dim)
        for j,(name,a,h) in enumerate(zip(['DC','Broadband AC','Narrowband AC','Rectified broad'],frames,hits)):
            x=20+233*j
            label(x,99,name,18)
            d.line((x,169,x+205,169),fill='#41566c')
            d.line([(x+i*2,169-v*3.1) for i,v in enumerate(a['v'][100*k:100*k+100])],fill=teal,width=2)
            z=np.where(free,.03+np.minimum(h[k]/10,.97),0.)
            panel(im,x,222,z,202)
            d.ellipse((x,222,x+201,423),outline=dim)
            label(x,436,f'{h[k].sum():,} closures',16,gold)
        label(20,484,'Dark = none     •     Yellow = 10 or more per cell     •     Broadband 5–4,000 Hz     •     Narrowband 5–20 Hz',15,dim)
        yield im


def rescue():
    data=[[interrupt(*axes(i),m,'small')[1] for m in (1,6)] for i in [9,384]]
    for k in range(1150,1440,3):
        im,d,label=canvas(950,424)
        label(20,12,'Can four cells keep cycling without input?',23)
        label(770,13,f't = {(k+1)/10:.1f}',19,teal)
        label(20,54,'Central 2 × 2 disconnected from input' if 1200<=k<1400 else 'Whole sheet driven',17,gold)
        for j,z in enumerate([data[0][0],data[0][1],data[1][0],data[1][1]]):
            x=20+j*232
            label(x,92,('009' if j<2 else '384')+('  /  linked' if j%2==0 else '  /  cut links'),17)
            panel(im,x,126,z[k],200)
            d.rectangle((x+89,215,x+110,236),outline=white)
            seq=z[1150:k+1,9:11,9:11].mean((1,2))
            if len(seq)>1:d.line([(x+t*.68,382-y*40) for t,y in enumerate(seq)],fill=teal,width=2)
        label(20,397,'Trace = mean activity of the four central sites. Link removal applies across the sheet at t = 120.',15,dim)
        yield im


if __name__=='__main__':
    save('outline',geometry(),100)
    save('heat',loss(),90)
    save('electric',electricity(),80)
    save('small',rescue(),80)
