// T360 independent y-first exact square-roster checker; own T358 traversal provenance. The underlying T356 reversed
// traversal/rank arithmetic is reused from this same checker author, unchanged.
// New bit classification never imports producer traversal or computed counts.
// No producer code, historical iterator, floating arithmetic, or CAS dependency.
#include <algorithm>
#include <array>
#include <bit>
#include <iomanip>
#include <map>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
#include <gmpxx.h>
#include "check_field.hpp"
using cpp_int=mpz_class;
using i64=std::int64_t;
using i128=__int128_t;
using Mask=std::uint16_t;
using PrimeMask=std::uint32_t;
using Weights=std::array<i128,6>;
using Counts=std::array<i128,9>;
using SieveCounts=std::array<i128,5>;
using Word=std::uint64_t;
static constexpr i64 INF=(i64(1)<<60);
static const std::array<int,7> ORDER={0,6,1,2,3,4,5};

void demand(bool ok,const std::string& why){if(!ok)throw std::runtime_error(why);}
i64 mod(i64 a,i64 m){i64 r=a%m;return r<0?r+m:r;}
i64 fd(i64 a,i64 b){demand(b!=0,"zero denominator");if(b<0){a=-a;b=-b;}i64 q=a/b,r=a%b;return q-(r<0);}
i64 cd(i64 a,i64 b){return -fd(-a,b);}
cpp_int bigfloor(cpp_int a,cpp_int b){demand(b!=0,"zero big denominator");if(b<0){a=-a;b=-b;}cpp_int q=a/b,r=a%b;return q-(r<0?1:0);}
i64 narrow(const cpp_int& x){demand(x>-cpp_int(INF)&&x<cpp_int(INF),"integer narrowing bound");return x.get_si();}
i64 isqrt64(i64 n){demand(n>=0,"negative square root");std::uint64_t a=n,res=0,bit=std::uint64_t(1)<<62;while(bit>a)bit>>=2;while(bit){if(a>=res+bit){a-=res+bit;res=(res>>1)+bit;}else res>>=1;bit>>=2;}return i64(res);}
std::string decimal(i128 n){if(n==0)return "0";bool neg=n<0;__uint128_t u=neg?__uint128_t(-(n+1))+1:__uint128_t(n);std::string s;while(u){s.push_back(char('0'+u%10));u/=10;}if(neg)s.push_back('-');std::reverse(s.begin(),s.end());return s;}
template<class V>void json_vector(const V& x){std::cout<<'[';bool first=true;for(auto v:x){if(!first)std::cout<<',';first=false;std::cout<<decimal(i128(v));}std::cout<<']';}
void json_reasons(const std::vector<std::string>& x){std::cout<<'[';for(std::size_t i=0;i<x.size();i++){if(i)std::cout<<',';std::cout<<'"'<<x[i]<<'"';}std::cout<<']';}


#include "check_square.hpp"

// Expansions are universal residue-set indicators, not prefix-dependent caches.
struct WordBank {
 int p,step;std::vector<Word> bits;
 WordBank(int prime,int stride):p(prime),step(int(mod(stride,prime))),bits(std::size_t(1u<<p)*p){
  demand(p==3||p==5||p==11||p==13,"word-bank prime");
  std::vector<Word> single(p*p);
  for(int a=0;a<p;a++)for(int i=0;i<64;i++)single[((a+step*i)%p)*p+a]|=Word(1)<<i;
  for(unsigned m=1;m<(1u<<p);m++){
   unsigned low=m&(~m+1u),j=std::countr_zero(low);
   for(int a=0;a<p;a++)bits[std::size_t(m)*p+a]=bits[std::size_t(m^low)*p+a]|single[j*p+a];
  }
 }
 Word get(Mask set,int a)const{return bits[std::size_t(set)*p+a];}
};
const WordBank& word_bank(int p,int step){
 static std::map<std::pair<int,int>,std::unique_ptr<WordBank>> cache;
 auto key=std::make_pair(p,int(mod(step,p)));auto it=cache.find(key);
 if(it==cache.end())it=cache.emplace(key,std::make_unique<WordBank>(p,step)).first;
 return *it->second;
}

