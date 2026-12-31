"""Accounting by actual activity, plus the registered negative-result check."""
from uniform import *


def plateau(e,link):
    halves=np.zeros((2,*e.shape))
    heat=np.zeros_like(e)
    flow=np.zeros_like(e)
    for i in range(720):
        e,f,l,v=step(e,1.35,70,link)
        if i>=240:
            halves[(i-240)//240]+=f
            heat+=l
            flow+=v
    a,b=halves/240
    r=(a+b)/2
    roles=(sd(a)>=.08)&(sd(b)>=.08)&(corr(a,b)>=.7)&(corr(r,heat)<=-.7)
    return e,r,flow/480,heat/480,roles


def masked(v,m):
    return v[m].mean() if m.any() else ''


if __name__=='__main__':
    with (root/'uniform_check.csv').open('w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('size initial link plateau seed rate roles silent active_above_half silent_import silent_loss others_import retained'.split())
        for n,start in [(32,'wide'),(64,'wide'),(64,'tiny')]:
            seeds=range(1,13) if n==32 else range(101,113)
            init=np.stack([np.random.default_rng(s).random((n,n)) for s in seeds])
            if start=='tiny':init=.5+.002*(init-.5)
            for link in ['isolated','standard']:
                e=init.copy()
                for period in range(1,2 if n==32 else 3):
                    if period==2:
                        for i in range(120):e=step(e,.60,70,link)[0]
                    e,r,flow,heat,roles=plateau(e,link)
                    if period==1:original=r==0
                    for j,s in enumerate(seeds):
                        m=r[j]==0
                        out.writerow([n,start,link,period,s,r[j].mean(),int(roles[j]),m.sum(),(r[j]>.5).sum(),
                                      masked(flow[j],m),masked(heat[j],m),masked(flow[j],~m),
                                      masked(m,original[j]) if period==2 else ''])
                    print(n,start,link,period,mean(r).mean(),roles.sum(),(r==0).sum(),(r>.5).sum(),masked(flow,r==0),flush=True)
