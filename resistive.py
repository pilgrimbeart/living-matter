"""Resistive supply plate. Eliminate the upper voltages by solving KCL at each step."""
import numpy as np
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import factorized
from sheet import free, contact, x, r2, R, C, OFF, ON
from plate import patch, distance

line = diags([-1.,2.,-1.],[-1,0,1],shape=(101,101))
grid = kronsum(line,line,format='csr')
idx = free.ravel()
L = grid[idx][:,idx] + diags((grid @ contact.ravel().astype(float))[idx])
rim = L @ np.ones(free.sum())
G = 1e-5
regions = [distance[free]<=5] + [(distance[free]>a)&(distance[free]<=a+5)
                                for a in range(5,35,5)]


def simulate(rp,seed=17,us=50,probe=True,source=6.2,ms=500,freeze=False):
    dt = us*1e-6
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape)[free] if seed else np.ones(free.sum())
    v = np.zeros_like(high)
    on = np.zeros_like(high,bool)
    if rp:
        solve = factorized((L/rp + diags(np.full(len(v),G))).tocsc())
    fixed = None
    ledger = np.zeros(7)
    for frame in range(ms//5):
        hits = np.zeros_like(v,dtype=np.uint16)
        load = patch[free]/20000 if probe and 40<=frame<44 else 0.
        for k in range(5000//us):
            # Solve directly for source minus voltage to avoid subtractive cancellation.
            if fixed is not None:
                sag = fixed
            elif rp:
                sag = solve(G*(source-v))
            else:
                sag = np.zeros_like(v)
            if frame==40 and freeze and fixed is None:
                fixed = sag.copy()
            upper = source-sag
            feed = G*(upper-v)
            g = np.where(on,ON,OFF)+load
            out = (L@v)/R
            dv = (dt/C)*(feed-out-g*v)
            if fixed is not None or not rp:
                pin = np.sum(upper*feed)
                plate = 0.
            else:
                pin = source*np.sum(rim*sag)/rp
                plate = np.sum(sag*(L@sag))/rp
            ledger += dt*np.array([pin,plate,np.sum(feed*(upper-v)),np.sum(v*out),
                                   np.sum(g*v*v),C/2/dt*np.sum(dv*dv),np.sum(load*v*v)])
            v += dv
            fired = ~on & (v>=high)
            on = fired | (on & (v>.99*high))
            hits += fired
        yield hits,on.copy(),sag.copy()
    stored = C/2*np.sum(v*v)
    residual = ledger[0]-ledger[1:5].sum()-stored
    print('J',rp,seed,us,probe,freeze,*ledger.round(9),stored,'relative',residual/ledger[0],flush=True)
    assert abs(residual+ledger[5])<1e-8


def record(rp,seed=17,us=50,probe=True,freeze=False):
    return tuple(map(np.array,zip(*simulate(rp,seed,us,probe,freeze=freeze))))


def compare(rp,seed=17,us=50,cache=False):
    base = record(rp,seed,us,False)
    pulse = record(rp,seed,us)
    assert all(np.array_equal(a[:40],b[:40]) for a,b in zip(base,pulse))
    if cache:
        np.savez('/tmp/rp%d.npz'%rp,h=pulse[0],s=pulse[1],d=pulse[2],b=base[0],z=base[2])
    h,s,d = pulse
    print('ohm',rp,'sag',d[39].max(),'active before/late',
          *(int((h[k]>=2).sum()) for k in (39,43,44,55,99)),flush=True)
    print('excess closure counts by distance')
    for start,end in [(40,44),(44,46),(46,50),(50,60),(60,100)]:
        diff = h[start:end].astype(int)-base[0][start:end]
        print(start,end,[int(diff[:,q].sum()) for q in regions],
              'max delta mV',abs(d[start:end]-base[2][start:end]).max()*1000,flush=True)
    return base,pulse


if __name__ == '__main__':
    for rp in (0,5,10,100):
        compare(rp,cache=True)
