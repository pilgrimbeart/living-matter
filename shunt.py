"""Remove hysteresis and switch timing from one neighbour at a time."""
from supply import Trial, sustained, np, pairs


def ramp(seed,us=100):
    t = Trial(seed,us)
    for mv in range(2880,3121,5):
        log = np.column_stack([t.advance(t.initial.copy(),mv/1000,500,1-i,-1)[:,i]
                               for i in (0,1)])
        print(seed,mv,*sustained(log,us).astype(int),flush=True)


if __name__ == '__main__':
    for seed in pairs:
        ramp(seed)


def edges():
    for seed,grid in [(17,[2925,3000,3010]),(23,[2995,3000,3100]),(100,[2930,3000])]:
        for us in (100,50):
            t = Trial(seed,us)
            for mv in grid:
                for slope in (1,4):
                    log = np.column_stack([t.advance(t.initial.copy(),mv/1000,500,1-i,-slope)[:,i]
                                           for i in (0,1)])
                    print(seed,us,mv,slope,*sustained(log,us).astype(int),flush=True)


def recovery():
    t = Trial(23)
    for i in (0,1):
        for v in (3,3.095):
            state = t.initial.copy()
            for source,ms in [(3,100),(v,500)]:
                t.advance(state,source,ms,1-i,-1)
            log = t.advance(state,3,2000,1-i,-1)[:,i]
            print(i,v,'return counts', (np.diff(log,prepend=log[0])>0).reshape(20,-1).sum(1))


def rematch():
    for seed,grid in [(17,[2925,3010]),(23,[2995,3000,3100]),(100,[2930,3000])]:
        for us in (100,50):
            t = Trial(seed,us)
            for mv in grid:
                live = t.advance(t.initial.copy(),mv/1000,500)
                duty = live[-200000//us:].mean(0)
                log = np.column_stack([t.advance(t.initial.copy(),mv/1000,500,1-i,duty[1-i])[:,i]
                                       for i in (0,1)])
                print(seed,us,mv,duty,*sustained(log,us).astype(int),flush=True)
