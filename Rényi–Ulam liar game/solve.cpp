// DRX-000116 THREE-34/38. g(r,n,a) is consumed leaves or >2^r on failure.
// All search hints are clamped, checked by exact predicates and bracketed.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <chrono>
#include <cassert>
using namespace std;
using I=int64_t;
using U=uint64_t;
constexpr int bits=20;
struct Slot{U key; I val;};
vector<Slot> cache(1ULL<<bits);
I cap[31]={1}, misses=0;
template<class Predicate> I last(I lo,I hi,I hint,Predicate fits){
    // lo feasible; hi inclusive upper bound
    if(lo==hi)return lo;
    I p=clamp(hint,lo+1,hi);
    if(fits(p)){
        lo=p;
        for(I d=1;lo<hi;d*=2){
            I x=min(hi,p+d);
            if(!fits(x)){hi=x-1;break;}
            lo=x;
        }
    }else{
        hi=p-1;
        for(I d=1;lo<hi;d*=2){
            I x=max(lo,p-d);
            if(fits(x)){lo=x;break;}
            hi=x-1;
        }
    }
    while(lo<hi){
        I x=(lo+hi+1)/2;
        if(fits(x))lo=x;else hi=x-1;
    }
    return lo;
}
I g(int r,I n,I a);
I split(int r,I n,I a){
    I H=1LL<<(r-1);
    assert(r>=2 && H>a+n);
    I upper=min({n-1,cap[r-1],(H-a-n)/(r-1)});
    return last(0,upper,(H-a-n)*1000/(1000*(r-1)+2339),
                [=](I i){return g(r-1,i,a)+n-i<=H;});
}
I g(int r,I n,I a){
    if(!n||!r)return a+n;
    I Q=1LL<<r,H=Q/2;
    if(n>cap[r]||a+(r+1)*n>Q)return Q+1;
    if(a+n>=H)return H+g(r-1,n,a+n-H);
    U key=(1ULL<<(2*r))|(U(n)<<r)|U(a);
    auto &e=cache[((key^(key>>19))*11400714819323198485ULL)>>(64-bits)];
    if(e.key==key)return e.val;
    ++misses;
    I w=(a+r*n<=H)?g(r-1,n,a):H+1;
    I out;
    if(w<=H)out=w+n;
    else{
        I i=split(r,n,a);
        out=H+g(r-1,n-i,i);
    }
    e={key,out};
    return out;
}
void compute(){
    for(int r=1;r<=30;r++){
        I H=1LL<<(r-1);
        auto ok=[=](I n){return g(r-1,(n+1)/2,0)+n/2<=H;};
        misses=0;
        auto start=chrono::steady_clock::now();
        I n=cap[r]=last(cap[r-1],2*H/(r+1),2*H*1000/(1000*(r+1)+2339),ok);
        assert(ok(n)&&!ok(n+1));
        cout<<r<<" "<<n<<" "<<g(r-1,(n+1)/2,0)+n/2<<" "<<g(r-1,(n+2)/2,0)+(n+1)/2<<" "<<H<<" "<<misses<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
    }
}

#include <set>
#include <tuple>
#include <fstream>
using State=tuple<int,I,I,I>;
set<State> records[2];
ofstream wins("win.txt"),losses("lose.txt");
State child(int r,I a,I n,I c,I t){
    assert(0<=t && t<=a+n+c);
    if(t<=a)return {r-1,0,0,t+n};
    if(t<a+n)return {r-1,a,t-a,n+a-t};
    return {r-1,a,n,t-a-n};
}
void prove(bool win,State st){
    auto [r,a,n,c]=st;
    I N=a+n+c;
    if(N+r*n>(1LL<<r)){assert(!win);return;}
    if(N<=1||n==0){assert(win);return;}
    if(!records[win].insert(st).second)return;
    I H=1LL<<(r-1), t;
    if(a+n>=H)t=H-n;
    else{
        I w=g(r-1,n,a);
        if(w<=H)t=min(N,a+n+H-w);
        else t=a+split(r,n,a);
    }
    if(win){
        t=clamp(t,I(1),N-1);
        wins<<r<<" "<<a<<" "<<n<<" "<<c<<" "<<t<<"\n";
        prove(true,child(r,a,n,c,t));
        auto [rr,x,y,z]=child(r,c,n,a,N-t);
        prove(true,{rr,z,y,x});
    }else{
        assert(t>=0&&t<N);
        losses<<r<<" "<<a<<" "<<n<<" "<<c<<" "<<t<<"\n";
        prove(false,child(r,a,n,c,t+1));
        prove(false,child(r,c,n,a,N-t));
    }
}
int main(){
    compute();
    for(int r=0;r<=30;r++){
        prove(true,{r,0,cap[r],0});
        prove(false,{r,0,cap[r]+1,0});
    }
}
