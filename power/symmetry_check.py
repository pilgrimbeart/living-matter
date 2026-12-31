"""Off-design runs and independent NumPy check of the memory rule."""
from symmetry import *


def independent(s):
    state,_=start('steady',32,s)
    e,b=[v.copy() for v in state]
    def neighbours(a):
        return sum(np.roll(a,k,axis) for axis in (1,0) for k in (1,-1))*.25
    rates=[]
    for t in range(1680):
        b=np.clip(1.6*b+(neighbours(e)-e),-.15,.15)
        admitted=e+1.35<=2.1+b+1e-12
        z=e+1.35*admitted
        a=.28*z+.72*neighbours(z)
        high=a>2.1+1e-12
        f=(a>=1-1e-12)&~high
        e=np.clip((a-f)*np.where(high,.30,.97),0,4)
        rates.append(f.mean())
        if t==29:
            evolve(state,np.full(30,1.35),2)
            np.testing.assert_allclose(state[0],e,atol=1e-6,rtol=0)
            np.testing.assert_allclose(state[1],b,atol=1e-6,rtol=0)
    return np.mean(rates[-480:])


def run():
    with (root/'symmetry_check.csv').open('w',buffering=1) as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('test rule seed block power rate first second disagreement'.split())
        for s in range(201,213):
            def record(test,i,p,state):
                obs,_,_=evolve(state,np.full(480,p),r)
                out.writerow([test,rules[r],s,i,p,obs[:,0].mean(),obs[:240,0].mean(),obs[240:,0].mean(),obs[:,1].mean()])
            for r in [0,2]:
                for p in (1.05,1.15,1.25,1.35,1.45,1.55,1.65):
                    state,_=start('steady',32,s)
                    evolve(state,np.full(1200,p),r)
                    if r==2 and p==1.35:
                        for j in (0,1):
                            v=[a.copy() for a in state]
                            v[j].fill(0 if j else v[j].mean())
                            record(['equal_energy','zero_bias'][j],1,p,v)
                    record('steady',1,p,state)
                state,_=start('steady',32,s)
                for i,p in enumerate([1.35,.60,1.35,1.55,1.35],1):record('sequence',i,p,state)
            out.writerow(['numpy','memory',s,1,1.35,independent(s),'','',''])


if __name__=='__main__':run()
