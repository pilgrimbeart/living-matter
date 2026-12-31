"""Audit controls and output both overall and phase-specific estimates."""
from wire import *
from PIL import Image


def check(rows):
    for r in rows:
        v=lambda k:float(r[k])
        assert sum(int(r['k'+str(i)]) for i in range(9))==int(r['size'])**2
        assert abs(v('input')-v('refused')-v('rate')-v('lost')-v('delta'))<1e-8
        if r['mode'] in ['self','stagger','alone','continue']:
            assert abs(v('happy')+v('adjust')-1)<1e-9
        assert 0<=v('rate')<=1


def get(rows,family,mode,key='rate'):
    return np.array([float(r[key]) for r in rows if r['family']==family and r['mode']==mode]).reshape(12,-1)


def audit(n,out):
    primary=read('wire' if n==32 else 'wire_replication')
    ctrl=read('wire_controls') if n==32 else primary
    extras=read('wire_extra'+str(n))
    for rows in [primary,ctrl,extras]:check(rows)
    for family in families:
        if not any(r['family']==family for r in primary):continue
        val=lambda m:get(primary,family,m)
        self=val('self')
        assert np.array_equal(get(primary,family,'self','adjust'),get(primary,family,'blind','adjust'))
        fixed=['fixed'+str(i) for i in range(5 if family=='refractory' else 9)]
        for phase in range(5):
            def metric(m):
                x=val(m)
                return x[:,phase-1] if phase else x.mean(1)
            best=max(fixed,key=lambda k:metric(k).mean())
            for m in [best,'random','blind','alone']:
                gap=metric('self')-metric(m)
                out.writerow([n,family,phase,m,metric('self').mean(),metric(m).mean(),gap.mean(),(gap>0).sum()])
        if family not in ['admission','refractory']:continue
        assert np.array_equal(self,get(extras,family,'self'))
        assert np.array_equal(self,get(ctrl,family,'self'))
        for k in range(9):
            def hist(m):return get(extras,family,m,'k'+str(k))
            assert np.array_equal(hist('self'),hist('hist')) and np.array_equal(hist('self'),hist('replay'))
        for m in ['hist','replay','brief','stagger']:
            alt=get(extras,family,m)
            gap=(self-alt).mean(1)
            out.writerow([n,family,0,m,self.mean(),alt.mean(),gap.mean(),(gap>0).sum()])
        for m,j in [('freeze','translate'),('freeze','shuffle'),('freeze','whole'),('fresh','fresh_shuffle'),('freeze','continue')]:
            a,b=get(ctrl,family,m),get(ctrl,family,j)
            if j=='translate':assert np.array_equal(a,b)
            out.writerow([n,family,m,j,a.mean(),b.mean(),(a-b).mean(),(a>b).sum()])


if __name__=='__main__':
    with open('wire_summary.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('size family phase_or_arm comparator rate reference gap positive_pairs'.split())
        for n in [32,64]:audit(n,out)
    for family in ['admission','resistance','refractory']:
        with Image.open('wire_'+family+'.gif') as a:
            assert a.n_frames==128 and a.info['loop']==0
            a.seek(127)
            a.load()
    print('Checks passed')
