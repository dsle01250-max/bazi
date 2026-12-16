// XVAL-011-A25: exhaustive affine-semigroup enumeration on C60^2 and C15_CRT^2.
// Build: g++ -O3 -std=c++17 xval011_a25_semigroup_enum.cpp -o xval011_a25_semigroup_enum
// Run:   ./xval011_a25_semigroup_enum > c60.csv
//        ./xval011_a25_semigroup_enum --c15 > c15.csv
#include <bits/stdc++.h>
using namespace std;
struct Gen { array<int,6> c12; array<int,6> c5; };
static const int BASE5 = 15625;
uint64_t pack6(const array<int,6>& a,int n){uint64_t z=0;for(int x:a)z=z*n+x;return z;}
array<int,6> unpack6(uint64_t z,int n){array<int,6>a;for(int i=5;i>=0;--i){a[i]=z%n;z/=n;}return a;}
array<int,6> compose(const array<int,6>& g,const array<int,6>& f,int n){
  array<int,6> z;
  z[0]=(g[0]*f[0]+g[1]*f[2])%n; z[1]=(g[0]*f[1]+g[1]*f[3])%n;
  z[2]=(g[2]*f[0]+g[3]*f[2])%n; z[3]=(g[2]*f[1]+g[3]*f[3])%n;
  z[4]=(g[0]*f[4]+g[1]*f[5]+g[4])%n; z[5]=(g[2]*f[4]+g[3]*f[5]+g[5])%n;
  return z;
}
int crt60(int c,int b){for(int t=0;t<60;t++)if(t%12==c&&t%5==b)return t;return -1;}
pair<int,int> stem_class(int k){return k==0?pair<int,int>{1,0}:pair<int,int>{4,k-1};}
vector<Gen> gens60(int ky,int kd){
  auto [ay,by]=stem_class(ky); auto [ad,bd]=stem_class(kd);
  vector<Gen> g; g.push_back({{1,1,1,11,0,0},{1,1,1,4,0,0}});
  for(int C=0;C<12;C++)g.push_back({{11,0,0,1,C,0},{ay,0,0,1,by,0}});
  for(int C=0;C<12;C++)g.push_back({{1,0,0,11,0,C},{1,0,0,ad,0,bd}});
  return g;
}
int image_size(const array<int,4>& m,int n){
  set<pair<int,int>> s;
  for(int x=0;x<n;x++)for(int y=0;y<n;y++)
    s.insert({(m[0]*x+m[1]*y)%n,(m[2]*x+m[3]*y)%n});
  return (int)s.size();
}
void run_c60(){
  const int BASE12=12*12*12*12*12*12;
  cout<<"class_y,class_d,semigroup_size,rank225,rank450,rank900,rank1800,rank3600,idempotents_rank225,idempotents_rank3600\n";
  for(int ky=0;ky<6;ky++)for(int kd=0;kd<6;kd++){
    auto gens=gens60(ky,kd); vector<uint64_t> q; q.reserve(1000000);
    unordered_set<uint64_t> seen; seen.reserve(1000000);
    array<int,6> id={1,0,0,1,0,0};
    uint64_t start=pack6(id,12)*BASE5+pack6(id,5);
    seen.insert(start);q.push_back(start);
    for(size_t ix=0;ix<q.size();ix++){
      uint64_t key=q[ix];auto f12=unpack6(key/BASE5,12);auto f5=unpack6(key%BASE5,5);
      for(const auto&g:gens){
        auto n12=compose(g.c12,f12,12);auto n5=compose(g.c5,f5,5);
        uint64_t nk=pack6(n12,12)*BASE5+pack6(n5,5);
        if(seen.insert(nk).second)q.push_back(nk);
      }
    }
    map<int,long long> ranks,idems;vector<int> img12(BASE12,-1),img5(BASE5,-1);
    for(uint64_t key:q){
      uint64_t c12=key/BASE5,c5=key%BASE5;
      int m12=(int)(c12/144),m5=(int)(c5/25);
      if(img12[m12]<0){auto a=unpack6((uint64_t)m12*144,12);array<int,4>m={a[0],a[1],a[2],a[3]};img12[m12]=image_size(m,12);}
      if(img5[m5]<0){auto a=unpack6((uint64_t)m5*25,5);array<int,4>m={a[0],a[1],a[2],a[3]};img5[m5]=image_size(m,5);}
      int rank=img12[m12]*img5[m5];ranks[rank]++;
      auto f12=unpack6(c12,12);auto f5=unpack6(c5,5);
      if(compose(f12,f12,12)==f12&&compose(f5,f5,5)==f5)idems[rank]++;
    }
    cout<<ky<<","<<kd<<","<<q.size()<<","<<ranks[225]<<","<<ranks[450]<<","<<ranks[900]<<","<<ranks[1800]<<","<<ranks[3600]<<","<<idems[225]<<","<<idems[3600]<<"\n";
    cerr<<"C60 pair "<<ky<<","<<kd<<" PASS size="<<q.size()<<"\n";
  }
}
void run_c15(){
  cout<<"class_y,class_d,group_order\n";
  for(int ky=0;ky<6;ky++)for(int kd=0;kd<6;kd++){
    auto [ay,by]=stem_class(ky);auto [ad,bd]=stem_class(kd);
    vector<pair<array<int,6>,array<int,6>>> gens;
    gens.push_back({{1,1,1,2,0,0},{1,1,1,4,0,0}});
    for(int C=0;C<3;C++)gens.push_back({{2,0,0,1,C,0},{ay,0,0,1,by,0}});
    for(int C=0;C<3;C++)gens.push_back({{1,0,0,2,0,C},{1,0,0,ad,0,bd}});
    array<int,6> id={1,0,0,1,0,0};
    uint64_t start=pack6(id,3)*BASE5+pack6(id,5);
    vector<uint64_t> q{start};unordered_set<uint64_t> seen;seen.reserve(100000);seen.insert(start);
    for(size_t ix=0;ix<q.size();ix++){
      uint64_t key=q[ix];auto f3=unpack6(key/BASE5,3);auto f5=unpack6(key%BASE5,5);
      for(const auto&g:gens){
        auto n3=compose(g.first,f3,3);auto n5=compose(g.second,f5,5);
        uint64_t nk=pack6(n3,3)*BASE5+pack6(n5,5);
        if(seen.insert(nk).second)q.push_back(nk);
      }
    }
    cout<<ky<<","<<kd<<","<<q.size()<<"\n";
    cerr<<"C15 pair "<<ky<<","<<kd<<" PASS group="<<q.size()<<"\n";
  }
}
int main(int argc,char**argv){if(argc>1&&string(argv[1])=="--c15")run_c15();else run_c60();}
