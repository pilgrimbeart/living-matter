"""Recompute paired effects, check power, and compare the band solver with a sparse solve."""
from budget_report import *
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from PIL import Image


def independent(tri):
    d=Disc(tri)
    g=np.random.default_rng(42).choice(levels,d.n)
    v,s,p=d.solve(g,16.)
    w=2*d.weight/(1/g[d.i]+1/g[d.j])
    graph=coo_matrix((w,(d.i,d.j)),shape=(d.n,d.n)).tocsr()
    graph=graph+graph.T
    eq=-graph.copy()
    eq.setdiag(graph.sum(1).A1+2*d.weight*g*(d.c+d.h))
    z=spsolve(eq,32*d.weight*g*d.h)
    assert np.max(abs(v-z))<1e-9
    assert abs(p-16*np.sum(2*d.weight*d.c*g*z))<1e-8
    for i in range(d.n):
        j=graph.indices[graph.indptr[i]:graph.indptr[i+1]]
        drop=2*(z[i]-z[j])*g[j]/(g[i]+g[j])
        field=np.sqrt((drop@drop+4*(d.c[i]*z[i]**2+d.h[i]*(z[i]-16)**2))/d.denom)
        assert abs(field-s[i])<1e-9


def geometry(out):
    a=read('geometry')
    b=read('budget')
    assert len(a)==1344 and len(b)==952
    for tag in ['square','triangle']:
        for phase in range(1,5):
            p=[float(r['power']) for r in a+b if r['grid']==tag and int(r['phase'])==phase]
            assert np.ptp(p)<1e-8
        for rule in ['balance','random']:
            rows=[r for r in a if r['grid']==tag and r['rule']==rule]
            if rule=='random':
                rows+=[r for r in b if r['grid']==tag and r['rule']==rule and r['test'].startswith(('exact','replay'))]
            for arm,ctrl in [('all','replay'),('endpoint','exact'),('endpoint','orbit'),('endpoint','smooth'),('endpoint','discrete')]:
                for field in ['band','work10','working','work40']:
                    live,control=[values([r for r in rows if r['test'].startswith(key)],field) for key in [arm,ctrl]]
                    assert len(live)==len(control)==8
                    v=[tag,rule,arm,ctrl,field,live.mean(),control.mean(),(live-control).mean(),int(sum(live-control>=.05))]
                    if field in ('working','band'):print(*v[:5],*np.round(v[5:],4))
                    out.writerow(v)


if __name__=='__main__':
    for tri in [False,True]:independent(tri)
    with (root/'geometry_summary.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('grid rule live control metric live_mean control_mean gain passes'.split())
        geometry(out)
    for name in ['disc','failures','matched','balance']:
        with Image.open(root/(name+'.gif')) as a:
            assert a.n_frames==128 and a.info['loop']==0
            a.seek(127)
            a.load()
    print('Checks passed')
