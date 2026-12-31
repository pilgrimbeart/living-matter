"""Perturb just the target. Give the replay the right supply but no response to the probe."""
from noise import csv, Trial, pairs, np, drive, bins


def compare(t,noise,load=10e-6):
    levels = np.random.default_rng(noise).uniform(2.94,3.06,20)
    baseline = drive(t,levels)[0]
    for i in (0,1):
        j = 1-i
        live = drive(t,levels,probe=i,load=load)[0]
        replay = drive(t,levels,j,baseline[:,j],probe=i,load=load)[0]
        n = len(live)//4
        assert np.array_equal(live[:n],baseline[:n])
        assert np.array_equal(replay[:n],baseline[:n])
        assert np.array_equal(replay[:,j],baseline[:,j])
        yield i,levels,baseline,live,replay


def batch(path,seeds,us,load=10e-6):
    with open(path,'w',buffering=1) as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('sheet noise us target baseline live replay partner_live partner_replay'.split())
        for s in pairs:
            t = Trial(s,us)
            for seed in seeds:
                for i,_,base,live,replay in compare(t,seed,load):
                    n = len(live)//4
                    counts = [(bins(z[:,i],us)[25:75]>0).sum() for z in (base,live,replay)]
                    duty = [round(z[n:3*n,1-i].mean(),5) for z in (live,replay)]
                    writer.writerow([s,seed,us,i,*counts,*duty])


if __name__ == '__main__':
    batch("studies/probe25.csv",range(401,404),100,25e-6)
    batch("studies/probe10.csv",range(401,410),100)
    batch("studies/probe10-fine.csv",range(401,404),50)
