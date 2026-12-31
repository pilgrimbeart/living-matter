"""Run D discovery and replicate the registered selections."""
from uniform import np,csv,root,drives,setup
import ctypes as ct

rules=['original','contrast','memory','competition','cautious','risk']
lib=ct.CDLL(str(root/'dynamics_d.so'))
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.evolve.argtypes=[ct.c_int]*4+[arr]*5+[np.ctypeslib.ndpointer(np.uint8,flags='C_CONTIGUOUS'),ct.c_int]
fields='n challenge rule seed mode stage rate disagreement energy_sd loss refused reserve participation fairness'.split()


def evolve(state,p,r,linked=True,film=False):
    e,b=state
    counts=np.zeros_like(e)
    obs=np.empty((len(p),6))
    frames=np.empty((len(p),*e.shape) if film else 1,dtype=np.uint8)
    code=lib.evolve(len(e),len(p),r,linked,e,b,np.ascontiguousarray(p),obs,counts,frames,film)
    assert code==0,code
    return obs,counts,frames


def start(d,n,s,flat=False):
    p=setup(d,32,[s])[1].ravel()
    e=np.full((n,n),.5)
    if not flat:e+=(np.random.default_rng(s).random(e.shape)*2-1)*(1e-6 if n==32 else 1e-9)
    return (e,np.zeros_like(e)),p


def trial(n,d,r,s,mode,out,checkpoint=None,extend=False):
    def measure(stage,p):
        before=state[0].mean()
        obs,c,_=evolve(state,p,which,linked)
        if mode in ('flat','equal'):
            assert obs[:,1].max()==0 and np.ptp(state[0])==np.ptp(state[1])==0
        assert abs(before+sum(p)-obs[:,[0,3,4]].sum()-state[0].mean())<1e-7
        fair=c.mean()**2/np.maximum((c*c).mean(),1e-15)
        out.writerow([n,d,rules[r],s,mode,stage,*obs.mean(0),(c>0).mean(),fair])
        return obs
    linked=mode not in ('isolated','no_flow')
    which=0 if mode=='off' else r
    if checkpoint is None:
        state,p=start(d,n,s,mode=='flat')
        measure('challenge',p)
        measure('settle',np.full(480,1.35))
    else:state=tuple(a.copy() for a in checkpoint)
    checkpoint=tuple(a.copy() for a in state)
    if mode=='equal':
        for a in state:a.fill(a.mean())
    if mode=='translate':state=tuple(np.roll(a,(7,11),(0,1)) for a in state)
    windows=np.stack([measure(k,np.full(240,1.35)) for k in ('early','late')])
    if mode=='translate':state=tuple(np.roll(a,(-7,-11),(0,1)) for a in state)
    terminal=tuple(a.copy() for a in state)
    if extend:measure('extended',np.full(4800,1.35))
    return windows[:,:,:2].mean(1),checkpoint,terminal


def screen(n,d,choices,out):
    seeds=range(1,13) if n==32 else range(101,113)
    records={}
    for s in seeds:records['iso',s]=trial(n,d,0,s,'isolated',out)[0]
    scores={}
    for r in sorted(set([0]+choices)):
        passed=[]
        for s in seeds:
            live=trial(n,d,r,s,'live',out,extend=n==64)
            a=live[0]
            flat=trial(n,d,r,s,'flat',out)[0]
            records[r,s]=live
            refs=[records['iso',s],records[0,s][0],flat]
            passed.append(min(a[:,0])>=.95 and min(a[:,1])>=.1 and
                          all(a[:,0].mean()-b[:,0].mean()>=.15 for b in refs))
        v=np.mean([records[r,s][0] for s in seeds],axis=(0,1))
        scores[r]=v[0],sum(passed)
        print(n,d,rules[r],np.round(v,6),sum(passed),flush=True)
    best=max(choices,key=lambda r:round(scores[r][0],10))
    selected=[r for r in choices if r==best or scores[r][1]>=10] if n==32 else choices
    for r in selected:
        for s in seeds:
            a,checkpoint,final=records[r,s]
            for m in ['off','no_flow','equal','translate']:
                b,_,end=trial(n,d,r,s,m,out,checkpoint)
                if m=='translate':assert all(np.array_equal(x,y) for x,y in zip(end,final)) and np.array_equal(a,b)
    return selected


if __name__=='__main__':
    with (root/'symmetry.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(fields)
        picks={d:screen(32,d,list(range(1,6)),out) for d in drives}
        for d in drives:screen(64,d,picks[d],out)
