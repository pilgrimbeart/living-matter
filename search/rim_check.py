"""Cross-check compiled integrator against the NumPy equations and inspect published sweeps."""
import csv
from rim import prepare, advance, np, root, levels, names
from rim_extra import arms, powers
from PIL import Image


def check():
    s=prepare(.1)[[0,1,2,-1]]
    for mode in range(3):
        v=s.copy()
        p=np.linspace(.52,1,400).reshape(20,20)
        def rate(a):
            x,q,z=a.transpose(1,0,2,3)
            u=p-.33*z
            lap=sum(np.roll(z,i,j) for i in [-1,1] for j in [1,2])-4*z
            return np.stack((np.clip(4*(u-.52*q-.2),0,1)-x,
                   (np.clip(4*(1-u-.52*x-.2),0,1)-q)/1.7,
                   ((x-z)/7+.24*lap*(mode==0))*(mode!=2)),axis=1)
        for _ in range(20):
            a=rate(v)
            b=rate(v+.05*a)
            c=rate(v+.05*b)
            d=rate(v+.1*c)
            v+=.1/6*(a+2*b+2*c+d)
        compiled=s.copy()
        advance(compiled,p,2,.1,mode)
        np.testing.assert_allclose(compiled,v,atol=1e-12,rtol=0)

    for file,n in [('rim',len(names)*len(levels)*4),('rim_extra',len(arms)*len(powers))]:
        with (root/(file+'.csv')).open() as f:
            rows=list(csv.DictReader(f))
        assert len(rows)==2*n
        for a,b in zip(rows[:n],rows[n:]):
            assert a['dt']=='0.1' and b['dt']=='0.05'
            assert a['arm']==b['arm'] and a['power']==b['power']
            if file=='rim_extra':
                assert a['mask']==b['mask']
            elif a['condition']=='live':
                for k in ['fraction','centre','final_inside','final_all']:
                    assert a[k]==b[k],(k,a,b)
    for name in ['rim','rim-strong','rim-heat']:
        with Image.open(root/(name+'.gif')) as im:
            assert im.n_frames>=80 and im.info['loop']==0
            im.seek(im.n_frames-1)
            im.load()
    print('Integrator, live counts, follow-up masks and GIFs passed')


if __name__=='__main__':check()
