// XVAL-011-A26: enumerate the C12 x C5 joint semigroup and rank-stratified fibers.
// Build: g++ -O3 -std=c++17 xval011_a26_fiber_enum.cpp -o xval011_a26_fiber_enum
// Run: ./xval011_a26_fiber_enum > xval011_a26_fiber_profile.csv
#include <bits/stdc++.h>
using namespace std;
struct Gen { array<int,6> c12,c5; };
static constexpr int BASE5=15625;
uint64_t pack6(const array<int,6>&a,int n){uint64_t z=0;for(int x:a)z=z*n+x;return z;}
array<int,6> unpack6(uint64_t z,int n){array<int,6>a;for(int i=5;i>=0;--i){a[i]=z%n;z/=n;}return a;}
array<int,6> compose(const array<int,6>&g,const array<int,6>&f,int n){
 array<int,6>z;
 z[0]=(g[0]*f[0]+g[1]*f[2])%n;z[1]=(g[0]*f[1]+g[1]*f[3])%n;
 z[2]=(g[2]*f[0]+g[3]*f[2])%n;z[3]=(g[2]*f[1]+g[3]*f[3])%n;
 z[4]=(g[0]*f[4]+g[1]*f[5]+g[4])%n;z[5]=(g[2]*f[4]+g[3]*f[5]+g[5])%n;
 return z;
}
pair<int,int> stem(int k){return k==0?pair<int,int>{1,0}:pair<int,int>{4,k-1};}
vector<Gen> generators(int ky,int kd){
 auto[ay,by]=stem(ky);auto[ad,bd]=stem(kd);vector<Gen>g;
 g.push_back({{1,1,1,11,0,0},{1,1,1,4,0,0}});
 for(int C=0;C<12;++C)g.push_back({{11,0,0,1,C,0},{ay,0,0,1,by,0}});
 for(int C=0;C<12;++C)g.push_back({{1,0,0,11,0,C},{1,0,0,ad,0,bd}});
 return g;
}
int image_rank(const array<int,6>&f,int n){
 set<pair<int,int>>im;
 for(int x=0;x<n;++x)for(int y=0;y<n;++y)
  im.insert({(f[0]*x+f[1]*y+f[4])%n,(f[2]*x+f[3]*y+f[5])%n});
 return (int)im.size();
}
int main(){
 cout<<"b,c,ratio,semigroup_size,c12_projection,c5_projection,rank9_fiber,rank18_fiber,rank36_fiber,rank72_fiber,rank144_fiber,reverse_fiber_hist,minusA_zero_translation_present\n";
 const int inv5[5]={0,1,3,2,4};
 for(int ky=2;ky<6;++ky)for(int kd=2;kd<6;++kd){
  int b=ky-1,c=kd-1,ratio=c*inv5[b]%5;auto gs=generators(ky,kd);
  array<int,6>id={1,0,0,1,0,0};uint64_t start=pack6(id,12)*BASE5+pack6(id,5);
  vector<uint64_t>q{start};unordered_set<uint64_t>seen;seen.reserve(1000000);seen.insert(start);
  for(size_t i=0;i<q.size();++i){
   auto f12=unpack6(q[i]/BASE5,12),f5=unpack6(q[i]%BASE5,5);
   for(auto&g:gs){auto n12=compose(g.c12,f12,12),n5=compose(g.c5,f5,5);
    uint64_t key=pack6(n12,12)*BASE5+pack6(n5,5);if(seen.insert(key).second)q.push_back(key);}
  }
  array<int,6>minus12={11,11,11,1,0,0},minus5={4,4,4,1,0,0};
  uint64_t minusAkey=pack6(minus12,12)*BASE5+pack6(minus5,5);
  bool minusA_present=seen.count(minusAkey)>0;
  unordered_map<uint64_t,vector<uint64_t>>fibers;fibers.reserve(10000);
  unordered_map<uint64_t,int>reverse;reverse.reserve(1000);
  for(auto key:q){uint64_t x=key/BASE5,y=key%BASE5;fibers[x].push_back(y);reverse[y]++;}
  if(fibers.size()!=6336||reverse.size()!=800)throw runtime_error("projection size mismatch");
  map<int,map<int,int>>byrank;map<int,int>revhist;
  for(auto&kv:fibers){auto m=unpack6(kv.first,12);byrank[image_rank(m,12)][(int)kv.second.size()]++;}
  for(auto&kv:reverse)revhist[kv.second]++;
  if(byrank[9]!=map<int,int>{{100,2304}}||byrank[72]!=map<int,int>{{2,1152}}||byrank[144]!=map<int,int>{{1,576}})
   throw runtime_error("invariant rank fiber mismatch");
  if((ratio==1||ratio==2)&&(byrank[18]!=map<int,int>{{22,1152}}||byrank[36]!=map<int,int>{{8,1152}}||(int)q.size()!=267840))
   throw runtime_error("ratio 1/2 mismatch");
  if(ratio==3&&(byrank[18]!=map<int,int>{{16,1152}}||byrank[36]!=map<int,int>{{6,1152}}||(int)q.size()!=258624))
   throw runtime_error("ratio 3 mismatch");
  if(ratio==4&&(byrank[18]!=map<int,int>{{20,1152}}||byrank[36]!=map<int,int>{{5,576},{8,576}}||(int)q.size()!=263808))
   throw runtime_error("ratio 4 mismatch");
  auto enc=[](const map<int,int>&h){string s;for(auto[k,v]:h){if(!s.empty())s+=';';s+=to_string(k)+":"+to_string(v);}return s;};
  cout<<b<<","<<c<<","<<ratio<<","<<q.size()<<","<<fibers.size()<<","<<reverse.size()
      <<",\""<<enc(byrank[9])<<"\",\""<<enc(byrank[18])<<"\",\""<<enc(byrank[36])
      <<"\",\""<<enc(byrank[72])<<"\",\""<<enc(byrank[144])<<"\",\""<<enc(revhist)
      <<"\","<<(minusA_present?1:0)<<"\n";
  cerr<<"A26 fiber PASS b="<<b<<" c="<<c<<" ratio="<<ratio<<" size="<<q.size()<<"\n";
 }
}
