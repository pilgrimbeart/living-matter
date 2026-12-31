"""Registered measurements. Raw flags drive replication, not discovery claims."""
from functools import lru_cache
import numpy as np
from experiment import run,axes


def cyclic(x):
    spans=np.ptp(x.reshape(4,50,*x.shape[1:]),axis=1)
    return (spans>.24).sum(0)>=3


def metrics(x,c):
    early=cyclic(x[:200]).mean()
    late=cyclic(x[600:800]).mean()
    m=x[600:800].mean(0)
    persistence=x[1050:1200].mean(0).std()
    delta=np.abs(x[600:700]-x[700:800]).mean()
    w=[m.std(),np.sqrt(m.var(axis=0).mean()),delta,m.std(),persistence,persistence,
       np.abs(x[680:700].mean(0)-x[700:720].mean(0)).mean(),late-early,m.std(),m.std()][c]
    centre=x.shape[1]//2
    p=slice(centre-3,centre+3)
    dark=[cyclic(x[t:t+200,p,p]) for t in (1200,1600)]
    core=np.mean([v[2:4,2:4].mean() for v in dark])
    return dict(raw=w,spread=m.std(),cycle_change=delta,history=persistence,early=early,late=late,
                first=dark[0].mean(),second=dark[1].mean(),core=core,
                recovery=cyclic(x[1800:,p,p]).mean(),patch=np.mean(dark))


@lru_cache(1024)
def isolated(a,b,c,seed,sub,n):
    return metrics(run(a,b,c,0,seed,sub,n),c)


def assess(i,seed=17,sub=1,n=20,mode=1):
    a,b,c=axes(i)
    x=run(a,b,c,mode,seed,sub,n)
    m=metrics(x,c)
    iso=isolated(a if a in (3,4,7) else 0,b,c,seed,sub,n)
    w=m['raw']-iso['raw']
    r=m['patch']-iso['patch']
    core=m['core']-iso['core']
    other={}
    acflag=False
    if c==8:
        for code,key in [(0,'dc'),(9,'narrow')]:
            other[key]=metrics(run(a,b,code,mode,seed,sub,n),code)['patch']
            other[key+'_iso']=isolated(a,b,code,seed,sub,n)['patch']
        acflag=m['patch']>max(other['dc'],other['narrow'])+.25
    surprise=2 if w>.24 or (w>.12 and r>.25) else int(w>.12 or r>.25 or acflag)
    relevance=3 if r>.5 and core>.25 else 2 if r>.25 else int(r>.05)
    out=dict(id=f'{i:03}',seed=seed,sub=sub,n=n,mode=mode,S=surprise,L=relevance,W=w,R=r,
             core_gain=core,AC=int(acflag),isolated=iso['patch'],**m,**other)
    return {k:round(float(v),6) if isinstance(v,(float,np.floating)) else v for k,v in out.items()},x
