"""Geometry and transplantation tests, separate from the registered score."""
from rim import prepare, advance, swap, r, x, y, inside, root, np, csv

arms=['rim','side','corner','erased','heat only','cold rim','blank']
powers=np.arange(680,761,5)/1000


def setup(dt):
    a=prepare(dt)
    b=a[[0,0,0,0,-1,0,-1]]
    side=(y==-3)&(abs(x)<=1)
    corner=(r==3)&(x<=-2)&(y<=-2)
    for i,m,d in [(1,side,(-3,0)),(2,corner,(-3,-3))]:
        assert m.sum()==3
        swap(b[i],np.flatnonzero(m),np.flatnonzero(np.roll(m,d,(0,1))))
    advance(b,.52,20,dt)
    b[3,0,r==3]=0
    b[3,1,r==3]=1
    b[4,2]=b[0,2]
    b[5,2]=b[-1,2]
    return b


if __name__=='__main__':
    with (root/'rim_extra.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('dt power arm recruited mask final_inside final_rim'.split())
        for dt in [.1,.05]:
            s=setup(dt)
            for u in powers:
                b=s.copy()
                p=advance(b,u,2,dt)
                advance(b,.52,30,dt,peak=p)
                for name,peak,end in zip(arms,p,b[:,0]):
                    m=peak[inside]>.5
                    out.writerow([dt,u,name,m.sum(),''.join(map(str,m.astype(int))),
                                  (end[inside]>.5).sum(),(end[r==3]>.5).sum()])
