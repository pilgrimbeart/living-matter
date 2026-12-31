"""Re-run the selected diagnostics, including a prolonged partial cut."""
from challenges import *


def checks():
    rows=list(csv.DictReader((root/'scale.csv').open()))
    with (root/'scale_checks.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('id kind seed sub live isolated gain'.split())
        for r in rows:
            if abs(float(r['gain']))<=.25:continue
            i=int(r['id'])
            for seed,sub in [(23,1),(71,1),(17,2)]:
                live,iso=[interrupt(*axes(i),m,r['kind'],seed,sub)[0] for m in (1,0)]
                out.writerow([r['id'],r['kind'],seed,sub,round(live,6),round(iso,6),round(live-iso,6)])


def longer(i,cond,sub=1,seed=17):
    a,b,c=axes(i)
    rng=np.random.default_rng(seed)
    init=np.stack([rng.uniform(.05,.95,(20,20)),rng.uniform(0,.1,(20,20))])
    u=stimulus(c,seed,20).copy()
    u[1200:]=.52
    u[1200:,7:13,7:13]=.26
    if cond=='uniform':u[1200:]=.26
    result=np.empty_like(u,dtype=np.float32)
    assert sim(20,a,b,int(cond!='isolated'),sub,init,u,result)==0
    return result


def detail():
    with (root/'long.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('id seed sub condition end patch core core_range'.split())
        for i in [479,480]:
            for seed,sub in [(17,1),(17,2),(17,4),(23,1),(71,1)]:
                for cond in ['local','uniform','isolated']:
                    z=longer(i,cond,sub,seed)
                    for t in (1400,1600,1800,2000):
                        p=z[t-200:t,7:13,7:13]
                        score=cyclic(p)
                        out.writerow([i,seed,sub,cond,t//10,score.mean(),score[2:4,2:4].mean(),
                                      np.ptp(p[:,2:4,2:4],axis=0).mean()])
    for i in (9,137,192,384):
        print(i, [interrupt(*axes(i),m,'small')[0] for m in (1,6)])


if __name__=='__main__':
    memory()
    detail()
    checks()