// A mask is a disjoint union of its three byte slices. Each universal table
// entry contains exactly the 64 positions whose residue is in that slice.
struct ByteWords {
 int p,step;std::vector<Word> bits;
 ByteWords(int prime,int stride):p(prime),step(int(mod(stride,prime))),bits(3*256*p){
  demand(p==17||p==19||p==23,"byte word-bank prime");
  for(int byte=0;byte<3;byte++)for(int a=0;a<p;a++){
   std::array<Word,8> single={};
   for(int i=0;i<64;i++){int r=(a+step*i)%p;if(r/8==byte)single[r%8]|=Word(1)<<i;}
   for(unsigned m=1;m<256;m++){unsigned bit=std::countr_zero(m);bits[(byte*256+m)*p+a]=bits[(byte*256+(m&(m-1)))*p+a]|single[bit];}
  }
 }
 Word get(PrimeMask set,int a)const{return bits[(set&255u)*p+a]|bits[(256+((set>>8)&255u))*p+a]|bits[(512+((set>>16)&255u))*p+a];}
};
const ByteWords& byte_words(int p,int step){
 static std::map<std::pair<int,int>,std::unique_ptr<ByteWords>> cache;
 auto key=std::make_pair(p,int(mod(step,p)));auto it=cache.find(key);
 if(it==cache.end())it=cache.emplace(key,std::make_unique<ByteWords>(p,step)).first;
 return *it->second;
}
Word norm7_word(int start,int step){
 static const auto words=[](){std::array<std::array<Word,7>,7> out={};for(int a=0;a<7;a++)for(int d=0;d<7;d++)for(int i=0;i<64;i++){int r=(a+d*i)%7;if(r==3||r==5||r==6)out[a][d]|=Word(1)<<i;}return out;}();
 return words[start][step];
}
struct Norm7 {bool enabled=false;int constant=0,coefficient=0;};
int normalized7_prefix(const std::vector<i64>& P){
 demand(P.size()==5,"normalized7 complete prefix");int z=int(mod(-P[1],7)),v=1;
 for(int j:{0,2,3,4}){demand(P[j]%7==0,"exact normalized7 prefix quotient");int factor=j==0?6:7-j;v=int(mod(i64(v)*z+factor*(P[j]/7),7));}
 return v*z*z%7;
}
struct ColorMasks {PrimeMask zero=0,negative=0;};
struct PrimeMasks {
 int p;bool direct=false;std::vector<ColorMasks> reversed;
 mutable std::map<std::size_t,std::vector<ColorMasks>> generic;
 std::unique_ptr<check_field::Field> field;
 PrimeMasks(int prime,const std::string& path):p(prime){
  demand(p==3||p==5||p==11||p==13||p==17||p==19||p==23,"complete prime-bank domain");
  if(path=="@DIRECT_REFERENCE@"){
   demand(p>13,"generic provider only for new primes");direct=true;field=std::make_unique<check_field::Field>(p);return;
  }
  std::size_t prefixes=4;for(int j=0;j<4;j++)prefixes*=p;
  std::size_t rows=prefixes*p;reversed.resize(rows);std::ifstream in(path,std::ios::binary);
  demand(bool(in),"open complete prime mask bank");PrimeMask full=(1u<<p)-1u;int width=(p==11||p==13)?2:4;
  for(std::size_t b=0;b<prefixes;b++){
   std::array<ColorMasks,23> old={};
   for(int x=0;x<p;x++){
    unsigned char raw[8]={};in.read(reinterpret_cast<char*>(raw),2*width);demand(bool(in),"complete prime mask row");
    for(int k=0;k<width;k++){old[x].zero|=PrimeMask(raw[k])<<(8*k);old[x].negative|=PrimeMask(raw[width+k])<<(8*k);}
    demand(!(old[x].zero&old[x].negative)&&!((old[x].zero|old[x].negative)&~full),"disjoint complete character classes");
    for(int y=0;y<p;y++){reversed[b*p+y].zero|=((old[x].zero>>y)&1u)<<x;reversed[b*p+y].negative|=((old[x].negative>>y)&1u)<<x;}
   }
   for(int x=0;x<p;x++)for(int y=0;y<p;y++){
    auto c=reversed[b*p+y];demand(((old[x].zero>>y)&1u)==((c.zero>>x)&1u)&&((old[x].negative>>y)&1u)==((c.negative>>x)&1u),"whole joint transpose identity");
   }
  }
  char extra;demand(!in.get(extra),"no extra prime mask bytes");
 }
 const ColorMasks* at(const std::vector<i64>& P)const{
  demand(P.size()==5&&P[0]>=0&&P[0]<=3,"complete character prefix");
  std::size_t k=std::size_t(P[0]);for(int i=1;i<5;i++)k=k*p+mod(P[i],p);
  if(!direct)return &reversed[k*p];
  auto found=generic.find(k);if(found!=generic.end())return found->second.data();
  std::vector<ColorMasks> block(p);check_field::Poly f={1,int(P[0]),int(mod(P[2],p)),int(mod(P[3],p)),int(mod(P[4],p)),0,0,int(mod(P[1],p))};
  for(int x=0;x<p;x++)for(int y=0;y<p;y++){f[5]=x;f[6]=y;int label=field->classify(f);block[y].zero|=PrimeMask(label==0)<<x;block[y].negative|=PrimeMask(label==2)<<x;}
  return generic.emplace(k,std::move(block)).first->second.data();
 }
};
struct SieveSlice {const ColorMasks* a;const ColorMasks* b;std::array<const ColorMasks*,3> more={};};
void progression_classes(i64 first,i64 length,int stride,ColorMasks a,ColorMasks b,
                         const std::array<PrimeMask,3>& bad,Norm7 n7,Counts& out,SieveCounts& sieve,SquarePrefix* square=nullptr,i64 y=0){
 demand(length>=0&&stride>=1&&stride<=2520,"finite progression class domain");
 const auto& A=word_bank(11,stride);const auto& B=word_bank(13,stride);
 const std::array<int,3> primes={17,19,23};
 std::array<const ByteWords*,3> banks={&byte_words(17,stride),&byte_words(19,stride),&byte_words(23,stride)};
 if(n7.enabled)demand(first%7==0&&stride%7==0,"normalized7 progression exact quotient");
 while(length){
  int size=int(std::min(i64(64),length));Word clip=size==64?~Word(0):(Word(1)<<size)-1;
  int r11=int(mod(first,11)),r13=int(mod(first,13));
  Word az=A.get(Mask(a.zero),r11)&clip,an=A.get(Mask(a.negative),r11)&clip;
  Word bz=B.get(Mask(b.zero),r13)&clip,bn=B.get(Mask(b.negative),r13)&clip;
  std::array<Word,3> aa={az,clip&~(az|an),an},bb={bz,clip&~(bz|bn),bn};
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)out[3*i+j]+=std::popcount(aa[i]&bb[j]);
  Word alive=clip&~(an|bn);
  if(n7.enabled){int start=int(mod(n7.constant+i64(n7.coefficient)*(first/7),7)),step=int(mod(i64(n7.coefficient)*(stride/7),7));Word rejected=alive&norm7_word(start,step);sieve[0]+=std::popcount(rejected);alive&=~rejected;}
  for(int i=0;i<3&&alive;i++){Word rejected=alive&banks[i]->get(bad[i],int(mod(first,primes[i])));sieve[i+1]+=std::popcount(rejected);alive&=~rejected;}
  sieve[4]+=std::popcount(alive);
  if(square)square->visit_word(first,stride,y,alive);
  first+=i64(size)*stride;length-=size;
 }
}

