// Independent universal trace determinant polynomial and exact square endpoint.
#pragma once
#include "check_universal.hpp"
#include <chrono>
using SquareCounts=std::array<i128,7>;
struct SquareHit {i64 x,y;cpp_int D,r;};
struct SquareStats {std::array<std::uint64_t,3> setup_ns={},evaluations={},modular_ns={};std::uint64_t exact_ns=0,exact_count=0,selected=0;};
inline std::uint64_t square_clock(){return std::uint64_t(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now().time_since_epoch()).count());}
inline cpp_int trace_discriminant(const std::array<i64,8>& f){
 std::array<cpp_int,13>s;s[0]=7;
 for(int k=1;k<=12;k++){
  if(k<=7)s[k]=-cpp_int(k)*f[k];
  for(int i=1;i<=std::min(k-1,7);i++)s[k]-=cpp_int(f[i])*s[k-i];
 }
 std::array<std::array<cpp_int,7>,7>a;
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)a[i][j]=s[i+j];
 cpp_int previous=1;int sign=1;
 for(int k=0;k<6;k++){
  int pivot=k;while(pivot<7&&a[pivot][k]==0)pivot++;
  if(pivot==7)return 0;
  if(pivot!=k){std::swap(a[pivot],a[k]);sign=-sign;}
  cpp_int d=a[k][k];
  for(int i=k+1;i<7;i++){
   for(int j=k+1;j<7;j++){
    cpp_int v=a[i][j]*d-a[i][k]*a[k][j];
    // Bareiss exact divisibility follows from the determinantal identity.
    demand(v%previous==0,"exact trace determinant division");
    mpz_divexact(a[i][j].get_mpz_t(),v.get_mpz_t(),previous.get_mpz_t());
   }
   a[i][k]=0;
  }
  previous=d;
 }
 return sign*a[6][6];
}
template<int M>struct SquareModular {
 std::array<std::array<std::uint32_t,8>,8>coef={};std::array<std::uint32_t,8>row={};i64 last_y=INF;
 static std::uint32_t mul(std::uint32_t a,std::uint32_t b){return std::uint64_t(a)*b%M;}
 static const std::vector<bool>& residues(){static const auto table=[](){std::vector<bool> b(M);for(std::uint64_t i=0;i<M;i++)b[i*i%M]=true;return b;}();return table;}
 explicit SquareModular(const std::vector<i64>& P){
  demand(P.size()==5,"complete discriminant outer coefficients");
  std::array<i64,7>values={P[0],P[2],P[3],P[4],0,0,P[1]};
  std::array<std::array<std::uint32_t,43>,7>powers={};
  for(int j:{0,1,2,3,6}){powers[j][0]=1;auto v=std::uint32_t(mod(values[j],M));for(int e=1;e<=42/(j+1);e++)powers[j][e]=mul(powers[j][e-1],v);}
  for(const auto& t:UNIVERSAL){
   std::uint32_t v=std::uint32_t(mod(-7*t.c,M));
   for(int j:{0,1,2,3,6}){v=mul(v,powers[j][t.e[j]]);if(!v)break;}
   auto& c=coef[t.e[4]][t.e[5]];c+=v;if(c>=M)c-=M;
  }
  (void)residues();
 }
 std::uint32_t evaluate(i64 x,i64 y){
  if(y!=last_y){
   auto yy=std::uint32_t(mod(y,M));
   for(int i=0;i<8;i++){
    int top=i==7?0:std::min(7,(42-5*i)/6);std::uint32_t v=coef[i][top];
    for(int j=top-1;j>=0;j--){v=mul(v,yy)+coef[i][j];if(v>=M)v-=M;}row[i]=v;
   }
   last_y=y;
  }
  auto xx=std::uint32_t(mod(x,M));std::uint32_t v=row[7];
  for(int i=6;i>=0;i--){v=mul(v,xx)+row[i];if(v>=M)v-=M;}
  return v;
 }
 bool passes(i64 x,i64 y){return residues()[evaluate(x,y)];}
};
struct SquarePrefix {
 std::vector<i64>P;SquareCounts counts={};std::vector<SquareHit>roster;
 std::unique_ptr<SquareModular<33263>>a;std::unique_ptr<SquareModular<82861>>b;std::unique_ptr<SquareModular<190747>>c;
 SquareStats* stats=nullptr;std::vector<std::array<i64,2>>windows;bool sampled=false;i64 ordinal=0;
 std::vector<std::array<i64,2>>* pointlog=nullptr;
 explicit SquarePrefix(std::vector<i64>p):P(std::move(p)){}
 void exact(i64 x,i64 y){
  std::array<i64,8>f={1,P[0],P[2],P[3],P[4],x,y,P[1]};cpp_int D=trace_discriminant(f),F=-7*D;
  if(F==0){counts[3]++;return;}if(F<0){counts[4]++;return;}
  cpp_int r;mpz_sqrt(r.get_mpz_t(),F.get_mpz_t());
  if(r*r!=F){counts[5]++;return;}
  demand(r>0,"positive exact square root");counts[6]++;roster.push_back({x,y,std::move(D),std::move(r)});
 }
 void classify(i64 x,i64 y){
  i64 index=ordinal++;
  if(pointlog){demand(pointlog->size()<100000,"bounded generic iterator trace");pointlog->push_back({x,y});}
  if(sampled&&!std::any_of(windows.begin(),windows.end(),[&](auto w){return w[0]<=index&&index<w[1];}))return;
  if(stats)stats->selected++;
  std::uint64_t start=stats?square_clock():0;
  if(!a){a=std::make_unique<SquareModular<33263>>(P);if(stats){stats->setup_ns[0]+=square_clock()-start;start=square_clock();}}
  bool ok=a->passes(x,y);if(stats){stats->modular_ns[0]+=square_clock()-start;stats->evaluations[0]++;}
  if(!ok){counts[0]++;return;}
  start=stats?square_clock():0;
  if(!b){b=std::make_unique<SquareModular<82861>>(P);if(stats){stats->setup_ns[1]+=square_clock()-start;start=square_clock();}}
  ok=b->passes(x,y);if(stats){stats->modular_ns[1]+=square_clock()-start;stats->evaluations[1]++;}
  if(!ok){counts[1]++;return;}
  start=stats?square_clock():0;
  if(!c){c=std::make_unique<SquareModular<190747>>(P);if(stats){stats->setup_ns[2]+=square_clock()-start;start=square_clock();}}
  ok=c->passes(x,y);if(stats){stats->modular_ns[2]+=square_clock()-start;stats->evaluations[2]++;}
  if(!ok){counts[2]++;return;}
  start=stats?square_clock():0;exact(x,y);if(stats){stats->exact_ns+=square_clock()-start;stats->exact_count++;}
 }
 void visit_word(i64 first,int stride,i64 y,std::uint64_t alive){
  auto count=std::popcount(alive);
  if(sampled&&!pointlog&&!std::any_of(windows.begin(),windows.end(),[&](auto w){return w[0]<ordinal+count&&ordinal<w[1];})){ordinal+=count;return;}
  while(alive){int bit=std::countr_zero(alive);classify(first+i64(bit)*stride,y);alive&=alive-1;}
 }
 void finish(){std::sort(roster.begin(),roster.end(),[](const auto& a,const auto& b){return std::tie(a.x,a.y)<std::tie(b.x,b.y);});
  for(std::size_t i=1;i<roster.size();i++)demand(std::tie(roster[i-1].x,roster[i-1].y)<std::tie(roster[i].x,roster[i].y),"injective complete square roster");
  demand(counts[6]==i128(roster.size()),"all exact square occurrences emitted");
 }
};
inline void json_roster(const std::vector<SquareHit>& rows){std::cout<<'[';for(std::size_t i=0;i<rows.size();i++){if(i)std::cout<<',';const auto& r=rows[i];std::cout<<'['<<r.x<<','<<r.y<<','<<r.D<<','<<r.r<<']';}std::cout<<']';}
