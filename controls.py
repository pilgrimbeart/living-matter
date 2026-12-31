"""Controlled repeats of the study 7 trial."""
import numpy as np
from resistive import record


def twins(seed,us,freeze):
    h,s,d = record(10,seed,us,True,freeze)
    b,_,z = record(10,seed,us,False,freeze)
    assert np.array_equal(h[:40],b[:40])
    np.savez('/tmp/check%d_%d_%d.npz'%(seed,us,freeze),h=h,s=s,d=d,b=b,z=z)


if __name__ == '__main__':
    twins(17,50,True)
    twins(23,50,False)
    twins(17,25,False)