struct Rank {
 int M;std::vector<int> r;std::vector<i64> s,z;
 Rank(int modulus,std::vector<int> values):M(modulus),r(std::move(values)),s(r.size()+1),z(r.size()+1){
  for(int x:r)demand(x>=0&&x<M,"CRT residue range");
  std::sort(r.begin(),r.end());demand(std::adjacent_find(r.begin(),r.end())==r.end(),"duplicate CRT residue");
  for(std::size_t i=0;i<r.size();i++){s[i+1]=s[i]+r[i];z[i+1]=z[i]+i64(r[i])*r[i];}
 }
 bool contains(i64 x)const{return std::binary_search(r.begin(),r.end(),int(mod(x,M)));}
 i64 first(i64 lo)const{if(r.empty())return INF;i64 q=fd(lo,M);int rr=int(mod(lo,M));auto it=std::lower_bound(r.begin(),r.end(),rr);return it==r.end()?(q+1)*M+r.front():q*M+*it;}
 i64 last(i64 hi)const{if(r.empty())return -INF;i64 q=fd(hi,M);int rr=int(mod(hi,M));auto it=std::upper_bound(r.begin(),r.end(),rr);return it==r.begin()?(q-1)*M+r.back():q*M+*std::prev(it);}
 std::array<i128,3> through(i64 t)const{
  i128 q=fd(t+1,M),mm=M,c=r.size();int rr=int(mod(t+1,M));std::size_t j=std::lower_bound(r.begin(),r.end(),rr)-r.begin();
  i128 p=j,S=s.back(),Z=z.back(),sp=s[j],zp=z[j];
  return {q*c+p,mm*c*q*(q-1)/2+q*S+q*mm*p+sp,
   mm*mm*c*q*(q-1)*(2*q-1)/6+mm*S*q*(q-1)+q*Z+q*q*mm*mm*p+2*q*mm*sp+zp};
 }
 std::array<i128,3> interval(i64 lo,i64 hi)const{if(lo>hi)return {0,0,0};auto a=through(hi),b=through(lo-1);for(int i=0;i<3;i++)a[i]-=b[i];return a;}
};


