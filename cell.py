"""One switched RC node. All electrical quantities in SI."""
import numpy as np

C, R, OFF, ON = 1e-6, 1000., 1e-7, 50e-6


def single(source, dt=1e-5):
    rs = 10*R
    voltage = supplied = heat = 0.
    closed = False
    rows = []
    for k in range(round(.12/dt)+1):
        rows.append((k*dt, voltage, closed))
        if k == round(.12/dt):
            break
        current = (source-voltage)/rs
        g = ON if closed else OFF
        supplied += source*current*dt
        heat += (current**2*rs + g*voltage**2)*dt
        voltage += dt*(current-g*voltage)/C
        closed = voltage > .9 if closed else voltage >= 1
    return np.array(rows), (supplied-heat-C*voltage**2/2)/supplied


if __name__ == '__main__':
    for s in (.8, 1.15, 1.6):
        for step in (1e-5, 5e-6):
            a, err = single(s, step)
            print(s, step, a[-1], a[1:,0][np.diff(a[:,2])>0], err)
