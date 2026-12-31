"""Generate common inputs, run families in order and select controls prospectively."""
import numpy as np
import csv, subprocess
from collections import defaultdict
from pathlib import Path
from symmetry import evolve
families='resistance admission threshold refractory feedback export direction'.split()


def inputs(n):
    refs=[]
    with open('/tmp/wire_input'+str(n),'wb') as f:
        for s in range(1,13):
            s+=100 if n==64 else 0
            e=.5+2e-6*(np.random.default_rng(s).random((n,n))-.5)
            z=np.zeros(257,complex)
            z[1:205]=np.exp(2j*np.pi*np.random.default_rng(1000+s).random(204))
            v=np.fft.irfft(z)
            p=np.repeat([1.35,1.55,0.,1.35],512)
            p[1024:1536]=1.35*v*v/(v*v).mean()
            e.tofile(f)
            p.tofile(f)
            state=(e,np.zeros_like(e))
            for i,phase in enumerate(p.reshape(4,512)):
                a,_,_=evolve(state,phase,2)
                refs.append([n,s,i+1,a[:,0].mean()])
    return refs


def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))


def scores(rows):
    results={}
    for family in families:
        data=defaultdict(list)
        for r in rows:
            if r['family']==family:data[r['mode']].append(float(r['rate']))
        if not data:continue
        means={k:np.array(v).reshape(12,-1).mean(1) for k,v in data.items()}
        best=max([k for k in means if k.startswith('fixed')],key=lambda k:means[k].mean())
        diffs=[means['self']-means[k] for k in [best,'random','blind','alone']]
        passed=all(d.mean()>=.05 and (d>0).sum()>=10 for d in diffs)
        results[family]=(means['self'].mean(),diffs[2].mean(),passed)
        print(family,best,*[round(means[k].mean(),5) for k in ['self',best,'random','blind','alone']],passed,flush=True)
    return results


def batch(n,controls,chosen,name):
    with open(name+'.csv','w') as f:
        subprocess.run(['/tmp/wire_sim',str(n),str(int(controls)),*[str(families.index(c)) for c in chosen]],stdout=f,check=True)
    return read(name)


if __name__=='__main__':
    refs=inputs(32)
    screen=batch(32,False,families,'wire')
    res=scores(screen)
    chosen=[k for k in res if res[k][2] or k in [max(res,key=lambda c:res[c][i]) for i in [0,1]]]
    print('Selected',chosen,flush=True)
    rerun=batch(32,True,chosen,'wire_controls')
    assert [r for r in screen if r['family'] in chosen]==[r for r in rerun if r['mode'] in {v['mode'] for v in screen}]
    refs+=inputs(64)
    with open('wire_memory.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['size','seed','phase','rate'])
        w.writerows(refs)
    scores(batch(64,True,chosen,'wire_replication'))
