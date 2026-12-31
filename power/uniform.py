"""Uniform driving, one local law everywhere. Seed is the batch dimension."""
import csv
from pathlib import Path
import numpy as np

root=Path(__file__).parent
drives=['steady','alternating','broadband']
links=['isolated','weak','standard','contrast']
rules=[50,70,90]
axes=(-2,-1)
def mean(a):return a.mean(axis=axes)
def sd(a):return a.std(axis=axes)
def corr(a,b):
    v=sd(a)*sd(b)
    return np.divide(mean((a-mean(a)[:,None,None])*(b-mean(b)[:,None,None])),v,
                     out=np.zeros_like(v),where=v>1e-14)


def setup(drive,n,seeds):
    e=np.stack([np.random.default_rng(s).random((n,n)) for s in seeds])
    if n==64:e=.5+.002*(e-.5)
    p=np.full((720,len(seeds),1,1),1.35)
    if drive=='alternating':p[:,...]=np.tile(np.repeat([.6,2.1],30),12)[:,None,None,None]
    if drive=='broadband':
        for j,s in enumerate(seeds):
            bins=np.zeros(361,complex)
            bins[1:289]=np.exp(2j*np.pi*np.random.default_rng(s+1000).random(288))
            v=np.fft.irfft(bins)
            assert abs(v.mean())<1e-12
            p[:,j,0,0]=1.35*v*v/(v*v).mean()
    assert np.allclose(p.mean(0),1.35)
    return e,p


def step(e,p,rule,link):
    a=e+p
    if link=='contrast':
        net=np.zeros_like(e)
        for ax in axes:
            diff=np.roll(a,1,ax)-a
            flux=.18*np.minimum(1,abs(diff))*diff
            net+=flux-np.roll(flux,-1,ax)
    elif link=='isolated':net=np.zeros_like(e)
    else:
        d=.06 if link=='weak' else .18
        net=d*(sum(np.roll(a,k,ax) for ax in axes for k in (-1,1))-4*a)
    a=a+net
    overload=(a>2.1)&(rule!=0)
    fire=(a>=1)&~overload
    left=a-fire
    loss=left*np.where(overload,rule/100,.03)
    loss+=np.maximum(0,left-loss-4)
    end=left-loss
    assert end.min()>=-1e-12 and end.max()<=4+1e-12
    assert abs(net.sum(axes)).max()<1e-8 and abs((e+p-fire-loss-end).sum(axes)).max()<1e-8
    return end,fire,loss,net


def run(drive,rule,link,mode='live',n=32,seeds=range(1,13),capture=None):
    e,p=setup(drive,n,seeds)
    rng=[np.random.default_rng(2000+s) for s in seeds]
    halves=np.zeros((2,*e.shape))
    heat=np.zeros_like(e)
    imports=np.zeros_like(e)
    first=np.zeros(len(e))
    for t,u in enumerate(p):
        if t==240:start=mean(e)
        if mode=='translate' and t==240:e=np.roll(e,(7,11),axes)
        if (mode=='once' and t==240) or (mode=='mix' and t>=240):
            for gen,v in zip(rng,e):gen.shuffle(v.reshape(-1))
        e,f,l,net=step(e,u,rule,link)
        if capture is not None:capture.append((f[0],l[0],net[0]))
        if t<240:continue
        halves[(t-240)//240]+=f
        heat+=l
        imports+=net
        if t<270:first+=mean(f)
    if mode=='translate':
        halves=np.roll(halves,(-7,-11),axes)
        heat=np.roll(heat,(-7,-11),axes)
        imports=np.roll(imports,(-7,-11),axes)
        e=np.roll(e,(-7,-11),axes)
    a,b=halves/240
    rate=(a+b)/2
    heat/=480
    imports/=480
    def quartile(q,sign):
        mask=sign*rate>=sign*np.quantile(rate,q,axis=axes,keepdims=True)
        return mean(mask*imports)/mean(mask)
    persistent=(sd(a)>=.08)&(sd(b)>=.08)&(corr(a,b)>=.7)&(corr(rate,heat)<=-.7)
    fairness=mean(rate)**2/np.maximum(mean(rate**2),1e-14)
    out=[mean(rate),first/30,mean(rate>0),fairness,sd(a),sd(b),corr(a,b),corr(rate,heat),
         quartile(.25,-1),quartile(.75,1),persistent.astype(int),mean(heat),start,mean(e),p[240:,:,0,0].mean(0)]
    rows=[[n,drive,rule,link,mode,s]+[round(v[j],9) for v in out] for j,s in enumerate(seeds)]
    return rows,(halves,heat,imports,e)


fields='size challenge loss link mode seed rate first30 participation fairness sd1 sd2 persistence dissipation_corr low_import high_import roles dissipated start end input'.split()


def scan():
    with (root/'uniform.csv').open('w',buffering=1) as fh:
        writer=csv.writer(fh,lineterminator='\n')
        writer.writerow(fields)
        for drive in drives:
            for rule in rules+[0]:
                for link in links if rule else links[:1]:
                    rows,_=run(drive,rule,link)
                    writer.writerows(rows)
                    print(drive,rule,link,round(np.mean([r[6] for r in rows]),4),sum(r[16] for r in rows),flush=True)


if __name__=='__main__':scan()
