"""Supply admission. All energy flows in the ledger are per site per step."""
from uniform import *
gates=['forced','binary','limit','route']


def neighbours(a):
    return sum(np.roll(a,k,ax) for ax in axes for k in (-1,1))


def gate_step(e,p,gate,link):
    room=np.maximum(2.1-e,0)
    if gate=='forced':refused=np.zeros_like(e)
    elif gate=='binary':refused=np.where(e+p>2.1+1e-12,p,0)
    else:refused=np.maximum(p-room,0)
    local=p-refused
    taken=np.zeros_like(e)
    if gate=='route' and link=='standard':
        taken=np.minimum(neighbours(refused)*.25,np.maximum(0,room-local))
    a=e+local+taken
    if link=='standard':a+=.18*(neighbours(a)-4*a)
    fire=(a>=1-1e-12)&(a<=2.1+1e-12)
    left=np.maximum(0,a-fire)
    lost=left*np.where(a>2.1+1e-12,.70,.03)
    lost+=np.maximum(0,left-lost-4)
    end=left-lost
    assert end.min()>=-1e-12 and end.max()<=4+1e-12
    assert abs((e+p-refused+taken-fire-lost-end).sum(axes)).max()<1e-8
    assert (mean(refused-taken)>=-1e-12).all()
    return end,fire,lost,refused,taken


def run_gate(drive,gate,link,seeds=range(1,13),capture=None):
    e,p=setup(drive,32,seeds)
    totals=np.zeros((4,len(seeds)))
    for t,u in enumerate(p):
        if t==240:start=mean(e)
        e,f,l,r,v=gate_step(e,u,gate,link)
        if capture is not None:capture.append((f[0],l[0],r[0],v[0]))
        if t>=240:totals+=np.array([mean(z) for z in [f,l,r,v]])
    rate,loss,refused,taken=totals/480
    inputs=p[240:,:,0,0].mean(0)
    rejected=refused-taken
    delta=(mean(e)-start)/480
    assert np.max(abs(inputs-rate-loss-rejected-delta))<1e-10
    return [[drive,gate,link,s,*values] for s,values in zip(seeds,zip(inputs,rate,loss,refused,taken,rejected,delta))]


if __name__=='__main__':
    with (root/'uniform.csv').open() as f:
        baseline={(r['challenge'],r['link'],int(r['seed'])):float(r['rate']) for r in csv.DictReader(f) if r['loss']=='70'}
    with (root/'gates.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('challenge gate link seed offered switched dissipated refused redirected unadmitted storage_change'.split())
        for d in drives:
            for g in gates:
                for link in ['isolated','standard']:
                    rows=run_gate(d,g,link)
                    if g=='forced':
                        for row in rows:assert abs(row[5]-baseline[d,link,row[3]])<1e-8
                    out.writerows(rows)
                    print(d,g,link,np.round(np.mean([r[4:] for r in rows],0),5),flush=True)
