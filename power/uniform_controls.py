"""Predeclared selection and separate interventions on copies of the unassisted trials."""
from uniform import *
from collections import defaultdict


def data():
    groups=defaultdict(list)
    with (root/'uniform.csv').open() as f:
        for r in csv.DictReader(f):
            groups[r['challenge'],int(r['loss']),r['link']].append(r)
    assert len(groups)==39 and all(len(v)==12 for v in groups.values())
    return groups


def selected(groups,drive):
    candidates=[k for k in groups if k[0]==drive and k[2]!='isolated']
    roles=[k for k in candidates if sum(int(r['roles']) for r in groups[k])>=10]
    def best(options):
        return max(options,key=lambda k:round(np.mean([float(r['rate']) for r in groups[k]]),8))
    return list(dict.fromkeys([best(roles),best(candidates)] if roles else [best(candidates)]))


def control(k,n,out):
    drive,rule,link=k
    seeds=range(1,13) if n==32 else range(101,113)
    def test(rule,link,mode='live'):
        rows,arrays=run(drive,rule,link,mode,n,seeds)
        out.writerows(rows)
        return np.array([v[6:] for v in rows]),arrays
    live,states=test(rule,link)
    sham,other=test(rule,link,'translate')
    assert all(np.array_equal(a,b) for a,b in zip(states,other))
    once,_=test(rule,link,'once')
    mix,_=test(rule,link,'mix')
    refs={r:test(r,'isolated')[0] for r in rules}
    best=max(refs.values(),key=lambda z:z[:,0].mean())
    diffs=[live[:,0]-ref[:,0] for ref in [refs[rule],best,mix]]
    print(k,n,'live first once first mix best iso roles',np.round([live[:,0].mean(),live[:,1].mean(),once[:,0].mean(),once[:,1].mean(),mix[:,0].mean(),best[:,0].mean(),live[:,10].sum()],6))
    return all(d.mean()>=.05 and (d>0).sum()>=10 for d in diffs) and live[:,10].sum()>=10


if __name__=='__main__':
    groups=data()
    with (root/'uniform_controls.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(fields)
        for drive in drives:
            for k in selected(groups,drive):
                if control(k,32,out):print('replication',control(k,64,out))