// Sum the disjoint local residue progressions; never use marginal products.
void fiber_classes(const Rank& rank,i64 lo,i64 hi,i64 y,SieveSlice colors,Norm7 n7,Counts& out,SieveCounts& sieve,SquarePrefix* square=nullptr){
 if(lo>hi||rank.r.empty())return;
 ColorMasks a=colors.a[mod(y,11)],b=colors.b[mod(y,13)];
 std::array<PrimeMask,3> bad={};const std::array<int,3> primes={17,19,23};for(int i=0;i<3;i++)if(colors.more[i])bad[i]=colors.more[i][mod(y,primes[i])].negative;
 if(n7.enabled){demand(y%7==0,"normalized7 exact a6 quotient");n7.constant=int(mod(n7.constant+y/7,7));}
 auto visit=[&](int r){i64 first=lo+mod(i64(r)-lo,rank.M);if(first<=hi)progression_classes(first,(hi-first)/rank.M+1,rank.M,a,b,bad,n7,out,sieve,square,y);};
 if(hi-lo+1>=rank.M){for(int r:rank.r)visit(r);}
 else{
  int l=int(mod(lo,rank.M)),u=int(mod(hi,rank.M));
  auto begin=std::lower_bound(rank.r.begin(),rank.r.end(),l),end=std::upper_bound(rank.r.begin(),rank.r.end(),u);
  if(l<=u){for(auto i=begin;i!=end;++i)visit(*i);}
  else{for(auto i=begin;i!=rank.r.end();++i)visit(*i);for(auto i=rank.r.begin();i!=end;++i)visit(*i);}
 }
}

struct Table {
 std::string id;int M;std::array<std::vector<Mask>,6> next;
 std::vector<std::array<Mask,9>> by_y;std::vector<Mask> ys;
 Table(std::string name,int modulus):id(std::move(name)),M(modulus){
  demand(M>=1&&M<=9,"local raw modulus");std::size_t size=1;
  for(int l=0;l<=5;l++){next[l].resize(size);if(l<5)size*=M;}
  by_y.resize(size);ys.resize(size);
 }
 void add(const std::array<int,7>& row){
  std::array<int,7> a;for(int i=0;i<7;i++){a[i]=row[ORDER[i]];demand(a[i]>=0&&a[i]<M,"raw row range");}
  std::size_t key=0;
  for(int l=0;l<=5;l++){next[l][key]|=Mask(1u<<a[l]);if(l<5)key=key*M+a[l];}
  by_y[key][a[6]]|=Mask(1u<<a[5]);ys[key]|=Mask(1u<<a[6]);
 }
 std::size_t key(const std::vector<i64>& p)const{std::size_t k=0;for(i64 x:p)k=k*M+mod(x,M);return k;}
 Mask mask(const std::vector<i64>& p)const{return next[p.size()][key(p)];}
};

