"""Audit saved trial tables, intervention references and full-sheet animations."""
from uniform import *
from PIL import Image


def table(name,n):
    with (root/(name+'.csv')).open() as f:rows=list(csv.DictReader(f))
    assert len(rows)==n
    return rows


if __name__=='__main__':
    rows=table('uniform',468)
    def key(r):return tuple(r[k] for k in ['challenge','loss','link','seed'])
    ref={key(r):r for r in rows}
    assert len(ref)==len(rows)
    for r in rows:
        assert abs(float(r['input'])-float(r['dissipated'])-float(r['rate'])-
                   (float(r['end'])-float(r['start']))/480)<3e-9
    for r in table('uniform_controls',336):
        if r['mode'] in ['translate','live']:assert r['rate']==ref[key(r)]['rate']
    for r in table('uniform_check',120):
        if r['size']=='32':
            assert abs(float(r['rate'])-float(ref['steady','70',r['link'],r['seed']]['rate']))<1e-8
    gates=table('gates',288)
    for r in gates:
        val=lambda k:float(r[k])
        assert abs(val('refused')-val('redirected')-val('unadmitted'))<1e-10
        assert abs(val('offered')-sum(val(k) for k in ['unadmitted','dissipated','switched','storage_change']))<1e-10
    for r in table('binary',240):
        if r['size']=='32' and r['start']=='wide' and r['mode'] in ['live','isolated']:
            link='standard' if r['mode']=='live' else 'isolated'
            g=next(g for g in gates if g['seed']==r['seed'] and g['challenge']=='steady' and g['gate']=='binary' and g['link']==link)
            assert abs(float(r['rate'])-float(g['switched']))<1e-10
    for name in ['uniform','gate']:
        with Image.open(root/(name+'.gif')) as a:
            assert a.n_frames>50 and a.info['loop']==0
            a.seek(a.n_frames-1)
            a.load()
    print('All ledgers, references and movies passed')
