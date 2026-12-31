"""Replace one switch by a resistor. Measure its partner and release."""
import numpy as np
from sheet import run, free, inside, neighbours, R, OFF, ON, C, x


def pair(dt,seed=17):
    a,b,v,on,_,_ = run(3,seed,.99,dt)
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape)[inside]
    mask = free[inside]
    sites = [(42,49),(43,52)]  # interior array indices
    if seed != 17:
        active = list(map(tuple,np.argwhere(((a>=2)&(b>=2))[inside])))
        if len(active)<2:
            return
        from itertools import combinations
        sites = min(combinations(active,2),key=lambda ps: np.linalg.norm(np.subtract(*ps)))
    print("sites xy", np.array(sites)[:,::-1]-49)
    n = round(.1/dt)

    def advance(u,s,target=None,duty=None):
        w = u[inside]
        log = []
        for _ in range(n):
            g = np.where(s,ON,OFF)
            if target is not None:
                g[target] = OFF+duty*(ON-OFF)
            w += (dt/C)*mask*((neighbours(u)-4*w)/R - g*w)
            fired = mask & ~s & (w>=high)
            s[:] = fired | (s & (w>.99*high))
            log.append([*(fired[p] for p in sites),*(s[p] for p in sites)])
        return np.array(log)

    duty = advance(v,on)[:,2:].mean(0)
    print('duty',duty,flush=True)
    results = []
    for i,p in enumerate(sites):
        for d in (None,0.,1.,duty[i]):
            u,s = v.copy(),on.copy()
            test = advance(u,s,None if d is None else p,d)
            release = advance(u,s)
            print(i,d,test[n//2:,1-i].sum(),release[n//2:,1-i].sum(),"partner duty",test[n//2:,3-i].mean(),flush=True)
            results.append(np.r_[test[:,1-i],release[:,1-i]])
    return np.array(results)


if __name__ == '__main__':
    pair(.0001)
    pair(.00005)
    pair(.0001,23)
    pair(.00005,23)