struct Job {
 std::string id;std::array<i64,7>D;std::vector<Table*>tables;std::vector<int>crt,allowed_traces;int M=1,base=1;
 std::unordered_map<std::uint64_t,std::shared_ptr<Rank>> cache;std::size_t entries=0;
 void initialize(){for(auto t:tables){demand(std::gcd(base,t->M)==1,"coprime local moduli");base*=t->M;}demand(base<=2520,"CRT base cap");M=base;
  for(auto d:D){demand(d>0&&d<=2520,"global divisor domain");M=std::lcm(M,int(d));demand(M<=2520,"complete CRT period cap");}
  for(auto t:tables){int c=base/t->M,inv=0;if(t->M>1){for(int i=1;i<t->M;i++)if((c*i)%t->M==1){inv=i;break;}demand(inv!=0,"CRT inverse");}crt.push_back(c*inv);}
 }
 std::shared_ptr<Rank> rank(std::vector<Mask> masks,i64 divisor){
  demand(masks.size()==tables.size(),"all correlated local components");std::uint64_t key=std::uint64_t(divisor)<<36;
  for(std::size_t i=0;i<masks.size();i++){int g=std::gcd(divisor,i64(tables[i]->M));for(int r=0;r<tables[i]->M;r++)if(r%g)masks[i]&=Mask(~(1u<<r));key|=std::uint64_t(masks[i])<<(9*i);}
  auto found=cache.find(key);if(found!=cache.end())return found->second;
  std::vector<int> values={0};
  for(std::size_t i=0;i<tables.size();i++){std::vector<int> more;for(int x:values)for(int r=0;r<tables[i]->M;r++)if(masks[i]&(1u<<r))more.push_back((x+crt[i]*r)%base);values.swap(more);}
  std::vector<int> lifted;for(int x:values)for(int v=x;v<M;v+=base)if(v%divisor==0)lifted.push_back(v);
  auto result=std::make_shared<Rank>(M,std::move(lifted));
  if(entries+result->r.size()>2000000||cache.size()>200000){cache.clear();entries=0;}
  entries+=result->r.size();cache[key]=result;return result;
 }
 std::shared_ptr<Rank> next(const std::vector<i64>& p,int degree){std::vector<Mask> masks;for(auto t:tables)masks.push_back(t->mask(p));return rank(masks,D[degree-1]);}
 std::vector<std::string> reasons(const std::vector<i64>& p,i64 value,int degree){std::vector<std::string> why;if(value%D[degree-1])why.push_back("divisor");for(auto t:tables)if(!(t->mask(p)&(1u<<mod(value,t->M))))why.push_back("local:"+t->id);return why;}
 std::vector<std::string> trace_reasons(i64 tau){auto why=reasons({},tau,1);if(std::find(allowed_traces.begin(),allowed_traces.end(),tau)==allowed_traces.end())why.insert(why.begin(),"trace");return why;}
};

struct Context {
 std::string id;int job,tau,Nmax;cpp_int q,den;std::array<i64,3>ev;std::vector<int>pilot;std::vector<std::array<i64,6>>bounds;i64 elementary;
 void initialize(){demand(tau>=0&&tau<=3&&den>0&&q>=7*den&&q<176*den,"context domain");demand(Nmax>=1&&Nmax<78000,"norm cap");elementary=narrow(bigfloor(q*q*q,49*den*den*den));demand(elementary<(1<<17),"elementary y cap");
  for(auto v:ev)demand(v>=0&&v<(1<<17),"evaluation range");
  const std::array<i64,6> caps={i64(1)<<31,i64(1)<<17,i64(1)<<12,i64(1)<<15,i64(1)<<19,i64(1)<<23};
  demand(bounds.size()==std::size_t(Nmax),"complete norm bound table");for(const auto& b:bounds)for(int k=0;k<6;k++)demand(b[k]>=0&&b[k]<caps[k],"certified moment range");
 }
};

