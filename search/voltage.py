"""Apply AC to the actual resistive feeds, including their sign."""
import csv
import ctypes as ct
from experiment import root,ac,np,arr
from pathlib import Path
import sys
sys.path.insert(0,str(root.parent))
from sheet import free,contact

integers=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
voltage=ct.CDLL(str(root/'circuit.so')).voltage
voltage.argtypes=[arr,arr,integers,ct.c_int,ct.c_int,integers,arr,arr]
voltage.restype=None
kind=np.ascontiguousarray(free+2*contact,dtype=np.int32)
high=np.random.default_rng(17).uniform(.99,1.01,free.shape)


def drives(seed):
    broad=3*ac(10000,10000,5,4000,np.random.default_rng(seed))
    narrow=3*ac(10000,10000,5,20,np.random.default_rng(seed))
    return {'dc':np.full(10000,3.),'broad':broad,'narrow':narrow,'rectified':abs(broad)}


def test(drive,sub,linked=1):
    hits=np.zeros((100,101,101),np.int32)
    ledger=np.zeros(6)
    peak=np.zeros(100)
    voltage(drive,high,kind,sub,linked,hits,ledger,peak)
    pin,feed,links,switches,err,stored=ledger
    assert abs(pin-feed-links-switches+err-stored)<1e-8
    return hits,ledger,peak


if __name__=='__main__':
    with (root/'voltage.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('seed us waveform mean_V rms_V peak_node_V closures late_closures late_sites input_J feed_J mesh_J switch_J correction_J stored_J'.split())
        for seed in [17,23]:
            for sub in [2,4]:
                for name,v in drives(seed).items():
                    h,en,peak=test(v,sub)
                    if seed==17 and sub==2:
                        np.savez('/tmp/volts_'+name,h=h,peak=peak,v=v)
                    row=[seed,100//sub,name,v.mean(),np.mean(v**2)**.5,peak.max(),h.sum(),h[-20:].sum(),
                         (h[-20:].sum(0)>=2).sum(),*en]
                    out.writerow(row)
                    print(*row[:9],flush=True)
