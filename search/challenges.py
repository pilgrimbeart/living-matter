"""Exploratory controls. See CHALLENGES.md for their predictions."""
import csv
from experiment import root,axes,run,stimulus,np,sim
from critic import cyclic,assess
from functools import lru_cache


def thermal(i,condition,seed=17,sub=1):
    a,b,c=axes(i)
    n=40 if condition=='larger' else 20
    mode={'isolated':0,'cut':3,'erase-one':4,'erase-all':5}.get(condition,1)
    rng=np.random.default_rng(seed)
    init=np.stack([rng.uniform(.05,.95,(n,n)),rng.uniform(0,.1,(n,n))])
    if condition=='uniform':
        init[0]=.5
        init[1]=.05
    u=stimulus(c,seed,n).copy()
    u[800:]=.52
    if condition=='omit-last':u[780:800]=.18
    if condition=="last-only":u[:780]=.18
    if condition.startswith("rotate"):
        u[:800]=np.rot90(u[:800],int(condition[-1]),axes=(1,2)).copy()
    result=np.empty_like(u,dtype=np.float32)
    assert sim(n,a,b,mode,sub,init,u,result)==0
    return result


def memory():
    with (root/'thermal.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('id seed sub condition high80 high120 high200 retained new column_sd120'.split())
        for i in [210,238]:
            for seed,sub in [(17,1),(23,1),(71,1),(17,2)]:
                for cond in ['live','isolated','uniform','larger','cut','erase-one','erase-all']+(['omit-last','last-only','rotate1','rotate2','rotate3'] if i==238 else []):
                    z=thermal(i,cond,seed,sub)
                    h=z[[799,1199,1999]]>.5
                    out.writerow([i,seed,sub,cond,*h.sum((1,2)),(h[1]&h[2]).sum(),(~h[1]&h[2]).sum(),
                                  round(float(z[1199].std(axis=0).mean()),6)])


def interrupt(a,b,c,mode,kind,seed=17,sub=1):
    n=20
    rng=np.random.default_rng(seed)
    init=np.stack([rng.uniform(.05,.95,(n,n)),rng.uniform(0,.1,(n,n))])
    p=slice(9,11) if kind=='small' else slice(7,13)
    u=stimulus(c,seed,n).copy()
    for lo in (1200,1600):
        window=u[lo:lo+200]
        # Column zero never lies in the interruption and has the common waveform.
        window[:]=window[:,0,0].copy()[:,None,None]
        window[:,p,p]*=.5 if kind=='partial' else 0
    z=np.empty_like(u,dtype=np.float32)
    assert sim(n,a,b,mode,sub,init,u,z)==0
    score=np.mean([cyclic(z[t:t+200,p,p]).mean() for t in (1200,1600)])
    return score,z


@lru_cache(None)
def isolated(a,b,c,kind):
    return interrupt(a,b,c,0,kind)[0]


def scale():
    with (root/'scale.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('id kind live isolated gain'.split())
        for i in range(1,577):
            a,b,c=axes(i)
            for kind in ['partial','small']:
                live=interrupt(a,b,c,1,kind)[0]
                iso=isolated(a if a in (3,4,7) else 0,b,c,kind)
                out.writerow([f'{i:03}',kind,round(live,6),round(iso,6),round(live-iso,6)])


if __name__=='__main__':
    memory()
    scale()
