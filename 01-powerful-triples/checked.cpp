#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <chrono>
using u=unsigned long long;
static_assert(sizeof(u)==8);
using w=__uint128_t;
using namespace std;
struct Stream { u k, a; };
int main(int argc,char**argv){
  const u top=argc>1?strtoull(argv[1],nullptr,10):~u(0);
  if(!top)return 1;
  u B=cbrt((double)top);
  while(w(B)*B*B>top)--B;
  while(w(B+1)*(B+1)*(B+1)<=top)++B;
  vector<bool> ok(B+1,true);
  for(u j=2;j*j<=B;j++) for(u t=j*j;t<=B;t+=j*j)ok[t]=false;
  vector<Stream> S;
  u crosscount=0;
  for(u b=1;b<=B && w(b)*b*b<=top;b++) if(ok[b]){
    u k=b*b*b, l=top/k, a=sqrt((double)l);
    while(w(a)*a>l)--a;
    while(w(a+1)*(a+1)<=l)++a;
    crosscount+=a;
    S.push_back({k,1});
  }
  printf("Top %llu independent count %llu streams %zu\n",top,crosscount,S.size());fflush(stdout);
  auto start=chrono::steady_clock::now();
  u older=0,old=0,n=0,hits=0;
  w best_num=0;
  u best_den=0;
  constexpr u chunk=1ULL<<23;
  constexpr int bits=15;
  unsigned index[1<<bits];
  vector<u> a,sorted;
  a.reserve(chunk*3);sorted.reserve(chunk*3);
  u lastmark=0;
  for(u block=1;;++block){
    u hi=(u)min(w(top),w(block)*block*chunk*chunk),lo=old;
    unsigned shift=64-__builtin_clzll(hi-lo)-bits;
    if(hi-lo<(1ull<<bits))shift=0;
    a.clear();
    for(auto &s:S){
      if(s.k>hi)break;
      u k=s.k,x=s.a;
      if(k>hi/4 && x>=2)continue;
      while(w(k)*x*x<=hi){a.push_back(k*x*x);++x;}
      s.a=x;
    }
    fill(index,index+(1<<bits),0);
    for(u v:a)index[(v-lo)>>shift]++;
    unsigned total=0;
    for(auto &v:index){unsigned add=v;v=total;total+=add;}
    sorted.resize(a.size());
    for(u v:a)sorted[index[(v-lo)>>shift]++]=v;
    unsigned prev=0;
    for(unsigned j:index){
      if(j==prev)continue;
      sort(sorted.data()+prev,sorted.data()+j);
      prev=j;
    }
    for(u v:sorted){
      if(v<=old)abort();
      if(older && v-older<=65536){
        u h=v-older;
        w p=w(h)*h*h*h*h;
        if(p<older)++hits;
        // Compare integer parts, then cross-multiply only the remainders.
        // Each remainder and denominator fits in an unsigned 64-bit word.
        bool better=!best_den || p/older < best_num/best_den ||
          (p/older == best_num/best_den && (p%older)*best_den<(best_num%best_den)*older);
        if(p<older || better){
          printf("Record or hit %llu %llu %llu gap %llu ratio %.12Lg\n",older,old,v,h,(long double)p/older);fflush(stdout);
          if(better){best_num=p;best_den=older;}
        }
      }
      older=old;old=v;
    }
    n+=sorted.size();
    if(hi==top || (block%32==0) || block==1){
      printf("Through %llu Count %llu Hits %llu Seconds %.1f\n",hi,n,hits,chrono::duration<double>(chrono::steady_clock::now()-start).count());fflush(stdout);
    }
    if(hi==top)break;
  }
  if(n!=crosscount)abort();
  printf("PASS\n");
}
