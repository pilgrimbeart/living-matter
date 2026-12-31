"""One filled shape followed by a uniform background and optional common probe."""
from challenges import *


def shapes(n):
    y,x=np.mgrid[:n,:n]-n//2
    return {'point':x*x+y*y==0,**{f'disc{r}':x*x+y*y<=r*r for r in (2,3,4)},
            'square':np.maximum(abs(x),abs(y))<=3,'bar':(abs(x)<=5)&(abs(y)<=1)}


def response(shape,probe=False,mode=1,seed=17,sub=1,n=20):
    rng=np.random.default_rng(seed)
    init=np.stack([rng.uniform(.05,.95,(n,n)),rng.uniform(0,.1,(n,n))])
    u=np.full((2000,n,n),.52)
    u[:800]=.18
    if shape:u[780:800,shapes(n)[shape]]=.95
    if probe:u[1500:1510]=.72
    z=np.empty_like(u,dtype=np.float32)
    assert sim(n,3,5,mode,sub,init,u,z)==0
    return z


def neighbours(m):
    return [np.roll(m,d,axis=a) for a in range(2) for d in (-1,1)]


def test():
    with (root/'outline.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('shape seed sub n input boundary retained edge interior isolated near_change far_change probe_final blank_final'.split())
        for seed,sub,n in [(17,1,20),(71,1,20),(17,2,20),(17,1,40)]:
            blank=response(None,True,1,seed,sub,n)
            for name,m in shapes(n).items():
                edge=m&~np.logical_and.reduce(neighbours(m))
                hold=response(name,False,1,seed,sub,n)
                active=hold[-1]>.5
                iso=response(name,False,0,seed,sub,n)
                p=response(name,True,1,seed,sub,n)
                near=~active & np.logical_or.reduce(neighbours(active))
                far=~active & ~near
                changes=p[1500:1550].max(0)-blank[1500:1550].max(0)
                out.writerow([name,seed,sub,n,m.sum(),edge.sum(),active.sum(),(active&edge).sum(),
                              (active&m&~edge).sum(),(iso[-1]>.5).sum(),
                              changes[near].mean() if near.any() else '',changes[far].mean(),
                              (p[-1]>.5).sum(),(blank[-1]>.5).sum()])


if __name__=='__main__':test()
