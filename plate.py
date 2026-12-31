"""One ideal supply plate, identical feed resistors, grounded rim and insulated centre."""
import numpy as np
import csv
from sheet import x,y,contact,free,inside,neighbours,C,R,ON,OFF

distance = np.hypot(x-22,y)
patch = distance<=5
feed = free.astype(float)/1e5
edges = 4-neighbours(contact.astype(float))
mask = free[inside]


def run(source,seed=17,us=50,links=True,shade=True,audit=False,moving=False,fine=False):
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape) if seed else np.ones(x.shape)
    high = np.where(mask,high[inside],np.inf)
    v = np.zeros(x.shape)
    u = v[inside]
    on = np.zeros_like(u,bool)
    dt = us/1e6
    link = (1/R if links else 0)*mask
    fed = feed[inside]
    dark = fed*(~patch[inside])
    heats = np.zeros(5)
    transfer = np.zeros(4)
    p = patch[inside]
    for frame in range(18 if fine else (138 if moving else 120)):
        supply = dark if shade and 20<=frame<90 else fed
        if moving:
            supply = fed*(~shadow(frame)[inside])
        if audit and frame==70:
            initial = C/2*(v[patch]**2).sum()
        hits = np.zeros(x.shape,np.uint16)
        for k in range(10000//us):
            g = np.where(on,ON,OFF)
            incoming = (source-u)*supply
            outward = (edges*u-neighbours(v))*link
            dv = (dt/C)*(incoming-outward-g*u)
            if audit:
                if 70<=frame<90:
                    transfer += [-dt*(outward[p]*u[p]).sum(),dt*(g[p]*u[p]**2).sum(),
                                 dt*(incoming[p]*u[p]).sum(),C/2*(dv[p]**2).sum()]
                heats += [dt*source*incoming.sum(),dt*((source-u)*incoming).sum(),
                          dt*(outward*u).sum(),dt*(g*u*u).sum(),C/2*(dv*dv).sum()]
            u += dv
            fired = ~on & (u>=high)
            hits[inside] += fired
            on = fired | (on & (u>.99*high))
            if fine and frame>=16 and (k+1)%(100//us)==0:
                yield v.copy(),np.pad(on,1),hits.copy()
                hits.fill(0)
        if audit and frame==89:
            change = C/2*(v[patch]**2).sum()-initial
            net,sw,local,err = transfer
            assert abs(net+local-sw-change+err)<1e-11
            print('patch µJ: net via links, switch heat, feed, Euler, delta stored',
                  *(transfer*1e6),change*1e6,flush=True)
        if not fine:
            yield v.copy(),np.pad(on,1),hits
    if audit:
        supplied,lead,mesh,sw,corr = heats
        stored = C/2*(v*v).sum()
        residual = supplied-lead-mesh-sw-stored
        print('energy',*heats,stored,residual/supplied,flush=True)
        assert abs(residual+corr)<1e-10



def shadow(frame):
    if 20<=frame<118:
        return (x-((frame-20)//2-24))**2+(y-15)**2<=25
    return np.zeros_like(free)


def active(h,end):
    return (h[end-10:end].sum(0)>=2)&(h[end-20:end-10].sum(0)>=2)


def controls():
    with open('studies/plate.csv','w',buffering=1) as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('V seed us links cut end_ms repeat_all repeat_patch on_patch closures_patch'.split())
        for src in (6.2,3):
            for seed,us,link,cut in [(17,50,1,1),(17,50,0,1),(17,50,1,0),
                                     (23,50,1,1),(0,50,1,1),(17,25,1,1)]:
                print(src,seed,us,link,cut,flush=True)
                frames = run(src,seed,us,link,cut,audit=seed==17 and link and cut)
                v,s,h = map(np.array,zip(*frames))
                for end in (20,90,120):
                    a = active(h,end)
                    out.writerow([src,seed,us,link,cut,end*10,a.sum(),a[patch].sum(),
                                  s[end-1,patch].sum(),h[end-20:end,patch].sum()])



def track(seed):
    _,_,h = map(np.array,zip(*run(6.2,seed=seed,moving=True)))
    moving_mask = np.array([shadow(k) for k in range(len(h))])
    following = (h>=2)&moving_mask
    counts = following.sum((1,2))[20:118]
    print(seed,'frames with repeats',np.count_nonzero(counts),'sites',
          following.any(0).sum(),'range',counts.min(),counts.max(),
          'closures at start after departure',h[60:90,shadow(20)].sum(),
          'closures in last patch over final 100 ms',h[-10:,shadow(117)].sum())


if __name__ == '__main__':
    controls()
    for seed in (17,23):
        track(seed)
