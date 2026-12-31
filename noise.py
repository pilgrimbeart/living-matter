"""One-second paired trials. Replay the partner's conductance, never its voltage."""
import csv
import numpy as np
from supply import Trial, pairs
from cell import OFF, ON


def drive(t, levels, fixed=-1, tape=None, probe=-1, load=25e-6):
    state = t.initial.copy()
    n = 1000000//t.us
    volts = np.empty((n,2))
    out = np.empty_like(volts)
    for k,v in enumerate(levels):
        sl = slice(k*n//len(levels),(k+1)*n//len(levels))
        out[sl] = t.advance(state,v,1000//len(levels),fixed,
                            tape=None if tape is None else tape[sl],volts=volts[sl],
                            probe=probe if 5<=k<15 else -1,extra_g=load)
    heat = (volts**2*(OFF+(ON-OFF)*out)).sum(0)*t.us*1e-6
    return out, heat, state


def bins(trace,us):
    events = np.diff(trace,prepend=trace[0])>0
    return events.reshape(100,-1).sum(1)


def tapes(trace,us):
    yield 'exact',trace
    yield 'shift250',np.roll(trace,250000//us)
    means = np.repeat(trace.reshape(100,-1).mean(1),10000//us)
    yield 'mean10',means
    yield 'late10',np.roll(means,10000//us)
    yield 'shift450',np.roll(trace,450000//us)


def experiment(t,seed,noise,writer,controls=tapes):
    levels = np.random.default_rng(noise).uniform(2.94,3.06,20)
    live,heat,end = drive(t,levels)
    records = {}
    for i in (0,1):
        j = 1-i
        for mode,tape in controls(live[:,j],t.us):
            assert abs(tape.mean()-live[:,j].mean())<1e-12
            out,h,state = drive(t,levels,j,tape)
            if mode=='exact':
                assert np.array_equal(state,end) and np.array_equal(out,live)
            z = out[:,i]
            counts = bins(z,t.us)
            blocks = z.reshape(100,-1)
            off = (blocks.max(1)==0).sum()
            on = (blocks.min(1)==1).sum()
            writer.writerow([seed,noise,t.us,i,mode,(counts>0).sum(),off,on,
                             counts.sum(),round(h[j]*1e6,5),round(heat[j]*1e6,5)])
            records[i,mode] = (counts,blocks.mean(1))
    return levels,records


def batch(file,seeds=(401,),steps=(100,),controls=tapes):
    with open(file,'w',buffering=1) as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('sheet noise us target mode active_bins all_off all_on closures partner_uJ live_partner_uJ'.split())
        for us in steps:
            for seed in pairs:
                t = Trial(seed,us)
                for noise in seeds:
                    experiment(t,seed,noise,writer,controls)


if __name__ == '__main__':
    batch('studies/noise.csv',range(401,410))
    batch('studies/noise-fine.csv',range(401,404),(50,))