struct Model {std::vector<PrimeMasks> primes;std::vector<Table>tables;std::vector<Job>jobs;std::vector<Context>contexts;
 void read(std::istream& in){std::string version;in>>version;demand(version=="T360CHECK1","checker model protocol");int nt;in>>nt;demand(nt>=1&&nt<=8,"table count");tables.reserve(nt);
  for(int i=0;i<nt;i++){std::string id;int m;std::size_t nr;in>>id>>m>>nr;tables.emplace_back(id,m);for(std::size_t j=0;j<nr;j++){std::array<int,7>row;for(int& a:row)in>>a;tables.back().add(row);}}
  int nj;in>>nj;demand(nj>=1&&nj<=12,"job count");jobs.reserve(nj);for(int i=0;i<nj;i++){Job j;int ng;in>>j.id;for(auto& d:j.D)in>>d;in>>ng;demand(ng>=1&&ng<=4,"job group count");for(int k=0;k<ng;k++){int index;in>>index;demand(index>=0&&index<nt,"table index");j.tables.push_back(&tables[index]);}int ntr;in>>ntr;for(int k=0;k<ntr;k++){int tau;in>>tau;j.allowed_traces.push_back(tau);}j.initialize();jobs.push_back(std::move(j));}
  int nc;in>>nc;demand(nc>=1&&nc<=30,"context count");contexts.reserve(nc);for(int i=0;i<nc;i++){Context c;std::string q,d;int np;in>>c.id>>c.job>>c.tau>>q>>d>>c.Nmax;c.q=cpp_int(q);c.den=cpp_int(d);for(auto& e:c.ev)in>>e;in>>np;for(int j=0;j<np;j++){int n;in>>n;c.pilot.push_back(n);}c.bounds.resize(c.Nmax);for(auto& b:c.bounds)for(auto& v:b)in>>v;demand(c.job>=0&&c.job<nj,"context job");c.initialize();contexts.push_back(std::move(c));}
  int nprimes;in>>nprimes;demand(nprimes==5,"all five complete character banks");
  for(int expected:{11,13,17,19,23}){int p;std::string path;in>>p>>std::quoted(path);demand(p==expected,"ordered sieve primes");primes.emplace_back(p,path);}
  demand(bool(in),"complete checker model");std::string extra;demand(!(in>>extra),"extra checker model bytes");
 }
};

