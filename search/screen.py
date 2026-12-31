"""Serial screen. Persist a row and sampled movie per case, then do confirmations."""
import csv
from pathlib import Path
import numpy as np
from critic import assess
from experiment import root

cache=Path('/tmp/living-screen')
cache.mkdir(exist_ok=True)
fields='id seed sub n mode S L W R core_gain AC isolated raw spread cycle_change history early late first second core recovery patch dc dc_iso narrow narrow_iso'.split()


def batch(name,trials,save=False):
    with (root/name).open('w',buffering=1) as f:
        writer=csv.DictWriter(f,fields,lineterminator='\n')
        writer.writeheader()
        for i,seed,sub in trials:
            row,x=assess(i,seed,sub)
            writer.writerow(row)
            if save:
                frames=(x.reshape(100,20,20,20).mean(1)*255).round().astype('uint8')
                np.save(cache/f'{i:03}.npy',frames)
            if i%32==0:print(name,i,seed,sub,flush=True)


def flagged():
    with (root/'results.csv').open() as f:
        return [int(row['id']) for row in csv.DictReader(f) if int(row['S'])]


if __name__=='__main__':
    batch('results.csv',((i,17,1) for i in range(1,577)),True)
    cases=flagged()
    print('Confirming',len(cases),flush=True)
    batch('checks.csv',((i,s,d) for i in cases for s,d in [(23,1),(71,1),(17,2)]))
