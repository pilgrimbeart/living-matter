"""Compare the same static loads at two widely separated DC settings."""
from supply import Trial, sustained, np

ends = {17:(2930,3010),23:(3000,3095)}


def extremes(seed,us=100):
    t = Trial(seed,us)
    for mv in ends[seed]:
        log = t.test(mv,2000)
        print(seed,mv,'2s',sustained(log,us).astype(int),
              log[-100000//us:].mean(0),flush=True)
        for target in (0,1):
            good = []
            for n in range(21):
                log = t.advance(t.initial.copy(),mv/1000,500,1-target,n/20)
                if sustained(log,us)[target]:
                    good.append(n*5)
            print(seed,mv,target,good,flush=True)


if __name__ == '__main__':
    for seed in ends:
        extremes(seed)
