"""Topology controls and energy transfers by spontaneously chosen bias."""
from symmetry import *


def trial(n,tri,memory,capture=None,control=None,history=None):
    seeds=range(301,313)
    e=np.stack([.5+1e-6*(np.random.default_rng(s).random((n,n))*2-1) for s in seeds])
    b=np.zeros_like(e)
    shifts=[(1,0),(0,1)]+([(1,1)] if tri else [])
    def avg(a):
        return sum(np.roll(a,(i*k,j*k),(-2,-1)) for i,j in shifts for k in (1,-1))/(2*len(shifts))
    out=np.zeros((5,*e.shape))
    rng=[np.random.default_rng(s+40000) for s in seeds]
    for t in range(1680):
        if t==1200 and control=='translate':
            e=np.roll(e,(7,11),(-2,-1))
            b=np.roll(b,(7,11),(-2,-1))
        if (control=='once' and t==1200) or (control=='mix' and t>=1200):
            for j,g in enumerate(rng):
                ix=g.permutation(n*n)
                e[j]=e[j].ravel()[ix].reshape(n,n)
                b[j]=b[j].ravel()[ix].reshape(n,n)
        if t==1200:positive=b>0
        if memory:b=np.clip(1.6*b+(avg(e)-e),-.15,.15)
        admitted=e+1.35<=2.1+b+1e-12
        z=e+1.35*admitted
        net=.72*(avg(z)-z)
        a=z+net
        high=a>2.1+1e-12
        f=(a>=1-1e-12)&~high
        end=np.clip((a-f)*np.where(high,.30,.97),0,4)
        assert np.max(abs(net.sum((-2,-1))))<1e-8
        e=end
        if capture is not None:capture.append((b[0].copy(),f[0],net[0]))
        if t>=1200:
            if history is not None:history.append(f.mean((-2,-1)))
            out[0]+=f
            out[1]+=admitted
            out[2]+=net
            out[3]+=(b>0)==positive
            out[4]+=sum((b>0)!=np.roll(b>0,s,(-2,-1)) for s in shifts)/len(shifts)
    out/=480
    for i,seed in enumerate(seeds):
        row=[n,'triangle' if tri else 'square','memory' if memory else 'original',seed,*out[:,i].mean((1,2)),(out[2,i]<0).mean(),(out[2,i]>0).mean()]
        for mask in [positive[i],~positive[i]]:
            row+=[mask.mean()]+[a[i,mask].mean() if mask.any() else '' for a in out[:3]]
        yield row


if __name__=='__main__':
    with (root/'symmetry_geometry.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('size topology rule seed rate admitted import sign_retention opposite exporter_fraction importer_fraction positive_fraction positive_rate positive_admit positive_import other_fraction other_rate other_admit other_import'.split())
        for n,tri in [(32,False),(33,False),(32,True)]:
            for m in [False,True]:
                rows=list(trial(n,tri,m))
                out.writerows(rows)
                print(n,tri,m,np.round(np.mean([r[4:] if m else r[4:9] for r in rows],0),5),flush=True)
