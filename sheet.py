"""Resistive disc. Times in seconds, voltages in V, energies in J."""
import numpy as np
from cell import C, R, OFF, ON

y, x = np.mgrid[-50:51, -50:51]
r2 = x*x + y*y
contact = r2 <= 4
free = (r2 < 50**2) & ~contact
inside = np.s_[1:-1, 1:-1]


def neighbours(v):
    return ((v[:-2,1:-1]+v[2:,1:-1]) + (v[1:-1,:-2]+v[1:-1,2:]))


def run(source, seed=0, low=.9, dt=.0002, duration=2., frame=None):
    v = np.zeros(x.shape)
    v[contact] = source
    u = v[inside]
    mask = free[inside]
    boundary = neighbours(contact.astype(float))*mask
    scale = np.random.default_rng(seed).uniform(.99,1.01,x.shape) if seed else np.ones(x.shape)
    high = np.where(mask, scale[inside], np.inf)
    lower = high*low
    on = np.zeros_like(u, bool)
    events = np.zeros_like(v,int)
    counts = []
    supplied = links = switches = 0.
    n = round(duration/dt)
    mean = np.zeros_like(u)
    for k in range(1,n+1):
        conductance = np.where(on, ON, OFF)*mask
        drop = 4*u-neighbours(v)
        if k > 3*n//4:
            mean += (4*u-drop)/(4*(n-3*n//4))
        power = source*np.sum(boundary*(source-u))/R
        supplied += power*dt
        # Sum V_i * outward link current at both ends = (Vi-Vj)^2/R.
        links += (power + np.sum((u*mask)*drop)/R)*dt
        switches += np.sum(conductance*u*u)*dt
        u -= (dt/C)*(drop*(mask/R) + conductance*u)
        fired = (u >= high) & ~on
        on = fired | (on & (u > lower))
        events[inside] += fired
        if frame:
            frame(k, dt, v, fired, on, power)
        if k in (n//2, 3*n//4, n):
            counts.append(events.copy())
    stored = C*np.sum((v*free)**2)/2
    residual = (supplied-links-switches-stored)/supplied
    a,b = np.diff(counts,axis=0)
    active = (a>=2)&(b>=2)
    print(source, seed, low, dt, 'ever/on', (events>0).sum(), on.sum(),
          'late', a.sum(), b.sum(), 'repeat',active.sum(), 'radius',
          np.sqrt([r2[active].min(),r2[active].max()]).round(2) if active.any() else '-',
          'asym', (b!=b.T).sum(), 'J', *[f'{z:.6g}' for z in
          (supplied, links, switches, stored)], 'rel', f'{residual:.3g}', flush=True)
    if active.any():
        cycles = (mean > high*(1+R*OFF/4)) & (mean < lower*(1+R*ON/4))
        print("fixed feed cycles", cycles.sum(), "repeat outside", (active[inside] & ~cycles).sum(),flush=True)
    return a,b,v,on,events,residual


if __name__ == '__main__':
    for s in (1.5, 3, 6):
        for seed in (0, 17):
            run(s,seed)
    run(3,17,dt=.0001)
