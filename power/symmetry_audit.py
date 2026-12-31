"""Recount the preregistered tests from saved observations and verify controls."""
from symmetry import *
from PIL import Image


def table(name,n):
    with (root/('symmetry'+name+'.csv')).open() as f:rows=list(csv.DictReader(f))
    assert len(rows)==n
    return rows


if __name__=='__main__':
    rows=table('',5640)
    by={}
    for r in rows:
        k=tuple(r[i] for i in ('n','challenge','rule','mode','stage','seed'))
        assert k not in by
        by[k]=np.array([float(r['rate']),float(r['disagreement'])])
        if r['mode'] in ('equal','flat'):assert float(r['disagreement'])==0
    for n in ('32','64'):
        for d in drives:
            for rule in rules:
                def get(name,mode):
                    return np.array([[by[n,d,name,mode,z,str(s)] for z in ['early','late']]
                                     for s in (range(1,13) if n=='32' else range(101,113))])
                if (n,d,rule,'live','early','1' if n=='32' else '101') not in by:continue
                a=get(rule,'live')
                passed=(a[:,:,0].min(1)>=.95)&(a[:,:,1].min(1)>=.10)
                for ref in [get('original','isolated'),get('original','live'),get(rule,'flat')]:
                    passed&=(a[:,:,0]-ref[:,:,0]).mean(1)>=.15
                if passed.any():assert np.array_equal(a,get(rule,'translate'))
                print(n,d,rule,round(a[:,:,0].mean(),6),passed.sum())
    geom=table('_geometry',72)
    mix=table('_mix',96)
    for r in mix:
        if r['control']=='intact':
            g=next(v for v in geom if v['size']=='32' and v['topology']==r['topology'] and v['seed']==r['seed'] and v['rule']=='memory')
            assert abs(float(g['rate'])-float(r['whole']))<1e-10
    check=table('_check',324)
    for key in ['numpy','steady']:
        rates=[float(r['rate']) for r in check if r['test']==key and r['rule']=='memory' and r['power']=='1.35']
        assert len(rates)==12 and np.mean(rates)>.999
    for name in ['symmetry','symmetry_drives','geometry']:
        with Image.open(root/(name+'.gif')) as a:
            assert a.n_frames>=70 and a.info['loop']==0
            a.seek(a.n_frames-1)
            a.load()
    print('Checks passed')
