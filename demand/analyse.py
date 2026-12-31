"""Aggregate whole-sheet, paired outcomes. Scores are fractions, power in model units."""
from simulate import np,csv,root,metrics,shuffles,fixed,arms,on,rest
from collections import defaultdict


def data(tag,rule):
    rows=defaultdict(list)
    with (root/f'{tag}_{rule}.csv').open() as f:
        for r in csv.DictReader(f):
            v=np.array([float(r[k]) if r[k] else np.nan for k in metrics])
            assert abs(float(r['source'])-sum(float(r[k]) for k in ('internal','sheet','loads')))<1e-8
            assert float(r['inband_load'])<=float(r['loads'])+1e-8
            rows[r['arm'],r['window'],float(r['h'])].append((int(r['seed']),int(r['call']),v))
    assert sum(map(len,rows.values()))==8*465
    def get(arm='live',win='call_all',h=None):
        keys=shuffles if arm=='shuffle' else [arm]
        vals=[v for (k,w,z),group in rows.items() if k in keys and w==win and (h is None or h==z) for v in group]
        assert len(set(r[0] for r in vals))==8
        return np.stack([r[-1] for r in sorted(vals,key=lambda q:q[:2])]).reshape(8,-1,len(metrics)).mean(1)
    return get


def number(v):return '' if np.isnan(v) else round(float(v),8)
def pct(v):return round(float(v)*100,3)


def analyse(tag,rule,out,tests):
    get=data(tag,rule)
    base=[tag,rule]
    def field(name,arm='live',win='call_all',h=None):
        return get(arm,win,h)[:,metrics.index(name)]
    best=max(fixed,key=lambda x:field('service',x).mean())
    print(*base,'best',best)
    for arm in [*arms,'shuffle',*fixed]:
        for win in ['call_first','call_early','call_all','call_late','form_late','rest_late','rest_early','rest_all','form_all','idle_all']:
            if win.startswith(('form','rest')) and arm!='live':continue
            if win.startswith('idle') and arm not in ['preformed','shuffle',*fixed]:continue
            for strength in ([None,.25,.5,1.] if win.startswith('call') else [None]):
                row=get(arm,win,strength).mean(0)
                out.writerow(base+[arm,win,strength or 'all',*[number(x) for x in row],number(row[-1]/row[-5])])
        if arm in [*arms,'shuffle',best]:
            print(arm,'service first/mean/late',*[pct(field('service',arm,'call_'+w).mean()) for w in ('first','all','late')])
    for key in ['service','other','band','source','loads','inband_load','changes','attempts']:
        print(key, np.round([field(key,h=h).mean() for h in [None,.25,.5,1]],5))
    def compare(a,b,threshold):
        v=field('service',a)-field('service',b)
        count=int((v>0).sum())
        passed=bool(v.mean()>=threshold and count>=7)
        tests.writerow(base+[a,b,number(v.mean()),number(v.min()),number(v.max()),count,number(threshold),int(passed)])
        return passed
    checks=[compare('live',b,.05) for b in ['snapshot','self','replay','preformed']]
    compare('live',best,0)
    passive=[compare('preformed',b,.05) for b in [best,'shuffle']]
    collateral=(field('other')-field('other','snapshot')).mean()
    dynamic=all(checks) and collateral>=-.02 and field('service').mean()>field('service',best).mean()
    quiet=True
    for win in ['form_late','rest_late']:
        state=[field(k,win=win).mean() for k in ['band','attempts','changes','source','sheet']]
        print(win,np.round(state,6))
        quiet &= state[0]>=.9 and state[2]<.01
    print('noncaller delta',round(collateral,5),'response',dynamic,'quiet',quiet,'passive',all(passive))
    print('source at idle, best fixed',field('source',best,'idle_all').mean())
    print('share in-band during calls',pct(field('inband_load').mean()/field('source').mean()))
    print('share in-band including rests',pct(on*field('inband_load').mean()/(on*field('source').mean()+rest*field('source',win='rest_all').mean())))


if __name__=='__main__':
    with (root/'summary.csv').open('w') as f,(root/'pairs.csv').open('w') as g:
        out=csv.writer(f,lineterminator='\n')
        tests=csv.writer(g,lineterminator='\n')
        out.writerow(['grid','rule','arm','window','h',*metrics,'inband_fraction_of_source'])
        tests.writerow('grid rule test reference mean_gain min_gain max_gain positive_seeds required_gain passes_pair'.split())
        for tag in ['square','triangle']:
            for rule in ['random','balance']:analyse(tag,rule,out,tests)
