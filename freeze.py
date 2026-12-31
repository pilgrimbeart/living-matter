"""Branch at 2 s and leave one switch mobile. Passive voltages still evolve."""
import numpy as np
from sheet import run, free, inside, neighbours, R, OFF, ON, C, x, y


def compare(seed, dt):
    a,b,v,on,_,_ = run(3,seed,.99,dt)
    sites = np.argwhere(((a>=2)&(b>=2))[inside])
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape)[inside]
    mask = free[inside]
    traces = []
    for target in [None, *sites]:
        live = mask.copy()
        if target is not None:
            live[:] = False
            live[tuple(target)] = True
        u = v.copy()
        s = on.copy()
        w = u[inside]
        log = []
        for _ in range(round(.1/dt)):
            w += (dt/C)*mask*((neighbours(u)-4*w)/R - np.where(s,ON,OFF)*w)
            fired = live & ~s & (w>=high)
            s = fired | (s & (~live | (w>.99*high)))
            log.append(fired[tuple(sites.T)])
        traces.append(log)
    intact = np.array(traces[0])
    alone = np.stack([np.array(t)[:,i] for i,t in enumerate(traces[1:])],axis=1)
    print('x y intact alone (last 50 ms)',np.c_[sites[:,::-1]-49,
          intact[len(intact)//2:].sum(0),alone[len(alone)//2:].sum(0)],flush=True)
    return sites[:,::-1]-49, intact, alone


if __name__ == '__main__':
    for seed,dt in [(17,.0001),(42,.0001),(17,.00005)]:
        compare(seed,dt)