struct TerminalResult {i128 admitted=0;Weights w={0,0,0,0,0,0};Counts classes={};SieveCounts sieve={};SquareCounts square={};std::vector<SquareHit>roster;};
TerminalResult terminal(Job& job,const Context& c,int N,const std::vector<i64>& P,SieveSlice colors,SquareStats* stats=nullptr,const std::vector<std::array<i64,2>>* windows=nullptr,std::vector<std::array<i64,2>>* pointlog=nullptr){
 demand(P.size()==5,"complete outer prefix");i64 tau=P[0],n=P[1],a2=P[2],a3=P[3],a4=P[4];demand(n!=0,"zero terminal norm");
 demand(tau>=0&&tau<=3&&n>-(1<<17)&&n<(1<<17)&&a2>-(1<<7)&&a2<(1<<7)&&a3>-(1<<11)&&a3<(1<<11)&&a4>-(1<<15)&&a4<(1<<15),"terminal coefficient input bounds");
 const auto& B=c.bounds[N-1];i64 s1=-tau,s2=tau*tau-2*a2,s3=-tau*s2-a2*s1-3*a3,s4=-tau*s3-a2*s2-a3*s1-4*a4;
 i64 C5=-tau*s4-a2*s3-a3*s2-a4*s1,C60=-tau*C5-a2*s4-a3*s3-a4*s2;
 i64 xl=cd(C5-B[4],5),xu=fd(C5+B[4],5);if(n>0)xl=std::max(xl,cd(-B[0],2*n));else xu=std::min(xu,fd(-B[0],2*n));
 demand(xl>-(i64(1)<<19)&&xu<(i64(1)<<19),"a5 coefficient bound");
 Norm7 n7;n7.enabled=std::all_of(job.D.begin(),job.D.begin()+6,[](i64 d){return d%7==0;});if(n7.enabled){n7.constant=normalized7_prefix(P);n7.coefficient=int(mod(-2*n,7));}
 SquarePrefix squares(P);squares.stats=stats;squares.pointlog=pointlog;if(windows){squares.sampled=true;squares.windows=*windows;}
 TerminalResult result;auto xr=job.next(P,5);result.admitted=xr->interval(xl,xu)[0];if(result.admitted==0)return result;
 i64 xfirst=xr->first(xl),xlast=xr->last(xu);demand(xfirst<=xlast,"nonempty admitted a5 range");
 const i64 cap=std::min(B[1],c.elementary);i64 P0=1+tau+a2+a3+a4+n,M0=-1+tau-a2+a3-a4+n;
 std::vector<std::size_t> keys;std::vector<Mask> ymasks;for(auto t:job.tables){auto key=t->key(P);keys.push_back(key);ymasks.push_back(t->ys[key]);}
 auto yr=job.rank(ymasks,job.D[5]);
 for(int residue:yr->r){std::vector<Mask> xmasks;for(std::size_t i=0;i<job.tables.size();i++)xmasks.push_back(job.tables[i]->by_y[keys[i]][residue%job.tables[i]->M]);auto fiber=job.rank(xmasks,job.D[4]);
  i64 x0=fiber->first(xl),x1=fiber->last(xu);if(x0>x1)continue;
  i64 yl=std::max({-cap,cd(C60+6*tau*x0-B[5],6),-c.ev[2]-P0-x1,M0+x0-c.ev[0]});
  i64 yu=std::min({cap,fd(C60+6*tau*x1+B[5],6),c.ev[2]-P0-x0,M0+x1+c.ev[0]});
  i64 square_upper=2*n*(n>0?x1:x0)+B[0];if(square_upper<0)continue;i64 square_cap=isqrt64(square_upper);yl=std::max(yl,-square_cap);yu=std::min(yu,square_cap);
  i64 square_lower=2*n*(n>0?x0:x1)-B[0];i64 gap=0;if(square_lower>0){gap=isqrt64(square_lower);if(gap*gap<square_lower)gap++;}
  for(i64 y=yl+mod(residue-yl,job.M);y<=yu;y+=job.M){if(-gap<y&&y<gap)continue;
   i64 lo=std::max({xl,-c.ev[2]-P0-y,-c.ev[0]-M0+y});i64 hi=std::min({xu,c.ev[2]-P0-y,c.ev[0]-M0+y});
   if(n>0){lo=std::max(lo,cd(y*y-B[0],2*n));hi=std::min(hi,fd(y*y+B[0],2*n));}
   else{lo=std::max(lo,cd(y*y+B[0],2*n));hi=std::min(hi,fd(y*y-B[0],2*n));}
   if(tau){lo=std::max(lo,cd(6*y-C60-B[5],6*tau));hi=std::min(hi,fd(6*y-C60+B[5],6*tau));}
   else if(std::abs(C60-6*y)>B[5])continue;
   auto sums=fiber->interval(lo,hi);if(sums[0])fiber_classes(*fiber,lo,hi,y,colors,n7,result.classes,result.sieve,&squares);i128 yy=y;result.w[0]+=sums[0];result.w[1]+=sums[1];result.w[2]+=yy*sums[0];result.w[3]+=sums[2];result.w[4]+=yy*sums[1];result.w[5]+=yy*yy*sums[0];
  }
 }
 demand(std::accumulate(result.classes.begin(),result.classes.end(),i128(0))==result.w[0],"complete nine-class prefix partition");
 demand(std::accumulate(result.sieve.begin(),result.sieve.end(),i128(0))==result.classes[0]+result.classes[1]+result.classes[3]+result.classes[4],"whole prefix five-sieve partition");
 demand(squares.ordinal==result.sieve[4],"each old survivor enumerated once");squares.finish();result.square=squares.counts;result.roster=std::move(squares.roster);
 if(!windows)demand(std::accumulate(result.square.begin(),result.square.end(),i128(0))==result.sieve[4],"whole seven-bin prefix partition");
 for(i128 v:result.w)demand(v>-(i128(1)<<112)&&v<(i128(1)<<112),"prefix weight range");
 return result;
}

