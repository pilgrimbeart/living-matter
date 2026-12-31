"""Case 238 matched interventions. Run from search/ after building rimlib.so."""
import csv
import ctypes as ct
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
step=ct.CDLL(str(root/'rimlib.so')).advance
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
step.argtypes=[arr,arr,arr,ct.c_int,ct.c_int,ct.c_double,ct.c_int]
step.restype=None
y,x=np.mgrid[-10:10,-10:10]
r=np.maximum(abs(y),abs(x))
inside=r<3
levels=[.68,.72,.76,.80,.84,.88,.92,.96,1.,.52,'outside']
names=['rim','gap']+[f'scatter{i}' for i in range(20)]+['blank']


def advance(s,u,duration,dt,mode=0,peak=None):
    if peak is None:peak=s[:,0].copy(order='C')
    power=np.ascontiguousarray(np.broadcast_to(u,s[:,0].shape),dtype=float)
    step(s,power,peak,len(s),round(duration/dt),dt,mode)
    assert np.isfinite(s).all()
    return peak


def swap(s,src,dst):
    v=s[:2].reshape(2,-1)
    v[:,src],v[:,dst]=v[:,dst],v[:,src]


def prepare(dt):
    rng=np.random.default_rng(17)
    init=np.stack([rng.uniform(.05,.95,r.shape),rng.uniform(0,.1,r.shape),np.zeros(r.shape)])
    s=np.stack([init,init])
    advance(s,.18,78,dt)
    advance(s,np.where(np.stack([r<=3,r<0]),.95,.18),2,dt)
    advance(s,.52,70,dt)
    assert np.array_equal(s[0,0]>.5,r==3)
    a=np.stack([s[0]]*22+[s[1]])
    swap(a[1],np.flatnonzero((y==-3)&(abs(x)<=1)),np.flatnonzero((y==-4)&(abs(x)<=1)))
    for i in range(20):
        swap(a[i+2],np.flatnonzero(r==3),np.random.default_rng(i).choice(np.flatnonzero(r>3),24,replace=False))
    assert np.allclose(a[:-1].sum((2,3)),a[0].sum((1,2)),atol=1e-10,rtol=0)
    assert (a[:-1,:,inside]==a[0][:,inside]).all()
    return a


def trials(a,dt,condition):
    mode={'flat':1,'frozen':2}.get(condition,0)
    s=np.tile(a,(len(levels),1,1,1))
    if mode==1:s[:,2]=s[:,2].mean((1,2),keepdims=True)
    before=s.copy()
    u=np.repeat(np.stack([np.where(r>3,1.,.52) if v=='outside' else np.full(r.shape,v) for v in levels]),len(a),0)
    peaks=advance(s,u,2,dt,mode)
    advance(s,.52,30,dt,mode,peaks)
    for i,(p,b,end) in enumerate(zip(peaks,before,s)):
        yield [dt,condition,levels[i//len(a)],names[i%len(a)],(b[0]>.5).sum(),b[0].sum(),b[2].sum(),
               b[2,inside].mean(),(p[inside]>.5).mean(),int(p[10,10]>.5),p[inside].mean(),
               (end[0,inside]>.5).sum(),(end[0]>.5).sum()]


if __name__=='__main__':
    with (root/'rim.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('dt condition power arm high_before x_total z_total z_inside fraction centre mean_peak final_inside final_all'.split())
        for dt in [.1,.05]:
            a=prepare(dt)
            out.writerows(trials(a,dt,'immediate'))
            advance(a,.52,20,dt)
            for c in ['live','flat','frozen']:
                out.writerows(trials(a,dt,c))
