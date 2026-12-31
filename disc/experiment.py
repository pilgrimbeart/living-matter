"""A quasi-static disc with two ideal terminals and one local scalar per site."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import solveh_banded
from pathlib import Path
import csv
root=Path(__file__).parent
cache=Path('/tmp/living-disc')
cache.mkdir(exist_ok=True)
rules=['fixed','balance','reinforce','fuse','bypass','insulate','random','seek']
voltages=[16,24,10,16]
levels=2.**np.arange(-3,4)
fields='band working over under power band_power concentration'.split()


class Disc:
    def __init__(self,tri=False):
        self.tri=tri
        self.area=np.sqrt(3)/2 if tri else 1.
        self.weight=1/np.sqrt(3) if tri else 1.
        self.denom=3 if tri else 2
        y,x=np.mgrid[-24:25,-24:25]
        # Integer squared radii avoid rounding at either contact.
        r2=x*x+x*y+y*y if tri else x*x+y*y
        mask=(r2>4)&(r2<324)
        self.n=int(mask.sum())
        self.x=(x+.5*y if tri else x)[mask]
        self.y=self.area*y[mask]
        self.r=np.sqrt(r2[mask])
        self.rings=[np.flatnonzero(self.r.astype(int)==k) for k in range(2,18)]
        ix=np.full_like(x,-1)
        ix[mask]=np.arange(self.n)
        jlist=[]
        self.h=np.zeros(self.n)
        self.c=np.zeros(self.n)
        for shift in [(0,1),(0,-1),(1,0),(-1,0)]+([(1,-1),(-1,1)] if tri else []):
            jlist.append(np.roll(ix,shift,(0,1))[mask])
            adj=np.roll(r2,shift,(0,1))[mask]
            self.h+=adj<=4
            self.c+=adj>=324
        j=np.stack(jlist)
        i=np.broadcast_to(np.arange(self.n),j.shape)
        self.i=i[i<j]
        self.j=j[i<j]
        self.d=self.j-self.i
        self.width=int(self.d.max())+1
        assert 2*len(self.i)+(self.h+self.c).sum()==2*self.denom*self.n

    def solve(self,g,V):
        n,i,j=self.n,self.i,self.j
        add=lambda a,v:np.bincount(a,v,minlength=n)
        b=2*g[i]*g[j]/(g[i]+g[j])
        mat=np.zeros((self.width,n),order='F')
        mat[0]=add(i,b)+add(j,b)+2*g*(self.h+self.c)
        mat[self.d,i]=-b
        v=solveh_banded(mat,2*g*self.h*V,lower=True,check_finite=False,overwrite_ab=True)
        flow=b*(v[i]-v[j])
        inj=2*g*self.h*(V-v)
        drain=2*g*self.c*v
        resid=add(i,flow)-add(j,flow)+drain-inj
        assert abs(resid).max()<1e-8 and v.min()>0 and v.max()<V
        square=(add(i,flow**2)+add(j,flow**2))/g**2+4*(self.h*(V-v)**2+self.c*v**2)
        strain=np.sqrt(square/self.denom)
        power=V*inj.sum()*self.weight
        assert abs(inj.sum()-drain.sum())<1e-8
        assert abs(power-self.area*(g*strain**2).sum())<1e-8*power
        return v,strain,power


def metrics(g,S,P,scale=1.):
    s=S*scale
    h=(s>=.65)&(s<=1.35)
    w=g*s*s
    return [h.mean(),(h&(w>=.20)).mean(),(s>1.35).mean(),(s<.65).mean(),
            P*scale**2,w[h].sum()/w.sum(),np.sum(np.sort(w)[-int(.1*len(w)):])/w.sum()]


def change(k,s,name,eligible,sign):
    low=s<.65
    high=s>1.35
    adjust={'fixed':0,'balance':high*1-low,'reinforce':low*1-high,
            'fuse':-1*high,'bypass':high,'insulate':-1*(high|low),
            'random':sign*(low|high),'seek':np.sign(s-1).astype(int)}
    return np.clip(k+eligible*adjust[name],0,6)


def trials(tri):
    grid=Disc(tri)
    n=grid.n
    tag='triangle' if tri else 'square'
    g0=np.ones(n)
    v0,s0,p0=grid.solve(g0,1.)
    with (root/(tag+'.csv')).open('w',buffering=1) as f,(root/(tag+'_controls.csv')).open('w') as c:
        summary=csv.writer(f,lineterminator='\n')
        check=csv.writer(c,lineterminator='\n')
        summary.writerow(['rule','seed','phase','voltage','window',*fields,'changes',*[f'g{i}' for i in range(7)]])
        check.writerow(['rule','seed','phase','voltage','map','draw','budget','scale',*fields])
        for name in rules:
            for seed in range(101 if tri else 1,109 if tri else 9):
                rng=np.random.default_rng(seed)
                shuf=np.random.default_rng(seed+3000)
                k=np.full(n,3)
                save=seed in (1,101)
                frames=[]
                for phase,V in enumerate(voltages,1):
                    rows=[]
                    for t in range(64):
                        g=levels[k]
                        if name=='fixed':v,s,p=v0*V,s0*V,p0*V**2
                        else:v,s,p=grid.solve(g,V)
                        if save:frames.append(np.stack([k,s,v]))
                        updated=change(k,s,name,rng.random(n)<.25,rng.choice([-1,1],n))
                        rows.append([*metrics(g,s,p),np.mean(k!=updated),*(np.bincount(k,minlength=7)/n)])
                        k=updated
                    for window in (64,16):
                        summary.writerow([name,seed,phase,V,window,*np.mean(rows[-window:],axis=0)])
                    for kind in ['intact','uniform','global','ring']:
                        for draw in range(4 if kind in ('global','ring') else 1):
                            a=g.copy()
                            if kind=='global':shuf.shuffle(a)
                            if kind=='ring':
                                for idx in grid.rings:a[idx]=shuf.permutation(a[idx])
                            if kind=='uniform':a=g0
                            _,z,w=grid.solve(a,V)
                            for budget,scale in [('voltage',1.),('power',V*np.sqrt(p0/w))]:
                                check.writerow([name,seed,phase,V,kind,draw,budget,scale,*metrics(a,z,w,scale)])
                if save:np.save(cache/(tag+'_'+name+'.npy'),np.array(frames))
            print(tag,n,name,flush=True)
    with (root/(tag+'_fixed.csv')).open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['g','phase','voltage',*fields])
        for level in levels:
            for phase,V in enumerate(voltages,1):
                _,s,p=grid.solve(level*g0,V)
                assert np.allclose(s,V*s0,rtol=0,atol=1e-9)
                out.writerow([level,phase,V,*metrics(level*g0,s,p)])


if __name__=='__main__':
    for tri in [False,True]:trials(tri)
