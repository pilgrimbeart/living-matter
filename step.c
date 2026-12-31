// Fast synchronous Euler step for the 101 by 101 disc. All inputs in SI.
// The source and rim are set before entry. Their inverse capacitance is zero.
#include <string.h>
#define N 10201
void evolve(int steps, double dt, double *restrict voltage, double *restrict state,
            const double *restrict high, const double *restrict inv_c,
            int a, int b, int fixed, double duty, double *restrict log,
            const double *restrict tape, double *restrict volts,
            int probe, double extra_g) {
    double tmp[N];
    memcpy(tmp, voltage, sizeof tmp);
    double *v = voltage, *next = tmp;
    for (int k=0; k<steps; k++) {
        if (tape) state[fixed]=tape[k];
        else if (fixed>=0) {
            double fraction = (v[fixed]/high[fixed]-.99)*100.;
            if (duty < -1) fraction = .5 + (-duty)*(fraction-.5);
            state[fixed] = duty>=0 ? duty : (fraction<0 ? 0 : (fraction>1 ? 1 : fraction));
        }
        volts[2*k]=v[a];
        volts[2*k+1]=v[b];
        log[2*k]=state[a];
        log[2*k+1]=state[b];
        for (int i=101; i<N-101; i++) {
            double sum=(v[i-101]+v[i+101])+(v[i-1]+v[i+1]);
            double g=1e-7 + state[i]*(50e-6-1e-7);
            double w=v[i]+(dt*inv_c[i])*((sum-4*v[i])/1000.-g*v[i]);
            next[i]=w;
            state[i]=(w>=high[i]) | ((state[i]>0) & (w>.99*high[i]));
        }
        if (probe>=0) {
            next[probe] -= dt*inv_c[probe]*extra_g*v[probe];
            double w=next[probe];
            state[probe]=(w>=high[probe]) | (log[2*k+(probe==b)]>0 && w>.99*high[probe]);
        }
        double *p=v; v=next; next=p;
    }
    if (v!=voltage) memcpy(voltage,v,sizeof tmp);
}
