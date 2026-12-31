"""Reconcile ledgers, confirm adjacency and recheck all registered gain tests."""
from run import csv,np,root,step,initial,hot,roll,conditions
from PIL import Image
from collections import defaultdict

def check():
    data=list(csv.DictReader((root/'results.csv').open()))
    moving=list(csv.DictReader((root/'moving.csv').open()))
    assert len(data)==1080 and len(moving)==540
    bykey=defaultdict(list)
    for row in data:
        if row['window']=='120':
            key=tuple(row[k] for k in ('stage','rule','linked','kind','phase'))
            bykey[key].append(float(row['efficiency']))
        value=lambda k:float(row[k])
        discarded=value('input')+value('start')-value('end')-value('loss')-value('spill')-value('switches')
        if row['kind']=='holes':
            expected=64*1.35*value('window')
            if row['window']=='240':
                e,d=initial()
                j=int(row['seed'])-1
                expected+=e[j,d[j]].sum()
            assert abs(discarded-expected)<1e-6
        else:assert abs(discarded)<1e-6
    assert len(bykey)==45 and all(len(v)==12 for v in bykey.values())
    for i,m in enumerate(moving):
        for j,w in enumerate((240,120)):
            row=data[24*(i//12)+12*j+i%12]
            assert list(row.values())[:6]==list(m.values())[:6]
            assert sum(int(m[str(t)]) for t in range(260-w,241,20))==int(row['switches'])
    def gain(a,b,threshold):
        v=np.array(bykey[a])-bykey[b]
        return v.mean()>=threshold and (v>0).sum()>=10
    for phase in ('0.3','0.8','0.2','1.35','0.5','noise','stripe'):
        stage='P3' if phase=='stripe' else 'P1'
        test=(stage,'bleed','1','intact',phase)
        assert not gain(test,(stage,'bleed','0','intact',phase),.10)
    assert not gain(('P2','cut','1','loads','stripe'),('P2','cut','1','intact','stripe'),.05)
    e,d=initial()
    counts=np.zeros_like(e)
    for t in range(240):
        e,f,*_=step(e,np.where(hot,1.35,.25),'cut',d,True,'loads')
        if t>=120:counts+=f
    active=(counts>0)&hot
    assert active.sum()==11 and (counts[active]==120).all()
    assert np.logical_or.reduce(roll(d))[active].all()
    for name,n in [('stripe',60),('shelter',60),('supply',120)]:
        with Image.open(root/(name+'.gif')) as a:
            assert a.n_frames==n and a.info['loop']==0
            a.seek(n-1)
            a.load()
    print('Ledgers, rolling counts, negative gates, adjacency and animations verified')


if __name__=='__main__':check()
