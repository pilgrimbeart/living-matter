"""Fresh starts. Supply holds actual power constant within each phase."""
from experiment import *


def readout(g,s,P,V):
    h=(s>=.65)&(s<=1.35)
    return [*metrics(g,s,P),V,(h&(g*s*s>=.1)).mean(),(h&(g*s*s>=.4)).mean()]


def trials(tri,out):
    tag='triangle' if tri else 'square'
    grid=Disc(tri)
    n=grid.n
    r2=np.rint(grid.r**2).astype(int)
    shells=[np.flatnonzero(r2==q) for q in np.unique(r2)]
    v0,s0,p0=grid.solve(np.ones(n),1.)
    def solve(k,V):
        g=levels[k]
        v,s,p=grid.solve(g,1.)
        scale=V*np.sqrt(p0/p)
        return readout(g,s*scale,p0*V**2,scale),s*scale,v*scale
    for i,V in enumerate(voltages,1):
        for j,g in enumerate(levels):
            out.writerow([tag,'fixed'+str(j),0,i,'all',*readout(np.full(n,g),s0*V/np.sqrt(g),p0*V**2,V/np.sqrt(g))])
    first=301 if tri else 201
    for name in rules:
        for seed in range(first,first+8):
            rng=np.random.default_rng(seed)
            replay=np.random.default_rng(seed+4000)
            shuf=np.random.default_rng(seed+5000)
            k=np.full(n,3)
            other=k.copy()
            frames=[]
            for phase,V in enumerate(voltages,1):
                live,shadow=[],[]
                for t in range(64):
                    if name=='fixed':
                        row,s,v=readout(np.ones(n),s0*V,p0*V**2,V),s0*V,v0*V
                    else:row,s,v=solve(k,V)
                    live.append(row)
                    if seed==first:frames.append(np.stack([k,s,v]))
                    updated=change(k,s,name,rng.random(n)<.25,rng.choice([-1,1],n))
                    if name=='random':
                        sr,ss,sv=solve(other,V)
                        shadow.append(sr)
                        if seed==first:frames.append(np.stack([other,ss,sv]))
                        if t==63:
                            out.writerow([tag,name,seed,phase,'endpoint',*row])
                            for j in range(4):
                                a=k.copy()
                                for ix in shells:a[ix]=shuf.permutation(k[ix])
                                out.writerow([tag,name,seed,phase,'exact'+str(j),*solve(a,V)[0]])
                        # Pair equal-radius-bin, equal-conductance sites in random order.
                        base=grid.r.astype(int)*7
                        src=np.argsort(base+k,kind='stable')
                        order=replay.permutation(n)
                        dst=order[np.argsort((base+other)[order],kind='stable')]
                        assert np.array_equal((base+k)[src],(base+other)[dst])
                        other[dst]=updated[src]
                    k=updated
                out.writerow([tag,name,seed,phase,'all',*np.mean(live,0)])
                if shadow:out.writerow([tag,name,seed,phase,'replay',*np.mean(shadow,0)])
            if seed==first:np.save(cache/('power_'+tag+'_'+name+'.npy'),np.array(frames))
        print(tag,name,flush=True)


if __name__=='__main__':
    with (root/'budget.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['grid','rule','seed','phase','test',*fields,'voltage','work10','work40'])
        for tri in [False,True]:trials(tri,out)
