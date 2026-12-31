from report import *


def values(rows,key):
    return np.array([avg([r for r in rows if r['seed']==s],key) for s in sorted(set(r['seed'] for r in rows))])


def summarize(tag,f):
    data=[r for r in read('budget') if r['grid']==tag]
    assert len(data)==476
    keys=['band','work10','working','work40','power','voltage','over','band_power']
    for name in [f'fixed{i}' for i in range(7)]+rules+['replay','endpoint','exact']:
        if name in ['replay','endpoint','exact']:subset=[r for r in data if r['test'].startswith(name)]
        else:subset=[r for r in data if r['test']=='all' and r['rule']==name]
        for j in range(5):
            rows=[r for r in subset if j==0 or int(r['phase'])==j]
            row=[tag,name,j,*[avg(rows,k) for k in keys]]
            f.writerow(row)
            if j==0:print(name,np.round(row[3:],4))
    for arm,ctrl in [('all','replay'),('endpoint','exact')]:
        pair=[[r for r in data if r['rule']=='random' and r['test'].startswith(t)] for t in (arm,ctrl)]
        for k in keys[:4]:
            d=values(pair[0],k)-values(pair[1],k)
            print(tag,arm,k,'mean/min/max/passes',np.round([d.mean(),d.min(),d.max(),sum(d>=.05)],4))


if __name__=='__main__':
    with (root/'budget_summary.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('grid rule phase band work10 working work40 power voltage over band_power'.split())
        for tag in ['square','triangle']:summarize(tag,out)
