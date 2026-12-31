#include <algorithm>
#include <array>
using Field=std::array<double,1200>;
static void rate(const double* v,const double* u,Field& f,int mode){
    for(int i=0;i<400;++i){
        double x=v[i], q=v[i+400];
        auto z=v+800;
        double w=u[i]-.33*z[i];
        f[i]=std::clamp(4*(w-.52*q-.20),0.,1.)-x;
        f[i+400]=(std::clamp(4*(1-w-.52*x-.20),0.,1.)-q)/1.7;
        double lap=z[i%20==0?i+19:i-1]+z[i%20==19?i-19:i+1]+z[(i+20)%400]+z[(i+380)%400]-4*z[i];
        f[i+800]=mode==2?0.:(x-z[i])/7+(mode==1?0.:.24*lap);
    }
}
extern "C" void advance(double* s,const double* u,double* peak,int n,int steps,double dt,int mode){
    Field a,b,c,d,tmp;
    for(int k=0;k<n;++k, s+=1200,u+=400,peak+=400){
        for(int t=0;t<steps;++t){
            rate(s,u,a,mode);
            for(int i=0;i<1200;++i)tmp[i]=s[i]+dt*.5*a[i];
            rate(tmp.data(),u,b,mode);
            for(int i=0;i<1200;++i)tmp[i]=s[i]+dt*.5*b[i];
            rate(tmp.data(),u,c,mode);
            for(int i=0;i<1200;++i)tmp[i]=s[i]+dt*c[i];
            rate(tmp.data(),u,d,mode);
            for(int i=0;i<1200;++i)s[i]+=dt/6*(a[i]+2*b[i]+2*c[i]+d[i]);
            for(int i=0;i<400;++i)peak[i]=std::max(peak[i],s[i]);
        }
    }
}
