"""Cross-check terminal circuits by explicitly including the source node in a sparse matrix."""
from simulate import Circuit,happy,np,root,levels,cache,csv,scenario
from analyse import data
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from PIL import Image


def independent(d,g,h):
    a=g+h
    # Use one edge per half-link, including multiple edges to the same contact.
    ix=np.repeat(np.arange(d.n),d.h.astype(int))
    i=np.r_[d.i,ix]
    j=np.r_[d.j,np.full(len(ix),d.n)]
    conductance=np.r_[2*d.weight/(1/a[d.i]+1/a[d.j]),2*d.weight*a[ix]]
    graph=coo_matrix((conductance,(i,j)),shape=(d.n+1,d.n+1)).tocsr()
    graph=graph+graph.T
    eq=-graph.copy()
    eq.setdiag(graph.sum(1).A1+np.r_[2*d.weight*a*d.c,1/d.R])
    z=spsolve(eq,np.r_[np.zeros(d.n),d.V/d.R])
    I=(d.V-z[-1])/d.R
    current=conductance*(z[i]-z[j])
    squares=np.bincount(i,current**2,minlength=d.n+1)+np.bincount(j,current**2,minlength=d.n+1)
    local=squares[:-1]/(2*d.weight*a)+2*d.weight*a*d.c*z[:-1]**2
    assert abs(local.sum()-z[-1]*I)<1e-8
    field=np.sqrt(local/(d.area*a))
    return z,field,local*h/a


def audit(tag,rule):
    d=Circuit(tag=='triangle')
    s=401 if tag=='square' else 501
    requests,eligible,signs=scenario(d.n,s)
    maps=np.load(cache/f'{tag}_{rule}.npz')
    f=data(tag,rule)
    with (root/f'{tag}_{rule}.csv').open() as src:
        entries={(int(r['call']),r['arm']):r for r in csv.DictReader(src) if int(r['seed'])==s and r['window']=='call_all'}
    for j,h in enumerate(requests,1):
        for arm in ['live','snapshot','self','peers','preformed']:
            a=maps[f'{j}_call_{arm}']
            assert (a[:,3]==h).all()
            record=entries[j,arm]
            assert abs(float(record['service'])-happy(a[:,1,h>0]).mean())<1e-8
            assert abs(float(record['changes'])-a[:,2].mean(dtype=float))<1e-8
            for t in (0,-1):
                k,field,changes,_,v=a[t]
                g=levels[k.astype(int)]
                z,check,load=independent(d,g,h)
                np.testing.assert_allclose(z[:-1],v,atol=2e-6,rtol=0)
                np.testing.assert_allclose(check,field,atol=1e-6,rtol=0)
                actual=d.supply(g,h)[2]
                assert np.allclose([z[-1],load.sum(),load[happy(check)].sum()],[actual[0],actual[-2],actual[-1]],atol=1e-8,rtol=0)
    # Verify the full state sequence including the final round of each rest before the next request.
    history=np.concatenate([maps['0_form_live']]+[maps[f'{j}_{phase}_live'] for j in range(1,7) for phase in ('call','rest')])
    k=history[:,0].astype(int)
    a=history[:,1]
    assert (k[0]==3).all()
    assert np.array_equal(abs(np.diff(k,axis=0)),history[:-1,2])
    assert not (history[:,2].astype(bool)&~eligible).any()
    assert not (history[:,2].astype(bool)&happy(a)).any()
    for arm in ['snapshot','self','peers']:
        assert np.max(abs(f('live','call_first')[:,3]-f(arm,'call_first')[:,3]))==0
    assert f('self')[:,8].max()==0 and f('peers')[:,7].max()==0
    print(tag,rule,'independent check passed')


if __name__=='__main__':
    for tag in ['square','triangle']:
        for rule in ['random','balance']:audit(tag,rule)
    for name in ['service','random','settling']:
        with Image.open(root/(name+'.gif')) as a:
            assert a.n_frames>=100 and a.info['loop']==0
            a.seek(a.n_frames-1)
            a.load()
    print('GIF checks passed')
