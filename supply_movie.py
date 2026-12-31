"""Show closure counts and distinguish continuous conduction from inactivity."""
from movies import canvas, save, ink, muted, gold, teal
from supply import Trial, np


def record(seed,source):
    t = Trial(seed)
    logs = []
    for fixed,duty in [(-1,None),(1,None),(0,None),(1,-1),(0,-1)]:
        sheet = t.initial.copy()
        log = np.vstack([t.advance(sheet,v,ms,fixed,duty)
                         for v,ms in [(3,100),(source,500),(3,200)]])
        logs.extend(log.T if fixed<0 else [log[:,1-fixed]])
    a = np.array(logs)
    hits = (np.diff(a,axis=1,prepend=a[:,:1])>0).reshape(6,80,100).sum(2)
    duty = a.reshape(6,80,100).mean(2)
    print(seed,'last 100 ms of hold / return',hits[:,50:60].sum(1),hits[:,70:].sum(1))
    return hits,duty


def film():
    records = [record(17,2.93),record(23,3.095)]
    frames = []
    for k in range(1,81):
        im,d,label = canvas(930,592)
        label(22,12,'Which neighbours keep A and B firing?',24)
        label(798,15,f'{10*k:3d} ms',21,teal)
        label(22,53,'Bar height = closures per 10 ms    /    Flat line at top = stuck ON, at bottom = OFF',17,muted)
        for group,(hits,duty) in enumerate(records):
            y = 93+group*242
            label(22,y,['Seed 17','Seed 23'][group],18)
            label(188,y,'3 V',17,muted)
            label(340,y,['Supply falls to 2.930 V','Supply rises to 3.095 V'][group],18)
            label(741,y,'Back to 3 V',17,muted)
            for i in range(6):
                bottom = y+57+i*32
                c = [teal,gold,ink][i//2]
                label(22,bottom-22,['Live','Fixed','Variable'][i//2]+'   '+('A','B')[i%2],16,c)
                d.rectangle((166,bottom-24,885,bottom),fill='#162a3d')
                for j in range(k):
                    xx = 166+j*9
                    if hits[i,j]:
                        d.rectangle((xx,bottom-2*int(hits[i,j]),xx+6,bottom),fill=c)
                    else:
                        yy = bottom-round(24*duty[i,j])
                        d.line((xx,yy,xx+8,yy),fill=c,width=2)
            for xx in (256,706):
                d.line((xx,y+28,xx,y+222),fill=muted)
        label(22,563,'Variable = a voltage-dependent resistor with no memory. Each replacement tests one target at a time.',15,muted)
        frames.append(im)
    save('supply',frames)


if __name__ == '__main__':
    film()
