// XVAL-011-A26: compare actual A8-stable-image restrictions with the C15_CRT group.
// Build: g++ -O3 -std=c++17 xval011_a26_stable_restriction.cpp -o xval011_a26_stable_restriction
// Run: ./xval011_a26_stable_restriction > xval011_a26_stable_restriction.csv
#include <bits/stdc++.h>
using namespace std;
uint64_t pack6(const array<int,6>&a,int n){uint64_t z=0;for(int x:a)z=z*n+x;return z;}
array<int,6> unpack6(uint64_t z,int n){array<int,6>a;for(int i=5;i>=0;--i){a[i]=z%n;z/=n;}return a;}
array<int,6> compose(const array<int,6>&g,const array<int,6>&f,int n){array<int,6>z;
 z[0]=(g[0]*f[0]+g[1]*f[2])%n;z[1]=(g[0]*f[1]+g[1]*f[3])%n;
 z[2]=(g[2]*f[0]+g[3]*f[2])%n;z[3]=(g[2]*f[1]+g[3]*f[3])%n;
 z[4]=(g[0]*f[4]+g[1]*f[5]+g[4])%n;z[5]=(g[2]*f[4]+g[3]*f[5]+g[5])%n;return z;}
int crt(int a,int m,int b,int n){for(int x=0;x<m*n;++x)if(x%m==a&&x%n==b)return x;return -1;}
int crt60(int a,int b){return crt(a,12,b,5);}
pair<int,int> stem(int k){return k==0?pair<int,int>{1,0}:pair<int,int>{4,k-1};}
int main(){
 cout<<"class_y,class_d,b,c,c60_semigroup,stable_preserving_elements,distinct_C15_restrictions,C15_generated_group,extra_restrictions,missing_generated,restriction_fiber_hist\n";
 const uint64_t BASE5=15625;array<int,6>id={1,0,0,1,0,0};
 for(int ky=0;ky<6;++ky)for(int kd=0;kd<6;++kd){
  auto[ay,by]=stem(ky);auto[ad,bd]=stem(kd);
  vector<pair<array<int,6>,array<int,6>>>gens;
  gens.push_back({{1,1,1,11,0,0},{1,1,1,4,0,0}});
  for(int C=0;C<12;++C)gens.push_back({{11,0,0,1,C,0},{ay,0,0,1,by,0}});
  for(int C=0;C<12;++C)gens.push_back({{1,0,0,11,0,C},{1,0,0,ad,0,bd}});
  uint64_t start=pack6(id,12)*BASE5+pack6(id,5);
  vector<uint64_t>q{start};unordered_set<uint64_t>seen;seen.reserve(1000000);seen.insert(start);
  for(size_t i=0;i<q.size();++i){auto f12=unpack6(q[i]/BASE5,12),f5=unpack6(q[i]%BASE5,5);
   for(auto&g:gens){auto n12=compose(g.first,f12,12),n5=compose(g.second,f5,5);
    uint64_t key=pack6(n12,12)*BASE5+pack6(n5,5);if(seen.insert(key).second)q.push_back(key);}}
  set<uint64_t>actual;map<uint64_t,int>restriction_fibers;int preserving=0;
  for(uint64_t key:q){auto f12=unpack6(key/BASE5,12),f5=unpack6(key%BASE5,5);array<int,6>f60;
   for(int j=0;j<6;++j)f60[j]=crt60(f12[j],f5[j]);
   // Im(16I)=4Z60^2; an affine map preserves it iff both translations are 0 mod4.
   if(f60[4]%4||f60[5]%4)continue;preserving++;
   array<int,6>f15;for(int j=0;j<4;++j)f15[j]=f60[j]%15;
   f15[4]=(f60[4]/4)%15;f15[5]=(f60[5]/4)%15;
   uint64_t rk=pack6(f15,15);actual.insert(rk);restriction_fibers[rk]++;
  }
  // Independent C15_CRT group: A15 plus three C3 reflection parameters per coordinate.
  vector<array<int,6>>g15;g15.push_back({1,1,1,14,0,0});
  int alphaY=crt(2,3,ay,5),alphaD=crt(2,3,ad,5);
  for(int C=0;C<3;++C)g15.push_back({alphaY,0,0,1,crt(C,3,by,5),0});
  for(int C=0;C<3;++C)g15.push_back({1,0,0,alphaD,0,crt(C,3,bd,5)});
  uint64_t id15=pack6(id,15);vector<uint64_t>q15{id15};unordered_set<uint64_t>seen15;seen15.reserve(100000);seen15.insert(id15);
  for(size_t i=0;i<q15.size();++i){auto f=unpack6(q15[i],15);for(auto&g:g15){
   auto z=compose(g,f,15);uint64_t rk=pack6(z,15);if(seen15.insert(rk).second)q15.push_back(rk);}}
  int extra=0,missing=0;for(auto x:actual)if(!seen15.count(x))extra++;for(auto x:seen15)if(!actual.count(x))missing++;
  if(extra||missing||actual.size()!=seen15.size())throw runtime_error("stable-image restriction != C15 generated group");
  map<int,int>hist;for(auto&kv:restriction_fibers)hist[kv.second]++;
  string hs;for(auto[k,v]:hist){if(!hs.empty())hs+=';';hs+=to_string(k)+":"+to_string(v);}
  cout<<ky<<","<<kd<<","<<by<<","<<bd<<","<<q.size()<<","<<preserving<<","<<actual.size()
      <<","<<seen15.size()<<","<<extra<<","<<missing<<",\""<<hs<<"\"\n";
  cerr<<"A26 stable PASS class="<<ky<<","<<kd<<" preserving="<<preserving<<" C15="<<actual.size()<<"\n";
 }
}
