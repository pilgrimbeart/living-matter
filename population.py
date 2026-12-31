"""Full disc observations with no changes to the switching law."""
import csv
import numpy as np
from sheet import free, contact, r2, x
from supply import evolve,inv_c

# Central voltage levels at 1 ms resolution after two seconds at the first level.
def stimuli(noise=501):
    ramp = np.linspace(1.5,9,1001)
    slow = np.linspace(5.7,7.2,1001)
    return {
        'hold':np.r_[slow[1:501],np.full(500,6.45),slow[501:],slow[-2:499:-1],np.full(500,6.45),slow[499::-1]],
        'sweep':np.r_[np.full(200,1.5),ramp[1:],np.full(200,9.),ramp[-2::-1],np.full(200,1.5)],
        'steps':np.repeat([3.,9.,3.,0.,3.],[300,500,500,300,800]),
        'jumps':np.repeat(np.random.default_rng(noise).uniform(1.5,9,30),80)
    }


def observe(levels,seed=17,us=100):
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape) if seed else np.ones(x.shape)
    state = np.zeros((2,*x.shape))
    v,s = state
    v[contact] = levels[0]
    steps = 2000000//us
    # The simulation kernel also records two optional probes. Ignore them here.
    args = (us/1e6,v,s,high,inv_c,43*101+50,57*101+50,-1,0.)
    evolve(steps,*args,np.empty((steps,2)),None,np.empty((steps,2)),-1,0.)
    counts = np.zeros_like(x,dtype=np.uint16)
    buf,volts = np.empty((2,1,2))
    for k,source in enumerate(levels):
        v[contact] = source
        for _ in range(1000//us):
            before = s.copy()
            evolve(1,*args,buf,None,volts,-1,0.)
            counts += s>before
        if (k+1)%20==0:
            yield v.copy(),s.astype(bool),counts.copy()
            counts.fill(0)


def study(name,levels,seed=17,us=100,noise=501):
    frames = list(observe(levels,seed,us))
    v,on,hits = map(np.array,zip(*frames))
    active = hits>=2
    n = active.sum((1,2))
    radius = np.sqrt(r2)
    print(name,seed,us,noise,'sites',active.any(0).sum(),'ever single or more',
          hits.any(0).sum(),'always',active.all(0).sum(),'repeaters',n.min(),n.max(),
          'empty',np.where(n==0)[0],'range',radius[active.any(0)].min(),radius[active.any(0)].max(),flush=True)
    for k in range(len(n)):
        radii = radius[active[k]]
        yield [name,seed,us,noise,(k+1)*20,round(levels[20*k+19],5),on[k].sum(),
               (hits[k]==1).sum(),n[k],hits[k].sum(),round(radii.mean(),3) if n[k] else '',
               (active[k]&~active[k-1]).sum() if k else '']


def run():
    with open('studies/population.csv','w') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('stimulus seed us noise end_ms end_V on single repeat closures radius new_since_previous'.split())
        for seed,us,noise in [(17,100,501),(23,100,501),(0,100,501),(17,50,501),(17,100,502)]:
            for name,levels in stimuli(noise).items():
                if noise!=501 and name!='jumps':
                    continue
                writer.writerows(study(name,levels,seed,us,noise))


if __name__ == '__main__':
    run()
