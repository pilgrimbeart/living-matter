"""Recompute the registered screen and check the published tables and animations."""
import csv
from PIL import Image
from critic import assess
from experiment import root
from voltage import test, drives


def rows(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


if __name__ == '__main__':
    expected=[f'{i:03}' for i in range(1,577)]
    for table in (rows('predictions')+rows('noise'),rows('results')):
        assert [r['id'] for r in table]==expected
    for r in rows('results')+rows('checks'):
        data,_=assess(int(r['id']),int(r['seed']),int(r['sub']))
        assert {k:str(v) for k,v in data.items()}=={k:v for k,v in r.items() if v},r
    for r in rows('voltage'):
        h,en,peak=test(drives(int(r['seed']))[r['waveform']],100//int(r['us']))
        assert int(r['closures'])==h.sum() and abs(en[0]-float(r['input_J']))<1e-8,r
    shapes=[r for r in rows('rk') if float(r['background'])==.52]
    assert len(shapes)==24 and all(int(r['mismatch'])==0 for r in shapes)
    for name in ['heat','small','outline','electric']+[f'grid-{i}' for i in range(1,10)]:
        with Image.open(root/(name+'.gif')) as im:
            assert im.n_frames>1 and im.info['loop']==0
            im.seek(im.n_frames-1)
            im.load()
    print('576 cases, 9 confirmations, 16 circuit runs, RK table and 13 GIFs verified')
