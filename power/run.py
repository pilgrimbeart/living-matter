"""Finite energy sheet. Vectorise seeds only, run all conditions in order."""
import numpy as np
from pathlib import Path
import csv
root=Path(__file__).parent
N=32
hot=np.broadcast_to((np.abs(np.arange(N)-15.5)<4),(N,N))
seeds=range(1,13)
total=lambda a:a.sum(axis=(-2,-1))
roll=lambda a:[np.roll(a,k,j) for j in (-1,-2) for k in (-1,1)]


def initial():
    e=np.stack([np.random.default_rng(s).random((N,N)) for s in seeds])
    mask=np.zeros_like(e,bool)
    for m,s in zip(mask,seeds):
        m.flat[np.random.default_rng(2000+s).choice(np.flatnonzero(hot),64,replace=False)]=True
    return e,mask


def noise(s):
    f=np.zeros(121,complex)
    f[1:97]=np.exp(2j*np.pi*np.random.default_rng(1000+s).random(96))
    v=np.fft.irfft(f)
    assert abs(v.mean())<1e-12
    return .5*v*v/(v*v).mean()


def step(e,p,rule,d,linked,kind):
    linkless=kind in ('holes','detached')
    removed=d if kind=='holes' else False
    offered=np.broadcast_to(p,e.shape)
    a=np.where(removed,0.,e+offered)
    if linked:
        if linkless:
            a=a+.18*sum(np.where(d|m,0.,v-a) for v,m in zip(roll(a),roll(d)))
        else:
            a=a+.18*(sum(roll(a))-4*a)
    over=a>2.1
    fire=(a>=1)&(~over|(rule=='plain'))
    if kind!='intact':fire[d]=False
    left=a-fire
    dump=(over if rule=='bleed' else np.zeros_like(d))
    if kind in ('loads','detached'):dump=d
    lost=left*np.where(dump,.70,.03)
    spill=np.maximum(left-lost-4,0)
    end=left-lost-spill
    budget=total(e)+total(offered)-total(fire)-total(end)-total(lost)-total(spill)-total(np.where(removed,e+offered,0))
    assert np.abs(budget).max()<1e-8 and end.min()>=-1e-12 and end.max()<=4+1e-12
    return end,fire,over,total(lost),total(spill)


def checks():
    e,d=initial()
    e.fill(0)
    assert not step(e,0,'plain',d,True,'intact')[1].any()
    for rule in ('plain','cut','bleed'):
        e.fill(.4)
        for t in range(50):
            a=step(e,1.35,rule,d,False,'intact')
            b=step(e,1.35,rule,d,True,'intact')
            assert np.array_equal(a[1],b[1]) and np.allclose(a[0],b[0])
            e=a[0]


def conditions():
    for linked in [False,True]:yield 'P0','plain',linked,'intact',[.30]
    for rule in ['plain','cut','bleed']:
        for linked in [False,True]:yield 'P1',rule,linked,'intact',[.30,.80,.20,1.35,.50,'noise']
    for kind in ['intact','holes','stores','loads','detached']:
        yield 'P2','cut',True,kind,['stripe']
    for linked in [False,True]:yield 'P3','bleed',linked,'intact',['stripe']


def trial(stage,rule,linked,kind,phases,summary=None,sliding=None):
    e,d=initial()
    near=hot&~d&np.logical_or.reduce(roll(d))
    far=hot&~d&~near
    for phase in phases:
        p=np.stack([noise(s) for s in seeds]).T[:,:,None,None] if phase=='noise' else [np.where(hot,1.35,.25) if phase=='stripe' else phase]*240
        events=[]
        values=[]
        start=e.copy()
        for t,u in enumerate(p):
            if t==120:mid=e.copy()
            e,f,o,l,sp=step(e,u,rule,d,linked,kind)
            events.append(f)
            values.append([total(np.broadcast_to(u,e.shape)),l,sp])
            if summary is None:yield phase,t,e[0].copy(),f[0],o[0],d[0]
        if summary is None:continue
        raw=total(np.array(events))
        moving=np.cumsum(np.vstack([np.zeros((1,len(seeds)),int),raw]),axis=0)
        prefix=[stage,rule,int(linked),kind,phase]
        for j,s in enumerate(seeds):
            sliding.writerow(prefix+[s]+list(moving[20:,j]-moving[:-20,j]))
        for window,init in [(240,start),(120,mid)]:
            offered,loss,spill=np.sum(values[-window:],axis=0)
            counts=np.sum(events[-window:],axis=0)
            n=total(counts)
            limit=np.minimum(N*N*window,offered+total(init))
            fair=n**2/np.maximum(1,N*N*total(counts**2))
            fields=[offered,total(init),total(e),loss,spill,n,n/limit,total(counts>0)/N**2,fair,
                    total(counts*(hot&~d))/(192*window),total(counts*near)/(total(near)*window),
                    total(counts*far)/(total(far)*window),total(counts*d)/(64*window),total(counts*~hot)/(768*window)]
            for j,s in enumerate(seeds):
                summary.writerow(prefix+[s,window]+[round(v[j],8) for v in fields])


if __name__=='__main__':
    checks()
    with (root/'results.csv').open('w') as f,(root/'moving.csv').open('w') as g:
        out=csv.writer(f,lineterminator='\n')
        mv=csv.writer(g,lineterminator='\n')
        keys='stage rule linked kind phase seed'.split()
        out.writerow(keys+'window input start end loss spill switches efficiency participation fairness hot_enabled near far mask cool'.split())
        mv.writerow(keys+list(range(20,241)))
        for args in conditions():
            list(trial(*args,out,mv))
