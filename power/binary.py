"""Interventions on control copies only."""
from gates import *


def trial(n,start,mode):
    seeds=range(1,13) if n==32 else range(101,113)
    rng=[np.random.default_rng(s+2000) for s in seeds]
    e=np.stack([np.random.default_rng(s).random((n,n)) for s in seeds])
    if start=='tiny':e=.5+.002*(e-.5)
    if start=='flat':e.fill(.5)
    link='isolated' if mode=='isolated' else 'standard'
    h=np.zeros((2,*e.shape))
    denied=np.zeros_like(e)
    flips=np.zeros(len(e))
    for t in range(720):
        if mode=='translate' and t==240:e=np.roll(e,(7,11),axes)
        if (mode=='once' and t==240) or (mode=='mix' and t>=240):
            for gen,v in zip(rng,e):gen.shuffle(v.reshape(-1))
        e,f,l,r,_=gate_step(e,1.35,'binary',link)
        if t>=240:
            h[(t-240)//240]+=f
            denied+=r
            if t>240:flips+=mean(r!=last)
            last=r
    if mode=='translate':
        h=np.roll(h,(-7,-11),axes)
        e=np.roll(e,(-7,-11),axes)
    a,b=h/240
    rate=(a+b)/2
    if mode=='translate':denied=np.roll(denied,(-7,-11),axes)
    roles=(sd(a)>=.08)&(sd(b)>=.08)&(corr(a,b)>=.7)&(corr(rate,denied)<=-.7)
    return [[n,start,mode,s,rate[j].mean(),rate[j].std(),int(roles[j]),flips[j]/479] for j,s in enumerate(seeds)],(h,e)


if __name__=='__main__':
    with (root/'binary.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('size start mode seed rate sd roles gate_change_at_location'.split())
        for n,start in [(32,'wide'),(64,'wide'),(64,'tiny'),(32,'flat')]:
            for mode in ['isolated','live','translate','once','mix']:
                rows,states=trial(n,start,mode)
                if mode=='live':ref=states
                if mode=='translate':assert all(np.array_equal(a,b) for a,b in zip(ref,states))
                out.writerows(rows)
                print(n,start,mode,np.round(np.mean([r[4:] for r in rows],0),5),flush=True)
