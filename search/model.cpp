// Dimensionless local models. The driver supplies stimulus arrays and initial states.
// No cell reads the global clock, coordinates, flags, scores or other trials.
#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
static double sat(double v) {return clamp(v,0.,1.);}
struct Site {
    double x,q,z=0,w=0,dx=0,dq=0,dz=0,dw=0,flow=0,rx=0,ry=0;
    bool closed=false;
    int right,down;
};
// mode 0 isolated, 1 live, 2 ablate coupling-specific term
extern "C" int simulate(int n,int a,int b,int mode,int sub,const double* init,
                       const double* input,float* trace) {
    const double dt=.1/sub;
    int size=n*n;
    vector<Site> p(size);
    for(int i=0;i<size;i++){
        Site &s=p[i]; s.x=init[i]; s.q=init[i+size];
        s.right=(i%n==n-1)?i+1-n:i+1;
        s.down=(i+n)%size;
        if(a==1)s.z=s.x;
        if(a==4)s.z=1;
    }
    for(int t=0;t<2000;t++){
        // Post-screen interventions only. Mode 3 cuts exchange, 4 resets one
        // active site, 5 resets all active sites. The thermal store survives.
        if(mode==6 && t==1200){ mode=0; for(auto &s:p){s.flow=0; if(a==2)s.z=0;} }
        if(t==1200 && mode>=3){
            if(mode==3){
                mode=0;
                for(auto &s:p)s.flow=0;
            }else{
                for(auto &s:p)if(s.x>.5){
                    s.x=0; s.q=(b==2 ? 0 : 1);
                    if(mode==4)break;
                }
            }
        }
        for(int iter=0;iter<sub;iter++){
            if(mode){
                for(auto &s:p) s.flow=0;
                for(auto &s:p) for(int j:{s.right,s.down}){
                    auto &v=p[j];
                    double d=v.x-s.x,e=v.z-s.z,f=0;
                    switch(a){
                      case 0: f=mode==2?0:.32*d;break;
                      case 1: f=mode==2?0:.36*(d-e);break;
                      case 2: f=mode==2?0:.30*d;break;
                      case 3: f=mode==2?0:.24*e;break;
                      case 4: f=mode==2?0:.23*e;break;
                      case 5: f=(.025+(mode==2?0:1.1*d*d))*d;break;
                      case 6:{
                        double &r=j==s.right?s.rx:s.ry;
                        f=(.025+(mode==2?0:.65*r))*d;
                        r+=dt*(s.x*v.x-r)/12;
                        break;
                      }
                      case 7:f=mode==2?0:.48*e;break;
                    }
                    s.flow+=f; v.flow-=f;
                }
            }
            for(int i=0;i<size;i++){
                Site &s=p[i];
                double x=s.x,q=s.q,z=s.z,u=input[t*size+i],f=s.flow,external=0;
                switch(a){
                  case 0:case 5:case 6:external=f;break;
                  case 1:s.dz=(x-z)/1.8;external=f;break;
                  case 2:s.dz=f-.48*z;external=z;break;
                  case 3:s.dz=(x-z)/7+f;u-=.33*z;break;
                  case 4:s.dz=(1-z)/5-.24*x*z+f;u*=z;break;
                  case 7:s.dz=s.w;s.dw=x-.55*z-.52*s.w+f;u+=.22*(x-.55*z);break;
                }
                double target=0;
                switch(b){
                  case 0:{
                    double h=u-.39*x;
                    if(h>.42)s.closed=true;
                    if(h<.28)s.closed=false;
                    target=s.closed;break;
                  }
                  case 1:s.dq=(x-q)/3.2;target=sat(5*(u+.55*x-.72*q-.33));break;
                  case 2:s.dq=(x-q)/9;target=sat(4*(u+.42*q-.56));break;
                  case 3:s.dq=(x-q)/5;target=sat(6*(u-.56*q-.21));break;
                  case 4:target=sat(1-10*(u-.52)*(u-.52));break;
                  case 5:s.dq=(sat(4*(1-u-.52*x-.20))-q)/1.7;
                         target=sat(4*(u-.52*q-.20));break;
                  case 6:s.dq=(x*x-q)/8;target=sat(5*(u/(1+1.6*q)-.25));break;
                  case 7:if(q>.61)s.closed=true;
                         if(q<.24)s.closed=false;
                         s.dq=.55*max(u,0.)*(1-q)-.085*q-.95*s.closed*q;
                         target=s.closed;break;
                }
                s.dx=target-x+external;
            }
            for(auto &s:p){
                s.x=sat(s.x+dt*s.dx);s.q=sat(s.q+dt*s.dq);
                s.z+=dt*s.dz;s.w+=dt*s.dw;
                if(!isfinite(s.x+s.q+s.z+s.w)||abs(s.z)>100)return 1;
            }
        }
        for(int i=0;i<size;i++)trace[t*size+i]=p[i].x;
    }
    return 0;
}
