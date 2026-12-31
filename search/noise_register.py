"""Append-only extension of round one, without changing its registered IDs."""
import csv
from register import couplings,cells,out

with (out/'noise.csv').open('w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['id','coupling','cell','environment','expectation','flag','control'])
    for a,(an,ap,cut) in enumerate(couplings):
        for b,(bn,bp) in enumerate(cells):
            writer.writerow([513+8*a+b,an,bn,'Broadband AC alone',
                f'Expect {bp} as fast power variations average out. With neighbours, {ap}.',
                'Spatial contrast W, rescue R or >0.25 more cycling than both power controls',
                'Equal-energy DC, narrow band, isolation, then '+cut])
