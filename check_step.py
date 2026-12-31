"""Cross-check the C update against independent link sums and energy balance."""
from supply import Trial, np, free, contact, C
from sheet import R, ON, OFF


def check():
    t = Trial(17)
    assert np.allclose(t.duty,[.707,.8],atol=.002)
    for fixed,duty,probe in [(-1,None,-1),(1,.8,-1),(1,-1,-1),(0,-4,-1),
                             (1,.4,0),(0,1.,1),(-1,None,0),(-1,None,1)]:
        sheet = t.initial.copy()
        dt = t.us*1e-6
        for source in (2.93,3.01):
            for _ in range(50):
                v,s = sheet.copy()
                v[contact] = source
                if fixed>=0:
                    i = t.sites[fixed]
                    z = v.flat[i]/t.high.flat[i]
                    s.flat[i] = duty if duty>=0 else np.clip(.5-duty*100*(z-.995),0,1)
                g = OFF+(ON-OFF)*s
                if probe>=0:
                    g.flat[t.sites[probe]] += 25e-6
                currents = np.zeros_like(v)
                link_loss = 0.
                for axis in (0,1):
                    diff = np.diff(v,axis=axis)
                    link_loss += np.sum(diff**2)/R
                    currents += np.diff(diff,axis=axis,prepend=0.,append=0.)/R
                net = currents-g*v
                expected = v+dt/C*net*free
                expected_on = (expected>=t.high) | ((s>0)&(expected>.99*t.high))
                tape = np.array([duty]) if probe>=0 and fixed>=0 else None
                t.advance(sheet,source,.1,fixed,duty,tape=tape,probe=probe,extra_g=25e-6)
                np.testing.assert_allclose(sheet[0],expected,atol=1e-13,rtol=0)
                np.testing.assert_array_equal(sheet[1][free],expected_on[free])
                delivered = -source*currents[contact].sum()*dt
                heat = (link_loss+(g*v*v)[free].sum())*dt
                stored = C/2*(sheet[0]**2-v**2)[free].sum()
                correction = C/2*((sheet[0]-v)**2)[free].sum()
                assert abs(delivered-heat-stored+correction)<1e-16
    print('800 transitions and energy balances passed')


if __name__ == '__main__':
    check()
