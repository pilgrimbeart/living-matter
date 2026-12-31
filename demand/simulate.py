"""Intermittent tasks across a cell's own terminals. See PLAN.md before use."""
from pathlib import Path
import sys
import csv
from concurrent.futures import ProcessPoolExecutor

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'disc'))
from experiment import Disc, levels, change, np

cache=Path('/tmp/living-demand')
cache.mkdir(exist_ok=True)
initial=192
on=32
rest=48
rounds=initial+6*(on+rest)
arms=['live','snapshot','self','peers','replay','preformed']
shuffles=['shuffle'+str(i) for i in range(4)]
fixed=['fixed'+str(i) for i in range(7)]
metrics='band low high service other attempts changes caller_changes peer_changes voltage source internal sheet loads inband_load'.split()
header='grid rule seed call h arm window'.split()+metrics


def happy(s):
    return (s>=.65)&(s<=1.35)


class Circuit(Disc):
    def __init__(self,tri):
        super().__init__(tri)
        self.R=1/self.solve(np.ones(self.n),1.)[2]
        self.V=32.
        pos={(x,y):i for i,(x,y) in enumerate(zip(self.x,self.y))}
        self.rotate=np.array([pos[-x,-y] for x,y in zip(self.x,self.y)])
        assert np.array_equal(self.rotate[self.rotate],np.arange(self.n))
        a=np.rint(self.r**2).astype(int)
        self.shells=[np.flatnonzero(a==k) for k in np.unique(a)]
        v,s,energy=self.supply(np.ones(self.n),np.zeros(self.n))
        assert abs(energy[0]-16)<1e-10
        assert np.allclose(v,self.solve(np.ones(self.n),16)[0])
        assert energy[-1]==energy[-2]==0

    def supply(self,g,h):
        # The unit-voltage disc current equals its terminal conductance.
        v,s,G=self.solve(g+h,1.)
        V=self.V/(1+self.R*G)
        I=V*G
        v*=V
        s*=V
        watts=self.area*s*s
        load=h*watts
        source=self.V*I
        loss=self.R*I*I
        sheet=g@watts
        assert abs(source-loss-sheet-load.sum())<1e-7
        assert sheet+load.sum()<=self.V**2/(4*self.R)+1e-7
        return v,s,[V,source,loss,sheet,load.sum(),load[happy(s)].sum()]


def scenario(n,seed):
    rng=np.random.default_rng(seed+10000)
    strengths=np.concatenate([rng.permutation([.25,.5,1.]) for _ in range(2)])
    requests=np.zeros((6,n))
    for j in range(6):
        requests[j,rng.choice(n,round(n*.05),replace=False)]=strengths[j]
    rng=np.random.default_rng(seed)
    eligible=rng.random((rounds,n))<.25
    signs=rng.choice([-1,1],(rounds,n))
    return requests,eligible,signs


def simulate(spec):
    tag,rule,seed=spec
    circuit=Circuit(tag=='triangle')
    n=circuit.n
    requests,eligible,signs=scenario(n,seed)
    idle=np.zeros(n)
    film=seed in (401,501)
    track={}
    rows=[]
    def record(m,arm,phase,h):
        windows={'all':m}
        if phase=='call':
            windows.update(first=m[:1],early=m[:8],late=m[-8:])
        else:
            windows.update(early=m[:8],late=m[-16:])
        for w,r in windows.items():
            row=[tag,rule,seed,j,h,arm,phase+'_'+w]
            rows.append(row+['' if np.isnan(v) else round(float(v),10) for v in np.mean(r,axis=0)])

    def evolution(start,h,t0,length,arm,phase,tape=None):
        k=start.copy()
        demand=h>0
        mask={'live':True,'self':demand,'peers':~demand}.get(arm,False)
        series=[]
        states=[]
        frames=[]
        prev=None
        static=mask is False and tape is None
        for t in range(1 if static else length):
            if tape is not None:k=tape[t]
            if prev is None or not np.array_equal(prev,k):
                v,s,energy=circuit.supply(levels[k],h)
                good=happy(s)
                prev=k
            selected=eligible[t0+t]&mask
            updated=change(k,s,rule,selected,signs[t0+t])
            changed=k!=updated
            if phase=='call':
                service=good[demand].mean()
                target=changed[demand].mean()
            else:service=target=np.nan
            series.append([good.mean(),(s<.65).mean(),(s>1.35).mean(),service,good[~demand].mean(),
                           (selected&~good).mean(),changed.mean(),target,changed[~demand].mean(),*energy])
            if arm=='live' and phase=='call':states.append(k)
            if film and arm in ['live','snapshot','self','peers','preformed']:
                frames.append(np.stack((k,s,changed,h,v)).astype(np.float32))
            k=updated
        m=np.array(series)
        if static:m=np.repeat(m,length,axis=0)
        if frames:
            track[f'{j}_{phase}_{arm}']=np.array(frames)
        record(m,arm,phase,h.max())
        return k,states,m

    j=0
    pre,_,_=evolution(np.full(n,3),idle,0,initial,'live','form')
    rng=np.random.default_rng(seed+20000)
    baselines={'preformed':pre}
    for arm in shuffles:
        a=pre.copy()
        for ix in circuit.shells:a[ix]=rng.permutation(pre[ix])
        baselines[arm]=a
    for level,arm in enumerate(fixed):baselines[arm]=np.full(n,level)
    for arm,a in baselines.items():
        evolution(a,idle,0,1,arm,'idle')
    live=pre
    for j,h in enumerate(requests,1):
        t=initial+(j-1)*(on+rest)
        start=live
        live,tape,m=evolution(start,h,t,on,'live','call')
        for arm in ['snapshot','self','peers']:
            _,_,ctl=evolution(start,h,t,on,arm,'call')
            assert np.array_equal(ctl[0,:5],m[0,:5])
            if arm=='self':assert not ctl[:,8].any()
            if arm=='peers':assert not ctl[:,7].any()
        evolution(start,h[circuit.rotate],t,on,'replay','call',tape)
        for arm,a in baselines.items():
            evolution(a,h,t,on,arm,'call')
        live,_,_=evolution(live,idle,t+on,rest,'live','rest')
    if film:np.savez_compressed(cache/f'{tag}_{rule}.npz',**track)
    return rows


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as pool:
        for tag,first in [('square',401),('triangle',501)]:
            for rule in ['random','balance']:
                with (root/f'{tag}_{rule}.csv').open('w',buffering=1) as f:
                    writer=csv.writer(f,lineterminator='\n')
                    writer.writerow(header)
                    for seed,rows in enumerate(pool.map(simulate,[(tag,rule,s) for s in range(first,first+8)]),first):
                        writer.writerows(rows)
                        print(tag,rule,seed,len(rows),flush=True)
