// Direct AC/DC comparison on the original plate. Inputs are held 100 microseconds.
#include <algorithm>
#include <vector>
#include <cmath>
using namespace std;
extern "C" void voltage(const double* drive,const double* threshold,const int* kind,
                         int sub, int linked, int* hits, double* ledger, double* peak){
    const int N=10201;
    double dt=.0001/sub;
    vector<double> v(N),next(N);
    vector<int> on(N);
    for(int k=0;k<10000;k++) for(int p=0;p<sub;p++){
        double vs=drive[k];
        for(int i=101;i<N-101;i++) if(kind[i]==1){
            double x=v[i],g=on[i]?50e-6:1e-7;
            double out=0;
            if(linked)for(int j:{i-101,i+101,i-1,i+1}) if(kind[j]!=2)out+=(x-v[j])*.001;
            double in=(vs-x)*1e-5;
            double dv=dt/1.e-6*(in-out-g*x);
            next[i]=x+dv;
            ledger[0]+=dt*vs*in;
            ledger[1]+=dt*(vs-x)*in;
            ledger[2]+=dt*x*out;
            ledger[3]+=dt*g*x*x;
            ledger[4]+=.5e-6*dv*dv;
            if(!on[i] && next[i]>=threshold[i])hits[(k/100)*N+i]++;
            on[i]=next[i]>=threshold[i] || (on[i] && next[i]>.99*threshold[i]);
            peak[k/100]=max(peak[k/100],next[i]);
        }
        v.swap(next);
    }
    for(double x:v)ledger[5]+=.5e-6*x*x;
}
