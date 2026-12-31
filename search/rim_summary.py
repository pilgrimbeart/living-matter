import numpy as np
import csv
from rim import root,levels

def means(rows,key):
    return [np.mean([float(r[key]) for r in rows if r['arm'].startswith(name)]) for name in ['rim','gap','scatter','blank']]

if __name__=='__main__':
    rows=list(csv.DictReader((root/'rim.csv').open()))
    assert len(rows)==2024
    for dt in ['0.1','0.05']:
        for cond in ['immediate','live','flat','frozen']:
            part=[r for r in rows if r['dt']==dt and r['condition']==cond]
            main=[r for r in part if r['power'] not in ['0.52','outside']]
            print(dt,cond,'rim gap scatter blank')
            for k in ['fraction','centre','mean_peak','final_inside']:
                print(k,np.round(means(main,k),5))
            if cond=='live' and dt=='0.1':
                for k in ['high_before','x_total','z_total','z_inside']:
                    print(k,np.round(means(main,k),5))
                for u in levels:
                    part2=[r for r in part if r['power']==str(u)]
                    print(u,np.round(means(part2,'fraction'),4),np.round(means(part2,'final_inside'),3))
                print('scatter range',np.ptp([np.mean([float(r['fraction']) for r in main if r['arm']==f'scatter{i}']) for i in range(20)]))
