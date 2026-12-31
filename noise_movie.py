"""One common supply, one target, two types of replay."""
import numpy as np
from movies import canvas, save, ink, muted, gold, teal
from noise import Trial, drive, tapes, bins
from feedback import compare


def movie():
    t = Trial(23)
    i,levels,base,loaded,replay = next(compare(t,401))
    controls = dict(tapes(base[:,1],t.us))
    shifted,mean = [drive(t,levels,1,controls[key])[0] for key in ('shift250','mean10')]
    rows = [('Live',base,teal),('250 ms shift',shifted,gold),('10 ms mean',mean,ink),
            ('Live',loaded,teal),('Replay',replay,gold)]
    frames = []
    for k in range(1,101):
        im,d,label = canvas(972,650)
        label(22,14,'Does a neighbour need to respond?',25)
        label(800,16,f'{k*10:4d} ms',21,teal)
        label(22,56,'Sheet 23   /   target A   /   noise 401                        Each column covers 10 ms',17,muted)
        label(22,107,'Supply (V)',16)
        label(132,86,'3.06',14,muted)
        label(132,141,'2.94',14,muted)
        d.line((178,122,878,122),fill='#536576')
        for n in range(k):
            xx = 178+n*7
            yy = 122-470*(levels[n//5]-3)
            d.line((xx,yy,xx+7,yy),fill=ink,width=3)
        label(22,171,'1    Change the timing of B’s load',20)
        label(889,174,'Active',15,muted)
        label(22,404,'2    Add a 100 kΩ load to A',20)
        label(356,406,'250–750 ms',16,gold)
        for (name,z,c),y in zip(rows,[211,274,337,448,511]):
            label(22,y+10,name,16,c)
            d.rectangle((178,y,877,y+51),fill='#15293a')
            if y>=448:
                d.rectangle((353,y,702,y+51),fill='#394044')
            counts = bins(z[:,0],t.us)
            duty = z[:,1].reshape(100,-1).mean(1)
            for n in range(k):
                xx = 178+n*7
                if counts[n]:
                    d.rectangle((xx,y+50-3*int(counts[n]),xx+5,y+50),fill=c)
            if k>1:
                d.line([(181+7*n,y+17-15*duty[n]) for n in range(k)],fill=c,width=2)
            label(890,y+14,str(int((counts[:k]>0).sum())),17,c)
        label(22,585,'Line above each row = B’s conducting fraction. Bars = A’s closures. Gaps = no closure.',17)
        label(22,614,'Active counts intervals with a closure since the start. Grey band marks the extra load.',16,muted)
        frames.append(im)
    save('noise',frames)


if __name__ == '__main__':
    movie()
