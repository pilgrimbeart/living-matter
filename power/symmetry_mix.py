"""Diagnostic copies with identical distributions, perturbed spatial relationships."""
from symmetry_geometry import trial,np,root,csv
with (root/'symmetry_mix.csv').open('w',buffering=1) as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('topology control seed first30 last240 whole'.split())
    for tri in [False,True]:
        for control in ['intact','translate','once','mix']:
            history=[]
            list(trial(32,tri,True,control=control,history=history))
            rates=np.array(history)
            if control=='intact':ref=rates
            if control=='translate':assert np.array_equal(ref,rates)
            table=np.array([rates[:30].mean(0),rates[-240:].mean(0),rates.mean(0)])
            for j,s in enumerate(range(301,313)):out.writerow(['triangle' if tri else 'square',control,s,*table[:,j]])
            print(tri,control,table.mean(1),flush=True)
