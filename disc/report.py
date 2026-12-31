"""Recompute paired criteria from the two sets of ledgers."""
from experiment import *


def read(name):
    with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))


def avg(rows,key):return np.mean([float(r[key]) for r in rows])


def report(tag,out):
    ledger=read(tag)
    checks=read(tag+'_controls')
    uniform=read(tag+'_fixed')
    assert (len(ledger),len(checks),len(uniform))==(512,5120,28)
    best=max(avg([r for r in uniform if float(r['g'])==g],'working') for g in levels)
    print(tag,'best fixed',best)
    for r in ledger:
        assert abs(sum(float(r['g'+str(i)]) for i in range(7))-1)<1e-10
        assert abs(sum(float(r[k]) for k in ['band','under','over'])-1)<1e-10
    for name in rules:
        full=[r for r in ledger if r['rule']==name and r['window']=='64']
        late=[r for r in ledger if r['rule']==name and r['window']=='16']
        seeds=sorted(set(r['seed'] for r in full))
        assert len(seeds)==8
        data=[r for r in checks if r['rule']==name]
        def score(budget,kind):
            return np.array([avg([r for r in data if r['seed']==s and r['budget']==budget and r['map']==kind],'working') for s in seeds])
        primary=np.array([avg([r for r in full if r['seed']==s],'working') for s in seeds])
        row=[tag,name,avg(full,'band'),primary.mean(),avg(late,'working'),avg(full,'power'),avg(full,'band_power'),avg(full,'over'),avg(full,'under'),avg(full,'changes'),(primary-best>=.1).sum()]
        for b in ['voltage','power']:
            i,u,g,r=[score(b,m) for m in ['intact','uniform','global','ring']]
            row.extend([i.mean(),u.mean(),g.mean(),r.mean(),(i-r).mean(),(i-r>=.05).sum()])
        out.writerow(row)
        print(name,*[round(float(v),4) for v in row[2:]])


if __name__=='__main__':
    with (root/'summary.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('grid rule band working late power band_power over under changes pass_fixed'.split()+
                     [b+'_'+s for b in ['V','P'] for s in ['intact','uniform','global','ring','gap','passes']])
        for tag in ['square','triangle']:report(tag,out)
