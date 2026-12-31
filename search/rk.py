"""Independent vectorised RK4 for case 238 across six geometries and three biases."""
import csv
import numpy as np
from outline import shapes,root,neighbours


def solve(dt):
    rng=np.random.default_rng(17)
    geom=shapes(20)
    written=np.array(list(geom.values()))
    biases=np.array([.50,.52,.54])[:,None,None,None]
    state=np.zeros((3,3,6,20,20))
    state[0]=rng.uniform(.05,.95,(20,20))
    state[1]=rng.uniform(0,.1,(20,20))

    def deriv(s):
        x,q,z=s
        lap=np.roll(z,1,-1)+np.roll(z,-1,-1)+np.roll(z,1,-2)+np.roll(z,-1,-2)-4*z
        u=power-.33*z
        return np.stack((np.clip(4*(u-.52*q-.20),0,1)-x,
                   (np.clip(4*(1-u-.52*x-.20),0,1)-q)/1.7,(x-z)/7+.24*lap))

    for start,stop,power in [(0,78,.18),(78,80,np.where(written,.95,.18)),(80,200,biases),(200,600,biases)]:
        for _ in range(round((stop-start)/dt)):
            a=deriv(state)
            b=deriv(state+dt*a/2)
            c=deriv(state+dt*b/2)
            d=deriv(state+dt*c)
            state+=dt/6*(a+2*b+2*c+d)
        if stop>=200:
            for j,u in enumerate(biases.ravel()):
                for key,m,x in zip(geom,geom.values(),state[0,j]):
                    edge=m&~np.logical_and.reduce(neighbours(m))
                    yield [dt,u,stop,key,edge.sum(),(x>.5).sum(),((x>.5)^edge).sum()]


if __name__=='__main__':
    with (root/'rk.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('dt background time shape edge retained mismatch'.split())
        for dt in [.1,.05]:
            out.writerows(solve(dt))
