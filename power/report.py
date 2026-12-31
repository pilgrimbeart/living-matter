import csv
import numpy as np
from run import root
rows=list(csv.DictReader((root/'results.csv').open()))
assert len(rows)==1080
groups={}
for r in rows:
    if r['window']=='120':
        key=tuple(r[k] for k in ('stage','rule','linked','kind','phase'))
        groups.setdefault(key,[]).append([float(r[k]) for k in 'efficiency participation fairness hot_enabled near far mask cool switches'.split()])
for k,v in groups.items():
    assert len(v)==12
    if k[0] in ['P2','P3'] or k[1]=='bleed' and k[2]=='1':
        refs=[('P2','cut','1','intact','stripe'),('P2','cut','1','holes','stripe')] if k[0]=='P2' else [(k[0],'bleed','0','intact',k[4]),('P2' if k[0]=='P3' else 'P1','cut','1','intact',k[4])]
        diffs=[np.array(v)[:,0]-np.array(groups[j])[:,0] for j in refs]
        print(k,np.round(np.mean(v,0),4),[(round(d.mean(),4),sum(d>0)) for d in diffs])
    else:print(k,round(np.mean(v,0)[0],4))
