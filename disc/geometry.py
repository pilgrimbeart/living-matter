"""Preserve all lattice symmetries in a diagnostic copy of each endpoint."""
from budget import *
from report import read


def orbits(d):
    # Square reflections and rotations permute absolute coordinates.
    # In axial triangular coordinates use cube coordinates (i,j,-i-j).
    j=np.rint(d.y/d.area).astype(int)
    i=np.rint(d.x-(j*.5 if d.tri else 0)).astype(int)
    coords=[i,j,-i-j] if d.tri else [i,j]
    keys=np.sort(np.abs(np.stack(coords)),axis=0).T
    _,labels=np.unique(keys,axis=0,return_inverse=True)
    return [np.flatnonzero(labels==k) for k in range(labels.max()+1)]


def compare(tri,out):
    d=Disc(tri)
    tag='triangle' if tri else 'square'
    first=301 if tri else 201
    _,s0,p0=d.solve(np.ones(d.n),1.)
    groups=orbits(d)
    source=read('budget')
    for idx in groups:
        assert np.ptp(s0[idx])<1e-10
    for name in ['balance','random']:
        for seed in range(first,first+8):
            rng=np.random.default_rng(seed)
            replay=np.random.default_rng(seed+4000)
            shuf=np.random.default_rng(seed+5000)
            extra=np.random.default_rng(seed+6000)
            k=np.full(d.n,3)
            other=k.copy()
            frames=[]
            for phase,V in enumerate(voltages,1):
                def solve(g):
                    v,s,p=d.solve(g,1.)
                    scale=V*np.sqrt(p0/p)
                    return readout(g,s*scale,p0*V**2,scale),s*scale,v*scale
                def write(key,vals):
                    out.writerow([tag,name,seed,phase,key,*vals])
                live,shadow=[],[]
                for t in range(64):
                    row,s,v=solve(levels[k])
                    live.append(row)
                    if seed==first and name=='balance':frames.append(np.stack([k,s,v]))
                    if name=='balance':
                        row2,s2,v2=solve(levels[other])
                        shadow.append(row2)
                        if seed==first:frames.append(np.stack([other,s2,v2]))
                    if t==63:
                        write('endpoint',row)
                        if name=='balance':
                            for j in range(4):
                                a=k.copy()
                                for idx in d.rings:
                                    for q in np.unique(d.r[idx]):
                                        ix=idx[d.r[idx]==q]
                                        a[ix]=shuf.permutation(k[ix])
                                write('exact'+str(j),solve(levels[a])[0])
                        for j in range(4):
                            a=k.copy()
                            for ix in groups:a[ix]=extra.permutation(k[ix])
                            write('orbit'+str(j),solve(levels[a])[0])
                        radial=k.astype(float)
                        for ix in d.rings:radial[ix]=k[ix].mean()
                        write('smooth',solve(2.**(radial-3))[0])
                        write('discrete',solve(levels[np.rint(radial).astype(int)])[0])
                    updated=change(k,s,name,rng.random(d.n)<.25,rng.choice([-1,1],d.n))
                    if name=='balance':
                        base=d.r.astype(int)*7
                        src=np.argsort(base+k,kind='stable')
                        order=replay.permutation(d.n)
                        dst=order[np.argsort((base+other)[order],kind='stable')]
                        assert np.array_equal((base+k)[src],(base+other)[dst])
                        other[dst]=updated[src]
                    k=updated
                ref=next(r for r in source if r['grid']==tag and r['rule']==name and int(r['phase'])==phase and int(r['seed'])==seed and r['test']=='all')
                assert abs(float(ref['working'])-np.mean(live,0)[1])<1e-10
                write('all',np.mean(live,0))
                if shadow:write('replay',np.mean(shadow,0))
            if frames:np.save(cache/('power_'+tag+'_balance_paired.npy'),np.array(frames))
        print(tag,name,flush=True)


if __name__=='__main__':
    with (root/'geometry.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['grid','rule','seed','phase','test',*fields,'voltage','work10','work40'])
        for tri in [False,True]:compare(tri,out)
