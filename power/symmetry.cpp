#include <algorithm>
#include <array>
#include <cmath>
#include <vector>

// Update all admission decisions before any exchange. Arrays are owned by Python.
extern "C" int evolve(int n,int steps,int rule,int linked,double* e,double* b,
                      double* power,double* obs,double* counts,unsigned char* movie,int film){
  int N=n*n;
  std::vector<std::array<int,4>> nb(N);
  std::vector<double> next(N),a(N);
  std::vector<int> gate(N);
  for(int i=0;i<N;i++)nb[i]={i%n?i-1:i+n-1,i%n==n-1?i-n+1:i+1,i<n?i+N-n:i-n,i>=N-n?i+n-N:i+n};
  auto avg=[&](const double* z,int i){
    auto [l,r,u,d]=nb[i];
    return .25*(z[l]+z[r]+z[u]+z[d]);
  };
  for(int t=0;t<steps;t++){
    double p=power[t];
    for(int i=0;i<N;i++){
      double delta=avg(e,i)-e[i],v=0;
      auto [l,r,u,d]=nb[i];
      if(rule==1)v=2*delta;
      if(rule==2)v=1.6*b[i]+delta;
      if(rule==3)v=1.3*b[i]-.5*avg(b,i)+delta;
      v=std::clamp(v,-.15,.15);
      if(rule==4 && e[i]>std::max({e[l],e[r],e[u],e[d]})+1e-12)v=-.35;
      if(rule==5 && e[i]<std::min({e[l],e[r],e[u],e[d]})-1e-12)v=.35;
      next[i]=v;
      gate[i]=(e[i]+p<=2.1+v+1e-12);
      a[i]=e[i]+gate[i]*p;
    }
    double paid=0,edges=0,total=0,sq=0,err=0,lost=0,rejected=0;
    for(int i=0;i<N;i++){
      double x=a[i]+(linked?.72*(avg(a.data(),i)-a[i]):0.);
      int over=x>2.1+1e-12,fire=(x>=1-1e-12 && !over);
      double left=std::max(0.,x-fire),loss=left*(over?.70:.03);
      loss+=std::max(0.,left-loss-4.);
      double z=left-loss;
      if(!(z>=-1e-12 && z<=4+1e-12))return -1;
      err+=a[i]-z-fire-loss;
      paid+=fire; counts[i]+=fire; lost+=loss; rejected+=p*(1-gate[i]);
      edges+=(gate[i]!=gate[nb[i][1]])+(gate[i]!=gate[nb[i][3]]);
      total+=z; sq+=z*z;
      if(film)movie[t*N+i]=fire+2*gate[i];
      e[i]=z; b[i]=next[i];
    }
    if(std::abs(err)>1e-8)return t+1;
    obs[0]=paid/N;obs[1]=edges/(2*N);obs[2]=std::sqrt(std::max(0.,sq/N-(total/N)*(total/N)));
    obs[3]=lost/N;obs[4]=rejected/N;obs[5]=total/N;
    obs+=6;
  }
  return 0;
}