void unit(Model& model,int ci,int N,int sign,std::ostream& out,i64& pairs,i64& hits){
 demand(ci>=0&&ci<int(model.contexts.size()),"context index");Context& c=model.contexts[ci];Job& j=model.jobs[c.job];demand(N>=0&&N<(1<<17)&&(sign==-1||sign==1),"signed unit domain");i64 tau=c.tau,n=i64(sign)*N;
 auto why=j.trace_reasons(tau);bool trace_ok=why.empty();why=j.reasons({tau},n,7);if(N==0||N>c.Nmax)why.insert(why.begin(),"norm");if(!trace_ok)why.insert(why.begin(),"prefix_invalid");bool admitted=why.empty();
 std::array<i128,6>depths={admitted?1:0,0,0,0,0,0};Weights weights={0,0,0,0,0,0};Counts classes={};SieveCounts sieve={};SquareCounts squares={};
 if(admitted){const auto& B=c.bounds[N-1];i64 s1=-tau,C2=tau*tau;
  i64 a2lo=narrow(-bigfloor(-(cpp_int(C2)*c.den-c.q),2*c.den));
  i64 a2hi=narrow(bigfloor(cpp_int(5*tau*tau)*c.den+7*c.q,14*c.den));
  demand(a2lo>-(1<<7)&&a2hi<(1<<7),"a2 coefficient bound");auto r2=j.next({tau,n},2);
  for(i64 a2=r2->first(a2lo);a2<=a2hi;a2=r2->first(a2+1)){depths[1]++;i64 s2=tau*tau-2*a2,C3=-tau*s2-a2*s1;
   i64 a3lo=cd(C3-B[2],3),a3hi=fd(C3+(tau==0?0:B[2]),3);demand(a3lo>-(1<<11)&&a3hi<(1<<11),"a3 coefficient bound");auto r3=j.next({tau,n,a2},3);
   for(i64 a3=r3->first(a3lo);a3<=a3hi;a3=r3->first(a3+1)){depths[2]++;i64 s3=C3-3*a3,C4=-tau*s3-a2*s2-a3*s1;
    i64 a4lo=cd(C4-B[3],4),a4hi=fd(C4+B[3],4);cpp_int plus=c.q+cpp_int(s2)*c.den;if(plus<=0)continue;
    cpp_int delta=c.q-cpp_int(s2)*c.den,D2=c.den*c.den;
    cpp_int numerator=(cpp_int(C4)*D2+delta*delta)*plus-2*cpp_int(s3)*s3*D2*c.den;
    cpp_int coupled=bigfloor(numerator,4*D2*plus);if(coupled<a4lo)continue;if(coupled<a4hi)a4hi=narrow(coupled);
    demand(a4lo>-(1<<15)&&a4hi<(1<<15),"a4 coefficient bound");auto r4=j.next({tau,n,a2,a3},4);
    for(i64 a4=r4->first(a4lo);a4<=a4hi;a4=r4->first(a4+1)){depths[3]++;std::vector<i64>P={tau,n,a2,a3,a4};auto r=terminal(j,c,N,P,{model.primes[0].at(P),model.primes[1].at(P),{model.primes[2].at(P),model.primes[3].at(P),model.primes[4].at(P)}});depths[4]+=r.admitted;depths[5]+=r.w[0];for(int k=0;k<6;k++)weights[k]+=r.w[k];for(int k=0;k<9;k++)classes[k]+=r.classes[k];for(int k=0;k<5;k++)sieve[k]+=r.sieve[k];for(int k=0;k<7;k++)squares[k]+=r.square[k];
     for(const auto& hit:r.roster)out<<j.id<<' '<<tau<<' '<<a2<<' '<<a3<<' '<<a4<<' '<<hit.x<<' '<<hit.y<<' '<<n<<"\n";
    }
   }
  }
 }
 demand(std::accumulate(classes.begin(),classes.end(),i128(0))==weights[0],"complete nine-class unit partition");
 demand(std::accumulate(sieve.begin(),sieve.end(),i128(0))==classes[0]+classes[1]+classes[3]+classes[4],"whole unit five-sieve partition");
 demand(std::accumulate(squares.begin(),squares.end(),i128(0))==sieve[4],"whole seven-bin unit partition");
 for(i128 d:depths)demand(d>=0&&d<(i128(1)<<74),"unit depth count range");
 for(i128 w:weights)demand(w>-(i128(1)<<112)&&w<(i128(1)<<112),"unit weighted accumulator range");
 pairs+=narrow(cpp_int(decimal(depths[5])));hits+=narrow(cpp_int(decimal(squares[6])));
}


int main(int argc,char** argv){try{
 demand(argc==2,"usage: audit CONFIG");std::ifstream input(argv[1]);Model model;model.read(input);std::cout<<"ready\n"<<std::flush;
 int ci,a,b;std::string path;while(std::cin>>ci>>a>>b>>std::quoted(path)){
  demand(ci>=0&&ci<int(model.contexts.size())&&a>=1&&a<=b&&b<=model.contexts[ci].Nmax,"complete block");
  std::ofstream out(path);i64 pairs=0,hits=0;for(int n=a;n<=b;n++)for(int sign:{-1,1})unit(model,ci,n,sign,out,pairs,hits);
  out<<"# "<<ci<<' '<<a<<' '<<b<<' '<<pairs<<' '<<hits<<"\n";out.close();demand(bool(out),"complete output");std::cout<<ci<<' '<<a<<' '<<b<<' '<<pairs<<' '<<hits<<"\n"<<std::flush;
 }demand(std::cin.eof(),"complete request");return 0;
 }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}}
