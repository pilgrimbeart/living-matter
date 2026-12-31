#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
using V=vector<double>;
using I=vector<int>;
const string names[]={"resistance","admission","threshold","refractory","feedback","export","direction"};
const int base[]={4,4,0,0,0,4,4};
const double conduct[]={.02,.06,.10,.14,.18,.195,.21,.225,.24};
struct State{
    V e; I k,delay,last;
    State(V init,int b):e(init),k(e.size(),b),delay(e.size()),last(e.size()){}
};
struct Trial {
    int n,N,seed,f,K;
    V init,power;
    vector<array<int,4>> nb;
    vector<I> moves,history;
    ostringstream log;
    Trial(int n_,int s,int f_,V initial,V p):n(n_),N(n*n),seed(s),f(f_),K(f==3?5:9),init(initial),power(p),nb(N){
        for(int i=0;i<N;i++)nb[i]={i%n?i-1:i+n-1,i%n==n-1?i-n+1:i+1,i<n?i+N-n:i-n,i>=N-n?i+n-N:i+n};
        log<<setprecision(12);
    }
    State run(State v,string mode,int phases=4){
        bool live=mode=="self"||mode=="alone"||mode=="continue";
        bool blind=mode=="blind",linked=mode!="alone";
        mt19937 gen(seed+3000+(phases==1?10000:0)),mix(seed+4000);
        V a(N),net(N),east(N),south(N);
        I block(N),move(N),counts(N),perm(N),offset(N);
        mt19937 gen2(seed+6000);
        iota(perm.begin(),perm.end(),0);
        shuffle(perm.begin(),perm.end(),gen2);
        for(int& x:offset)x=gen2()%16;
        bool stagger=mode=="stagger";
        ofstream film;
        bool movie=seed==1 && (mode=="self"||blind||mode=="random");
        if(movie)film.open("/tmp/wire_"+names[f]+"_"+mode,ios::binary);
        for(int h=0;h<phases;h++){
            fill(counts.begin(),counts.end(),0);
            double paid=0,early=0,late=0,happy=0,updates=0,input=0,loss=0,refused=0;
            double assessments=0;
            double initial=accumulate(v.e.begin(),v.e.end(),0.);
            for(int t=0;t<512;t++){
                double p=phases==1?1.35:power[h*512+t];
                input+=p*N;
                for(int i=0;i<N;i++){
                    double cap=2.1;
                    if(f==1)cap+=.10*(v.k[i]-4);
                    if(f==4)cap+=.05*v.k[i]*v.last[i];
                    bool yes=v.e[i]+p<=cap+1e-12;
                    v.last[i]=yes?1:-1;
                    a[i]=v.e[i]+(yes?p:0.);
                    if(!yes)refused+=p;
                }
                fill(net.begin(),net.end(),0.);
                if(linked)for(int i=0;i<N;i++){
                    for(int dir:{1,3}){
                        int j=nb[i][dir]; double d=.18;
                        if(f==0){
                            double x=conduct[v.k[i]],y=conduct[v.k[j]];
                            d=x==y?x:2*x*y/(x+y);
                        }
                        if(f==5)d+=.0075*(v.k[i]-v.k[j])*(a[i]>a[j]?1:-1);
                        if(f==6)d+=.0075*(v.k[i]+v.k[j]-8)*(dir==1?1:-1);
                        double flow=d*(a[i]-a[j]);
                        (dir==1?east:south)[i]=flow;
                    }
                }
                double err=0;
                for(int i=0;i<N;i++){
                    if(linked)net[i]=(east[nb[i][0]]-east[i])+(south[nb[i][2]]-south[i]);
                    double x=a[i]+net[i];
                    bool over=x>2.1+1e-12;
                    int fire=x>=1+(f==2?.05*v.k[i]:0)-1e-12 && !over && !v.delay[i];
                    v.delay[i]=(fire&&f==3)?v.k[i]:max(0,v.delay[i]-1);
                    double left=max(x-fire,0.);
                    double dissipated=left*(over?.70:.03);
                    dissipated+=max(0.,left-dissipated-4);
                    v.e[i]=left-dissipated;
                    assert(v.e[i]>=-1e-12&&v.e[i]<=4+1e-12);
                    err+=a[i]-v.e[i]-fire-dissipated;
                    counts[i]+=fire;block[i]+=fire;paid+=fire;loss+=dissipated;
                    if(t<128)early+=fire;
                    if(t>=384)late+=fire;
                }
                assert(abs(err)<1e-8);
                if(stagger){
                    for(int i=0;i<N;i++)if((t+1)%16==offset[i]){
                        if(h*512+t+1>=16){
                            assessments++;
                            if(block[i]>=15)happy++;
                            else{
                                int dir=(gen()&1)?1:-1;
                                int x=v.k[i]+dir;
                                v.k[i]=(x<0||x>=K)?v.k[i]-dir:x;
                                updates++;
                            }
                        }
                        block[i]=0;
                    }
                }else if(t%16==15){
                    assessments+=N;
                    if(movie)for(int i=0;i<N;i++){film.put(block[i]);film.put(v.k[i]);}
                    if(blind){
                        move=moves.at(h*32+t/16);
                        shuffle(move.begin(),move.end(),mix);
                    }
                    for(int i=0;i<N;i++){
                        if(block[i]>=15)happy++;
                        if(live)move[i]=block[i]<15?((gen()&1)?1:-1):0;
                        if((live||blind)&&move[i]){
                            int x=v.k[i]+move[i];
                            v.k[i]=(x<0||x>=K)?v.k[i]-move[i]:x;
                            updates++;
                        }
                        block[i]=0;
                    }
                    if(mode=="self"){moves.push_back(move);history.push_back(v.k);}
                    if(mode=="hist"||mode=="replay"||mode=="brief"){
                        const auto& src=history.at(h*32+t/16);
                        if(mode=="hist")shuffle(perm.begin(),perm.end(),gen2);
                        for(int i=0;i<N;i++){
                            int k=mode=="brief"?(h==0&&t<63?src[i]:base[f]):src[perm[i]];
                            updates+=(v.k[i]!=k);
                            v.k[i]=k;
                        }
                    }
                }
            }
            double end=accumulate(v.e.begin(),v.e.end(),0.);
            double scale=512.*N;
            assert(abs((initial+input-refused-paid-loss-end)/scale)<1e-8);
            double sq=inner_product(counts.begin(),counts.end(),counts.begin(),0.);
            log<<n<<','<<seed<<','<<names[f]<<','<<mode<<','<<h+1<<','<<paid/scale<<','<<early*4/scale<<','<<late*4/scale<<','<<happy/assessments<<','<<updates/assessments<<','<<(sq?paid*paid/(N*sq):0)<<','<<input/scale<<','<<refused/scale<<','<<loss/scale<<','<<(end-initial)/scale;
            for(int i=0;i<9;i++)log<<','<<count(v.k.begin(),v.k.end(),i);
            log<<'\n';
        }
        return v;
    }
    void test(int controls){
        State start(init,base[f]);
        State learned=run(start,"self");
        if(controls==2){
            for(auto mode:{"hist","replay","brief","stagger"})run(start,mode);
            return;
        }
        run(start,"blind");
        run(start,"alone");
        mt19937 gen(seed+5000);
        State rnd=start;
        for(auto& k:rnd.k)k=uniform_int_distribution<int>(0,K-1)(gen);
        run(rnd,"random");
        for(int k=0;k<K;k++)run(State(init,k),"fixed"+to_string(k));
        if(!controls)return;
        run(learned,"continue",1);
        State frozen=run(learned,"freeze",1);
        State fresh=start;fresh.k=learned.k;
        run(fresh,"fresh",1);
        I perm(N);iota(perm.begin(),perm.end(),0);shuffle(perm.begin(),perm.end(),gen);
        State shuffled=learned,all=learned,translated=learned;
        auto shift=[&](int i){return (i/n+7)%n*n+(i%n+11)%n;};
        for(int i=0;i<N;i++){
            int j=perm[i],z=shift(i);
            fresh.k[i]=shuffled.k[i]=all.k[i]=learned.k[j];
            all.e[i]=learned.e[j];all.delay[i]=learned.delay[j];all.last[i]=learned.last[j];
            translated.k[i]=learned.k[z];translated.e[i]=learned.e[z];
            translated.delay[i]=learned.delay[z];translated.last[i]=learned.last[z];
        }
        run(shuffled,"shuffle",1);run(all,"whole",1);run(fresh,"fresh_shuffle",1);
        State tr=run(translated,"translate",1);
        for(int i=0;i<N;i++)assert(tr.e[i]==frozen.e[shift(i)]);
    }
};
int main(int argc,char** argv){
    assert(argc>=4);
    int n=stoi(argv[1]);
    ifstream in("/tmp/wire_input"+to_string(n),ios::binary);
    vector<V> states(12,V(n*n)),powers(12,V(2048));
    for(int s=0;s<12;s++){
        in.read((char*)states[s].data(),n*n*sizeof(double));
        in.read((char*)powers[s].data(),2048*sizeof(double));
    }
    assert(in.good());
    cout<<"size,seed,family,mode,phase,rate,early,late,happy,adjust,fairness,input,refused,lost,delta,k0,k1,k2,k3,k4,k5,k6,k7,k8\n";
    for(int a=3;a<argc;a++){
        int f=stoi(argv[a]);
        vector<string> lines(12);
        #pragma omp parallel for schedule(static)
        for(int s=0;s<12;s++){
            Trial trial(n,s+(n==32?1:101),f,states[s],powers[s]);
            trial.test(stoi(argv[2]));
            lines[s]=trial.log.str();
        }
        for(auto& line:lines)cout<<line;
        cout.flush(); cerr<<names[f]<<" complete\n";
    }
}
