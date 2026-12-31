import csv
from voltage import test,drives,np,root

with (root/'noise_controls.csv').open('w',buffering=1) as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('seed linked drive mean_V closures late_sites energy_J'.split())
    for seed in [17,23]:
        v=drives(seed)['rectified']
        for linked in [1,0]:
            for label,signal in [('rectified',v),('mean',np.full_like(v,v.mean())),('reversed',v[::-1].copy())]:
                h,en,peak=test(signal,2,linked)
                out.writerow([seed,linked,label,signal.mean(),h.sum(),(h[-20:].sum(0)>=2).sum(),en[0]])
