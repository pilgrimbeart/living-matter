"""Generate stimuli, call the deterministic integrator, retain sampled observations."""
import ctypes as ct
from functools import lru_cache
from pathlib import Path
import numpy as np

root=Path(__file__).parent
sim=ct.CDLL(str(root/'model.so')).simulate
arr=np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
sim.argtypes=[ct.c_int]*5+[arr,arr,np.ctypeslib.ndpointer(np.float32,flags='C_CONTIGUOUS')]
sim.restype=ct.c_int


def axes(i):
    if i<=512:return (i-1)//64,(i-1)//8%8,(i-1)%8
    return (i-513)//8,(i-513)%8,8


def ac(n,rate,low,high,rng):
    freq=np.fft.rfftfreq(n,1/rate)
    keep=(freq>=low-1e-10)&(freq<=high+1e-10)
    coef=np.zeros(len(freq),complex)
    coef[keep]=np.exp(2j*np.pi*rng.random(keep.sum()))
    v=np.fft.irfft(coef,n=n)
    v-=v.mean()
    return v/np.sqrt(np.mean(v*v))


@lru_cache(12)
def stimulus(c,seed,n):
    t=np.arange(2000)[:,None,None]/10
    y,x=np.mgrid[:n,:n]
    u=np.full((2000,n,n),.52)
    r=np.random.default_rng(seed+10000)
    if c==1:u[:800]=.12+.8*x/(n-1)
    if c==2:u[:800]=.52+.36*np.sin(2*np.pi*t[:800]/10)
    if c==3:u[:800]=np.repeat(r.uniform(.12,.92,40),20)[:,None,None]
    if c==4:u[:800]=np.where((x-np.floor(t[:800]))%n<3,.92,.18)
    if c in (5,6):
        u[:800]=.18
        if c==5:
            for loc,period in [(n//4,8),(3*n//4,13)]:
                spot=((x-loc)**2+(y-n//2)**2<=4)
                u[:800][(t[:800]%period<2)&spot]=.95
        else:u[:700:1]=np.where(t[:700]%10<2,.92,.18)
    if c==7:u[:800]=.92-.8*t[:800]/80
    if c in (8,9):
        for start,end in [(0,1200),(1200,1400),(1400,1600),(1600,1800),(1800,2000)]:
            v=ac(end-start,10,.05,4 if c==8 else .2,r)
            assert abs(v.mean())<1e-12 and abs(np.mean(v*v)-1)<1e-12
            u[start:end]=.52*v[:,None,None]**2
    for start in [1200,1600]:
        u[start:start+200,n//2-3:n//2+3,n//2-3:n//2+3]=0
    return u


def run(a,b,c,mode=1,seed=17,sub=1,n=20):
    rng=np.random.default_rng(seed)
    init=np.stack([rng.uniform(.05,.95,(n,n)),rng.uniform(0,.1,(n,n))])
    trace=np.empty((2000,n,n),np.float32)
    if sim(n,a,b,mode,sub,init,stimulus(c,seed,n),trace):
        raise ArithmeticError((a,b,c,seed,sub))
    return trace
