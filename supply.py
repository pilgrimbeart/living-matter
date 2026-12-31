"""Supply steps from matched initial states. Build step.so as in study 3."""
import ctypes as ct
from pathlib import Path
import numpy as np
from sheet import x, free, contact, C

evolve = ct.CDLL(str(Path(__file__).with_name('step.so'))).evolve
array = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
evolve.argtypes = [ct.c_int, ct.c_double, *([array]*4), *([ct.c_int]*3), ct.c_double, array, ct.c_void_p, array, ct.c_int, ct.c_double]
evolve.restype = None
inv_c = free.astype(float)/C
pairs = {17: [(0,-7),(3,-6)], 23: [(-7,-1),(-7,1)], 100: [(3,6),(0,7)]}


class Trial:
    def __init__(self, seed, us=100, sites=None):
        self.us = us
        self.sites = [(j+50)*101+i+50 for i,j in (sites or pairs[seed])]
        self.high = np.random.default_rng(seed).uniform(.99,1.01,x.shape)
        self.initial = np.zeros((2,*x.shape))
        self.advance(self.initial,3,2000)
        self.duty = self.advance(self.initial,3,100).mean(axis=0)

    def advance(self, sheet, source, ms, fixed=-1, duty=None, tape=None, volts=None, probe=-1, extra_g=0.):
        v,s = sheet
        v[contact] = source
        n = round(ms*1000/self.us)
        log = np.empty((n,2))
        if volts is None:
            volts = np.empty_like(log)
        if volts.shape != log.shape:
            raise ValueError("two voltage channels required")
        if tape is not None:
            tape = np.ascontiguousarray(tape, dtype=float)
            if fixed not in (0,1) or tape.shape != (n,):
                raise ValueError("one conductance fraction per step and a target required")
        if fixed>=0 and duty is None:
            duty = self.duty[fixed]
        evolve(n,self.us/1e6,v,s,self.high,inv_c,*self.sites,
               self.sites[fixed] if fixed>=0 else -1, duty or 0., log,
               None if tape is None else tape.ctypes.data, volts,
               self.sites[probe] if probe>=0 else -1, extra_g)
        return log

    def test(self,mv,ms=500):
        rows = [self.advance(self.initial.copy(),mv/1000,ms,i) for i in (-1,1,0)]
        return np.column_stack((rows[0],rows[1][:,0],rows[2][:,1]))


def sustained(log,us):
    n = 100000//us
    spikes = np.diff(log,axis=0)>0
    return (spikes[-2*n:].reshape(2,n,-1).sum(axis=1)>=2).all(axis=0)


def sweep(seed,us=100,ms=500,grid=range(2880,3121,5)):
    t = Trial(seed,us)
    print(seed,us,ms,t.duty,flush=True)
    results = []
    for mv in grid:
        log = t.test(mv,ms)
        ok = sustained(log,us)
        print(mv, *ok.astype(int), *log[-100000//us:].mean(0).round(3),flush=True)
        results.append(ok)
    r = np.array(results)
    print('counts',r.sum(0),'both',r[:,:2].all(1).sum(),r[:,2:].all(1).sum(),flush=True)


if __name__ == '__main__':
    for seed in pairs:
        sweep(seed)


def fresh():
    from itertools import combinations
    for seed in range(100,200):
        t = Trial(seed,sites=[(0,-7),(3,-6)])
        sheet = t.initial.copy()
        activity = np.ones_like(free)
        for _ in range(2):
            counts = np.zeros_like(x)
            for _ in range(100):
                before = sheet[1].copy()
                t.advance(sheet,3,1)
                counts += sheet[1]>before
            activity &= counts>=2
        sites = [(int(i-50),int(j-50)) for j,i in np.argwhere(activity)]
        def distance(pair):
            return sum((a-b)**2 for a,b in zip(*pair))
        if len(sites)>=2:
            pair = min(combinations(sites,2),key=distance)
            if distance(pair)<=10:
                return seed,pair
