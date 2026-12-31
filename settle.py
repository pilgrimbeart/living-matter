"""Look for continuing closures and check the candidate equilibrium at 6.45 V."""
import numpy as np
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import spsolve
from sheet import R, ON, OFF, x, free, contact
from population import observe


def equilibrium(on,seed):
    high = np.random.default_rng(seed).uniform(.99,1.01,x.shape) if seed else np.ones(x.shape)
    line = diags([-1.,2.,-1.],[-1,0,1],shape=(101,101))
    matrix = kronsum(line,line,format='csr')/R
    g = np.where(on[free],ON,OFF)
    current = -(matrix @ (6.45*contact).ravel())[free.ravel()]
    v = spsolve(matrix[free.ravel()][:,free.ravel()] + diags(g),current)
    margins = np.where(on[free],v-.99*high[free],high[free]-v)
    return v, margins.min()


def test(seed,us):
    final = []
    for start in [5.7,7.2]:
        levels = np.r_[np.linspace(start,6.45,501)[1:],np.full(3000,6.45)]
        counts = []
        for v,on,hits in observe(levels,seed,us):
            counts.append(hits.sum())
        dc,margin = equilibrium(on,seed)
        c = np.array(counts[25:])
        print(seed,us,start,'closures per 500 ms',c.reshape(6,25).sum(1),
              'last bin end ms',max(np.flatnonzero(c)+1,default=0)*20,
              'on',on.sum(),'margin mV',round(margin*1000,5),
              'max error mV',round(abs(dc-v[free]).max()*1000,5),flush=True)
        final.append((v,on))
    print('different switches',np.sum(final[0][1]!=final[1][1]),
          'max voltage difference V',np.max(abs(final[0][0]-final[1][0])),flush=True)


if __name__ == '__main__':
    for s,dt in [(17,100),(23,100),(17,50),(0,100)]:
        test(s,dt)
