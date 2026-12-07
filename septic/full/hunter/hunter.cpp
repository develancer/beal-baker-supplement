// T360 extends this author's complete T359 x-first traversal; own-source provenance retained.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <memory>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using I=std::int64_t;using W=__int128_t;using Z=mpz_class;using R=mpq_class;
constexpr int MOD=2520;const std::array<int,7> ORDER={0,6,1,2,3,4,5};
I fd(I a,I b){if(!b)throw std::runtime_error("division by zero");if(b<0){a=-a;b=-b;}I q=a/b,r=a%b;return q-(r<0);}
I cd(I a,I b){return -fd(-a,b);}int residue(I a,int m){I r=a%m;return int(r<0?r+m:r);}
std::string dec(W x){if(!x)return "0";bool neg=x<0;if(neg)x=-x;std::string s;while(x){s.push_back(char('0'+x%10));x/=10;}if(neg)s.push_back('-');std::reverse(s.begin(),s.end());return s;}
template<size_t N>void output(std::ostream&o,const std::array<W,N>&v){o<<'[';for(size_t i=0;i<N;++i){if(i)o<<',';o<<dec(v[i]);}o<<']';}
I qfloor(R x){Z z;mpz_fdiv_q(z.get_mpz_t(),x.get_num_mpz_t(),x.get_den_mpz_t());if(!z.fits_slong_p())throw std::runtime_error("rational integer range");return z.get_si();}
I qceil(R x){return -qfloor(-x);}R rat(Z a,Z b){R q(a,b);q.canonicalize();return q;}
I isqrt(I x){if(x<0)throw std::runtime_error("negative square root");if(x==0)return 0;unsigned bits=64-__builtin_clzll((unsigned long long)x);I r=I(1)<<((bits+1)/2);while(true){I n=(r+x/r)/2;if(n>=r)return r;r=n;}}
void cap(I x,I bound){if(x<=-bound||x>=bound)throw std::runtime_error("proved coefficient range violated");}

#include "square.hpp"

struct Rank{
    std::array<I,MOD+1> c{},s{},t{};std::vector<int> rs;I divisor;int period;std::vector<std::uint64_t> bits;
    explicit Rank(const std::vector<int>&values,I div=1):divisor(div),period(0){
        if(div<1||MOD%div)throw std::runtime_error("lattice divisor");
        period=MOD/int(div);bits.resize((period+127)/64);
        std::array<bool,MOD> seen{};for(int r:values){if(r<0||r>=MOD||seen[r])throw std::runtime_error("duplicate/invalid residue");seen[r]=true;}
        for(int r=0;r<MOD;++r){c[r+1]=c[r]+seen[r];s[r+1]=s[r]+(seen[r]?r:0);t[r+1]=t[r]+(seen[r]?I(r)*r:0);if(seen[r])rs.push_back(r);}
        for(int r:rs)if(r%divisor)throw std::runtime_error("nondivisible local residue");
        for(int k=0;k<period+64;++k)if(seen[(k*divisor)%MOD])bits[k/64]|=std::uint64_t(1)<<(k%64);
    }
    std::array<W,3> cumulative(I x)const{
        I q=fd(x,MOD),r=residue(x,MOD),k=r+1;W qq=q,m=MOD;
        return {qq*c[MOD]+c[k],qq*s[MOD]+m*c[MOD]*qq*(qq-1)/2+qq*m*c[k]+s[k],
          qq*t[MOD]+m*s[MOD]*qq*(qq-1)+m*m*c[MOD]*qq*(qq-1)*(2*qq-1)/6+qq*qq*m*m*c[k]+2*qq*m*s[k]+t[k]};
    }
    std::array<W,3> range(I lo,I hi)const{if(lo>hi)return {0,0,0};auto a=cumulative(hi),b=cumulative(lo-1);return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
    std::uint64_t word(I k)const{int r=residue(k,period),offset=r%64;auto result=bits[r/64]>>offset;if(offset)result|=bits[r/64+1]<<(64-offset);return result;}
    template<class Fn>void each(I lo,I hi,Fn fn)const{
        if(lo>hi||rs.empty())return;
        I first=fd(lo,MOD),last=fd(hi,MOD);
        for(I q=first;q<=last;++q){I base=q*MOD;int l=q==first?residue(lo,MOD):0,u=q==last?residue(hi,MOD):MOD-1;
            auto it=std::lower_bound(rs.begin(),rs.end(),l);for(;it!=rs.end()&&*it<=u;++it)fn(base+*it);
        }
    }
};
struct MaskRow{std::uint16_t zero,reject;};
struct WideRow{std::uint32_t zero,reject;};
unsigned step7(unsigned mask,int p){unsigned result=0;for(int k=0;k<p;++k)if(mask>>((7*k)%p)&1)result|=1u<<k;return result;}
struct WideBlock{const WideRow*rows;const std::uint32_t*sevens;unsigned reject(int x,I divisor)const{if(divisor==1)return rows[x].reject;if(divisor!=7||!sevens)throw std::runtime_error("unproved step7 shadow");return sevens[x];}};
struct NewBank{
    int p;bool generic=false;std::vector<WideRow>rows;std::vector<std::uint32_t>sevens;
    struct Sparse{std::vector<WideRow>rows;std::vector<std::uint32_t>sevens;};std::unordered_map<size_t,Sparse>sparse;
    explicit NewBank(int prime):p(prime){}
    void validate(WideRow r)const{if((r.zero&r.reject)||((r.zero|r.reject)>>p))throw std::runtime_error("invalid new mask row");}
    void load(const std::string&path,bool isgeneric){
        generic=isgeneric;size_t quarter=1;for(int k=0;k<5;++k)quarter*=p;
        if(generic){
            std::ifstream in(path);std::string magic;int prime;size_t blocks;in>>magic>>prime>>blocks;if(magic!="T359_TEST_SPARSE"||prime!=p)throw std::runtime_error("generic sparse header");
            for(size_t k=0;k<blocks;++k){size_t at;in>>at;if(at>=4*quarter/p||sparse.count(at))throw std::runtime_error("generic duplicate prefix");Sparse b;b.rows.resize(p);if(at<quarter/p)b.sevens.resize(p);
                for(int x=0;x<p;++x){in>>b.rows[x].zero>>b.rows[x].reject;validate(b.rows[x]);if(!b.sevens.empty())b.sevens[x]=step7(b.rows[x].reject,p);}sparse.emplace(at,std::move(b));}
            if(!in){throw std::runtime_error("incomplete generic sparse rows");}std::string extra;if(in>>extra)throw std::runtime_error("generic extra row");return;
        }
        rows.resize(4*quarter);sevens.resize(quarter);std::ifstream in(path,std::ios::binary);
        std::array<unsigned char,8>bytes{};
        for(size_t k=0;k<rows.size();++k){in.read(reinterpret_cast<char*>(bytes.data()),8);unsigned z=0,r=0;for(int j=0;j<4;++j){z|=unsigned(bytes[j])<<(8*j);r|=unsigned(bytes[j+4])<<(8*j);}rows[k]={z,r};validate(rows[k]);if(k<quarter)sevens[k]=step7(r,p);}
        if(!in||in.peek()!=std::char_traits<char>::eof())throw std::runtime_error("incomplete new mask bank");
    }
    WideBlock block(I tau,I n,I a2,I a3,I a4)const{size_t at=size_t(tau);for(I x:std::array<I,4>{n,a2,a3,a4})at=at*p+residue(x,p);
        if(generic){auto it=sparse.find(at);if(it==sparse.end())throw std::runtime_error("missing generic whole prefix");return {it->second.rows.data(),it->second.sevens.empty()?nullptr:it->second.sevens.data()};}
        return {rows.data()+at*p,tau==0?sevens.data()+at*p:nullptr};
    }
};
struct SieveBank{
    int p;std::vector<MaskRow> rows;
    explicit SieveBank(int prime):p(prime){}
    void load(const std::string&path){
        size_t count=4;for(int k=0;k<5;++k)count*=p;std::vector<unsigned char> raw(4*count);std::ifstream in(path,std::ios::binary);
        in.read(reinterpret_cast<char*>(raw.data()),std::streamsize(raw.size()));if(in.gcount()!=std::streamsize(raw.size())||in.peek()!=std::char_traits<char>::eof())throw std::runtime_error("incomplete sieve bank");
        rows.resize(count);for(size_t k=0;k<count;++k){unsigned z=raw[4*k]+256u*raw[4*k+1],r=raw[4*k+2]+256u*raw[4*k+3];if((z&r)||((z|r)>>p))throw std::runtime_error("invalid sieve row");rows[k]={std::uint16_t(z),std::uint16_t(r)};}
    }
    const MaskRow*block(I tau,I n,I a2,I a3,I a4)const{size_t at=size_t(tau);for(I x:std::array<I,4>{n,a2,a3,a4})at=at*p+residue(x,p);return rows.data()+at*p;}
};
struct Permutations{
    std::array<std::array<std::uint16_t,2048>,11>a{};std::array<std::array<std::uint16_t,8192>,13>b{};
    Permutations(){for(int d=0;d<11;++d)for(unsigned mask=0;mask<2048;++mask)for(int k=0;k<11;++k)if(mask>>((d*k)%11)&1)a[d][mask]|=std::uint16_t(1u<<k);for(int d=0;d<13;++d)for(unsigned mask=0;mask<8192;++mask)for(int k=0;k<13;++k)if(mask>>((d*k)%13)&1)b[d][mask]|=std::uint16_t(1u<<k);}
};
const Permutations permutations;
template<int P>std::uint64_t periodic_word(unsigned mask,I k){
    int r=residue(k,P);unsigned shifted=((mask>>r)|(mask<<(P-r)))&((1u<<P)-1);
    std::uint64_t repeat=0;for(int j=0;j<64;j+=P)repeat|=std::uint64_t(1)<<j;
    return std::uint64_t(shifted)*repeat; // Defined unsigned reduction modulo2^64.
}
int label_at(const MaskRow&m,int r){return m.zero>>r&1?0:m.reject>>r&1?2:1;}
using Classes=std::array<W,9>;
using SieveCounts=std::array<W,5>;
struct Partition{Classes old{};SieveCounts sieve{};};
Partition classify_all(const Rank&rank,I lo,I hi,W count,MaskRow m11,MaskRow m13,const std::array<unsigned,3>&reject,bool norm7,unsigned reject7,int method=0,SquareFiber* square=nullptr,I square_x=0){
    Partition result{};if(lo>hi||count==0)return result;if(norm7&&rank.divisor!=7)throw std::runtime_error("nonintegral normalized quotient");I kl=cd(lo,rank.divisor),ku=fd(hi,rank.divisor);if(kl>ku)throw std::runtime_error("nonzero count in empty lattice");
    I words=(ku-kl)/64+1;
    if(method==1||(method==0&&count<=4*words)){
        rank.each(lo,hi,[&](I y){int a=label_at(m11,residue(y,11)),b=label_at(m13,residue(y,13));++result.old[3*a+b];if(a==2||b==2)return;I k=y/rank.divisor;if(norm7&&(reject7>>residue(k,7)&1)){++result.sieve[0];return;}const std::array<int,3>p={17,19,23};for(int j=0;j<3;++j)if(reject[j]>>residue(k,p[j])&1){++result.sieve[j+1];return;}++result.sieve[4];if(square)square->add(square_x,y);});return result;
    }
    unsigned z11=permutations.a[rank.divisor%11][m11.zero],r11=permutations.a[rank.divisor%11][m11.reject];
    unsigned z13=permutations.b[rank.divisor%13][m13.zero],r13=permutations.b[rank.divisor%13][m13.reject];
    std::array<W,8> c{};
    for(I k=kl;k<=ku;k+=64){
        auto g=rank.word(k);I take=std::min<I>(64,ku-k+1);if(take<64)g&=(std::uint64_t(1)<<take)-1;if(!g)continue;
        auto a=g & periodic_word<11>(z11,k),b=g & periodic_word<11>(r11,k),c0=g & periodic_word<13>(z13,k),d=g & periodic_word<13>(r13,k);
        c[0]+=__builtin_popcountll(a);c[1]+=__builtin_popcountll(b);c[2]+=__builtin_popcountll(c0);c[3]+=__builtin_popcountll(d);
        c[4]+=__builtin_popcountll(a&c0);c[5]+=__builtin_popcountll(a&d);c[6]+=__builtin_popcountll(b&c0);c[7]+=__builtin_popcountll(b&d);
        auto q=g&~b&~d;if(!q)continue;
        if(norm7){auto bad=q&periodic_word<7>(reject7,k);result.sieve[0]+=__builtin_popcountll(bad);q&=~bad;}
        if(q){auto bad=q&periodic_word<17>(reject[0],k);result.sieve[1]+=__builtin_popcountll(bad);q&=~bad;}
        if(q){auto bad=q&periodic_word<19>(reject[1],k);result.sieve[2]+=__builtin_popcountll(bad);q&=~bad;}
        if(q){auto bad=q&periodic_word<23>(reject[2],k);result.sieve[3]+=__builtin_popcountll(bad);q&=~bad;}
        result.sieve[4]+=__builtin_popcountll(q);
        if(square)square->word(square_x,k,rank.divisor,q);
    }
    result.old={c[4],c[0]-c[4]-c[5],c[5],c[2]-c[4]-c[6],count-c[0]-c[1]-c[2]-c[3]+c[4]+c[5]+c[6]+c[7],c[3]-c[5]-c[7],c[6],c[1]-c[6]-c[7],c[7]};
    return result;
}
Classes classify(const Rank&rank,I lo,I hi,W count,MaskRow a,MaskRow b,int method=0){return classify_all(rank,lo,hi,count,a,b,{0,0,0},false,0,method).old;}
int normalized7_prefix(I tau,I a2,I a3,I a4,I n){
    const std::array<I,4>a={tau,a2,a3,a4};for(I v:a)if(v%7)throw std::runtime_error("nonintegral normalized coefficient");
    int r=1,z=residue(n,7);for(size_t k=0;k<a.size();++k){I c=(k%2?-1:1)*(I(k)-6)*(a[k]/7);r=residue(r*z+c,7);}return r*z*z%7;
}
unsigned normalized7_tail(int prefix,I x,int nr){if(x%7)throw std::runtime_error("nonintegral normalized coefficient");static constexpr std::array<unsigned,7>masks={104,52,26,13,70,35,81};return masks[residue(prefix-2*(x/7)*nr,7)];}
unsigned normalized7_mask(I tau,I a2,I a3,I a4,I x,I n){return normalized7_tail(normalized7_prefix(tau,a2,a3,a4,n),x,residue(n,7));}
struct Node{std::array<int,9> child;unsigned mask=0;Node(){child.fill(-1);}};
struct Group{std::string id;int mod;std::vector<Node> nodes{Node()};void insert(const std::array<int,7>&row){int at=0;for(int k:ORDER){int r=row[k];if(r<0||r>=mod)throw std::runtime_error("local coordinate range");int next=nodes[at].child[r];if(next<0){next=(int)nodes.size();nodes[at].child[r]=next;nodes[at].mask|=1u<<r;nodes.emplace_back();}at=next;}if(nodes[at].mask)throw std::runtime_error("duplicate local row");nodes[at].mask=1;}};
struct Job{std::string id;std::array<I,7>d;std::vector<int>groups,traces;bool norm7=false;};
struct Context{std::string id;int job,tau,nmax;R q;std::array<I,3> eval;std::vector<std::array<I,6>> b;std::vector<int>pilot;I qint,strong,trace_s2;int maxb3=0,maxb4=0;};
using Nodes=std::array<int,4>;
struct SampleSpec{std::uint64_t survivors;std::vector<std::pair<std::uint64_t,std::uint64_t>> windows;};
using SamplePlan=std::map<std::array<I,3>,SampleSpec>;
struct Engine{
    SquareMetrics square_metrics;int enumeration_method=0;
    std::vector<Group> groups;std::vector<Job> jobs;std::vector<Context> contexts;
    SieveBank sieve11{11},sieve13{13};NewBank sieve17{17},sieve19{19},sieve23{23};
    int active=-1;std::unordered_map<std::uint64_t,std::shared_ptr<Rank>> cache;
    std::vector<I> coupled;std::array<Z,513>A,Den;std::array<I,513>basic;Z factor;
    void load(const std::string&path){
        std::ifstream in(path);std::string magic;int version;in>>magic>>version;if(magic!="T360"||version!=1)throw std::runtime_error("config header");
        std::string mask11,mask13;in>>std::quoted(mask11)>>std::quoted(mask13);sieve11.load(mask11);sieve13.load(mask13);
        bool generic;std::string mask17,mask19,mask23;in>>generic>>std::quoted(mask17)>>std::quoted(mask19)>>std::quoted(mask23);sieve17.load(mask17,generic);sieve19.load(mask19,generic);sieve23.load(mask23,generic);
        int ng;in>>ng;for(int i=0;i<ng;++i){Group g;int count;in>>g.id>>g.mod>>count;if(g.mod<1||g.mod>9||MOD%g.mod)throw std::runtime_error("local modulus");for(int j=0;j<count;++j){std::array<int,7>r;for(auto&x:r)in>>x;g.insert(r);}groups.push_back(std::move(g));}
        int nj;in>>nj;for(int i=0;i<nj;++i){Job j;int n;in>>j.id;for(auto&d:j.d){in>>d;if(d<1||MOD%d)throw std::runtime_error("coefficient divisor");}in>>n;if(n>4)throw std::runtime_error("too many local groups");for(int k=0;k<n;++k){int v;in>>v;j.groups.push_back(v);}in>>n;for(int k=0;k<n;++k){int v;in>>v;j.traces.push_back(v);}j.norm7=std::all_of(j.d.begin(),j.d.begin()+6,[](I d){return d%7==0;});if(j.d[5]!=1&&j.d[5]!=7)throw std::runtime_error("terminal divisor outside proved domain");jobs.push_back(j);}
        int nc;in>>nc;for(int i=0;i<nc;++i){Context c;std::string n,d;int pc;in>>c.id>>c.job>>c.tau>>n>>d>>c.nmax;c.q=rat(Z(n),Z(d));if(jobs[c.job].d[5]==7&&c.tau!=0)throw std::runtime_error("step7 shadow requires trace0");if(c.q<7||c.q>=176||c.tau<0||c.tau>3||c.nmax<1||c.nmax>=78000)throw std::runtime_error("context range");for(auto&v:c.eval)in>>v;in>>pc;for(int j=0;j<pc;++j){int v;in>>v;c.pilot.push_back(v);}c.b.resize(c.nmax+1);const std::array<I,6>caps={I(1)<<31,I(1)<<17,I(1)<<12,I(1)<<15,I(1)<<19,I(1)<<23};for(int j=1;j<=c.nmax;++j)for(int k=0;k<6;++k){in>>c.b[j][k];if(c.b[j][k]<0||c.b[j][k]>=caps[k])throw std::runtime_error("accepted envelope range");if(k==2)c.maxb3=std::max(c.maxb3,(int)c.b[j][k]);if(k==3)c.maxb4=std::max(c.maxb4,(int)c.b[j][k]);}c.qint=qfloor(c.q);c.strong=qfloor(c.q*c.q*c.q/49);c.trace_s2=qceil(rat(2*c.tau*c.tau,7)-c.q);contexts.push_back(std::move(c));}
        if(!in){throw std::runtime_error("truncated config");}
        std::string extra;if(in>>extra)throw std::runtime_error("trailing config");
    }
    Nodes advance(const Job&j,Nodes p,I x)const{for(size_t k=0;k<j.groups.size();++k){auto&g=groups[j.groups[k]];p[k]=p[k]<0?-1:g.nodes[p[k]].child[residue(x,g.mod)];}return p;}
    std::vector<std::string> local_reasons(const Job&j,Nodes p)const{std::vector<std::string>r;for(size_t k=0;k<j.groups.size();++k)if(p[k]<0)r.push_back("local:"+groups[j.groups[k]].id);return r;}
    std::shared_ptr<Rank> ranks(const Job&j,Nodes p,I div){
        std::uint64_t key=std::uint64_t(div)<<36;std::array<unsigned,4> masks{};
        for(size_t k=0;k<j.groups.size();++k){auto&g=groups[j.groups[k]];masks[k]=p[k]<0?0:g.nodes[p[k]].mask;key|=std::uint64_t(masks[k])<<(9*k);}
        auto it=cache.find(key);if(it!=cache.end())return it->second;
        std::vector<int>rs;for(int r=0;r<MOD;++r){bool ok=r%div==0;for(size_t k=0;ok&&k<j.groups.size();++k)ok=(masks[k]>>(r%groups[j.groups[k]].mod))&1;if(ok)rs.push_back(r);}
        auto ptr=std::make_shared<Rank>(rs,div);if(cache.size()>=4096)cache.clear();cache.emplace(key,ptr);return ptr;
    }
    void activate(int ci){if(active==ci)return;active=ci;cache.clear();auto&c=contexts[ci];coupled.assign(513*(c.maxb3+1),std::numeric_limits<I>::max());Z q=c.q.get_num(),d=c.q.get_den();factor=2*d*d*d;for(int s=-256;s<=256;++s){int k=s+256;Z t=q+Z(s)*d;Den[k]=d*d*t;A[k]=(q-Z(s)*d)*(q-Z(s)*d)*t;basic[k]=qceil(-rat((q-Z(s)*d)*(q-Z(s)*d),d*d));}}
    I lower4(Context&c,I s2,I s3){if(s2<-256||s2>256||std::abs(s3)>c.maxb3)throw std::runtime_error("coupled index range");int a=int(s2)+256;if(Den[a]<=0)return std::numeric_limits<I>::max();size_t index=size_t(a)*(c.maxb3+1)+std::abs(s3);I&v=coupled[index];if(v==std::numeric_limits<I>::max()){Z z=factor*Z(s3*s3)-A[a];v=z>Z(c.maxb4)*Den[a]?c.maxb4+1:std::max(basic[a],qceil(rat(z,Den[a])));}return v;}
    static void reasons_out(std::ostream&o,const std::vector<std::string>&v){o<<'[';for(size_t i=0;i<v.size();++i){if(i)o<<',';o<<'"'<<v[i]<<'"';}o<<']';}
    void unit(int ci,I n,std::ostream&out,I& totalCandidates,I& totalSquares,const SamplePlan*sample=nullptr){
        if(ci<0||ci>=(int)contexts.size()){throw std::runtime_error("context index");}
        activate(ci);auto&c=contexts[ci];auto&job=jobs[c.job];I tau=c.tau,N=std::abs(n);int sign=n<0?-1:1;
        square_metrics.context=c.id;
        Nodes roots{};auto trace=advance(job,roots,tau);bool traceok=tau%job.d[0]==0&&std::find(job.traces.begin(),job.traces.end(),tau)!=job.traces.end()&&local_reasons(job,trace).empty();auto pn=advance(job,trace,n);std::vector<std::string>why;if(!traceok)why.push_back("prefix_invalid");if(N<1||N>c.nmax)why.push_back("norm");if(n%job.d[6])why.push_back("divisor");auto lr=local_reasons(job,pn);why.insert(why.end(),lr.begin(),lr.end());
        std::array<W,6>depth{},total{};Classes unit_classes{};SieveCounts unit_sieve{};Squares unit_square{};
        if(why.empty()){
            depth[0]=1;auto b=c.b[N];I s1=-tau,C2=tau*tau;
            I lo2=cd(C2-c.qint,2),hi2=std::min(fd(C2+c.qint,2),fd(C2-c.trace_s2,2));
            auto r2=ranks(job,pn,job.d[1]);r2->each(lo2,hi2,[&](I a2){
                if(sample){auto it=sample->lower_bound({a2,std::numeric_limits<I>::min(),std::numeric_limits<I>::min()});if(it==sample->end()||it->first[0]!=a2)return;}
                cap(a2,I(1)<<7);++depth[1];I s2=C2-2*a2;auto p2=advance(job,pn,a2);I C3=-tau*s2-a2*s1;
                I lo3=cd(C3-b[2],3),hi3=fd(C3+b[2],3);if(tau==0)hi3=std::min(hi3,fd(C3,3));auto r3=ranks(job,p2,job.d[2]);
                r3->each(lo3,hi3,[&](I a3){
                    if(sample){auto it=sample->lower_bound({a2,a3,std::numeric_limits<I>::min()});if(it==sample->end()||it->first[0]!=a2||it->first[1]!=a3)return;}
                    cap(a3,I(1)<<11);++depth[2];I s3=C3-3*a3;auto p3=advance(job,p2,a3);I C4=-tau*s3-a2*s2-a3*s1;I lower=lower4(c,s2,s3);if(lower==std::numeric_limits<I>::max())return;
                    I lo4=cd(C4-b[3],4),hi4=std::min(fd(C4+b[3],4),fd(C4-lower,4));auto r4=ranks(job,p3,job.d[3]);
                    r4->each(lo4,hi4,[&](I a4){
                        const SampleSpec*spec=nullptr;if(sample){auto it=sample->find({a2,a3,a4});if(it==sample->end())return;spec=&it->second;}
                        ++square_metrics.prefixes;
                        cap(a4,I(1)<<15);++depth[3];I s4=C4-4*a4;auto p4=advance(job,p3,a4);I C5=-tau*s4-a2*s3-a3*s2-a4*s1;I C60=-tau*C5-a2*s4-a3*s3-a4*s2;
                        I lo5=cd(C5-b[4],5),hi5=fd(C5+b[4],5);if(n>0)lo5=std::max(lo5,cd(-b[0],2*n));else hi5=std::min(hi5,fd(-b[0],2*n));auto rx=ranks(job,p4,job.d[4]);W admitted=rx->range(lo5,hi5)[0];depth[4]+=admitted;square_metrics.admitted_a5+=std::uint64_t(admitted);std::array<W,6>w{};
                        I capy=std::min(b[1],c.strong),sm=-1+tau-a2+a3-a4+n,sp=1+tau+a2+a3+a4+n;Classes prefix_classes{};SieveCounts prefix_sieve{};SquareFiber squares({tau,a2,a3,a4,n},job.norm7,square_metrics,spec?(spec->survivors>37?2:1):0,spec?&spec->windows:nullptr);
                        const auto*block11=sieve11.block(tau,n,a2,a3,a4);const auto*block13=sieve13.block(tau,n,a2,a3,a4);
                        auto block17=sieve17.block(tau,n,a2,a3,a4),block19=sieve19.block(tau,n,a2,a3,a4),block23=sieve23.block(tau,n,a2,a3,a4);int nr=residue(n,7),normalized_prefix=job.norm7?normalized7_prefix(tau,a2,a3,a4,n):0;
                        rx->each(lo5,hi5,[&](I x){
                            auto before=squares.seen;cap(x,I(1)<<19);I lo=std::max({-capy,cd(C60+6*tau*x-b[5],6),sm+x-c.eval[0],-sp-x-c.eval[2]});I hi=std::min({capy,fd(C60+6*tau*x+b[5],6),sm+x+c.eval[0],-sp-x+c.eval[2]});if(lo>hi)return;
                            I upper=2*n*x+b[0],lowerx=2*n*x-b[0];if(upper<0)return;I h=isqrt(upper);lo=std::max(lo,-h);hi=std::min(hi,h);if(lo>hi)return;
                            auto py=advance(job,p4,x);auto ry=ranks(job,py,job.d[5]);std::array<W,3>v{};
                            MaskRow row11=block11[residue(x,11)],row13=block13[residue(x,13)];
                            std::array<unsigned,3> reject={block17.reject(residue(x,17),job.d[5]),block19.reject(residue(x,19),job.d[5]),block23.reject(residue(x,23),job.d[5])};unsigned reject7=job.norm7?normalized7_tail(normalized_prefix,x,nr):0;
                            auto section=[&](I low,I high){auto value=ry->range(low,high);auto cc=classify_all(*ry,low,high,value[0],row11,row13,reject,job.norm7,reject7,enumeration_method,&squares,x);for(int k=0;k<9;++k)prefix_classes[k]+=cc.old[k];for(int k=0;k<5;++k)prefix_sieve[k]+=cc.sieve[k];return value;};
                            if(lowerx<=0)v=section(lo,hi);else{I l=isqrt(lowerx);if(l*l<lowerx)++l;auto a=section(lo,std::min(hi,-l)),bb=section(std::max(lo,l),hi);for(int k=0;k<3;++k)v[k]=a[k]+bb[k];}
                            if(squares.seen>before)++square_metrics.a5_with_survivors;
                            W xx=x;w[0]+=v[0];w[1]+=xx*v[0];w[2]+=v[1];w[3]+=xx*xx*v[0];w[4]+=xx*v[1];w[5]+=v[2];
                        });
                        squares.finish();W square_sum=0;for(int k=0;k<7;++k){square_sum+=squares.counts[k];unit_square[k]+=squares.counts[k];}if(squares.seen!=prefix_sieve[4]||square_sum!=squares.selected)throw std::runtime_error("square iterator count mismatch");if(spec){std::uint64_t wanted=0;for(auto ab:spec->windows)wanted+=ab.second-ab.first;if(squares.seen!=spec->survivors||squares.selected!=wanted)throw std::runtime_error("performance rank window mismatch");}
                        W checksum=0;for(int k=0;k<9;++k){if(prefix_classes[k]<0)throw std::runtime_error("negative class count");checksum+=prefix_classes[k];unit_classes[k]+=prefix_classes[k];}if(checksum!=w[0])throw std::runtime_error("class partition lost a pair");
                        W sum_sieve=0;for(int k=0;k<5;++k){if(prefix_sieve[k]<0)throw std::runtime_error("negative sieve count");sum_sieve+=prefix_sieve[k];unit_sieve[k]+=prefix_sieve[k];}if(sum_sieve!=prefix_classes[0]+prefix_classes[1]+prefix_classes[3]+prefix_classes[4])throw std::runtime_error("sieve partition lost a pair");
                        depth[5]+=w[0];
                        for(const auto& hit:squares.roster) {
                            out<<job.id<<' '<<tau<<' '<<a2<<' '<<a3<<' '<<a4<<' '<<hit.x<<' '<<hit.y<<' '<<n<<'\n';
                        }
                    });
                });
            });
        }
        totalCandidates+=static_cast<I>(depth[5]); totalSquares+=static_cast<I>(unit_square[6]);
    }
};

int main(int argc,char** argv) {
  try {
    if(argc!=2) throw std::runtime_error("Usage: hunter CONFIG");
    Engine engine; engine.load(argv[1]);
    std::cout << "ready\n" << std::flush;
    int ci, first, last; std::string path;
    while(std::cin >> ci >> first >> last >> std::quoted(path)) {
      if(ci<0 || ci>=static_cast<int>(engine.contexts.size()) || first<1 || last>engine.contexts[ci].nmax || first>last) throw std::runtime_error("invalid norm block");
      std::ofstream out(path); if(!out) throw std::runtime_error("opening square roster");
      I candidates=0,squares=0;
      for(int n=first;n<=last;++n) { engine.unit(ci,-n,out,candidates,squares); engine.unit(ci,n,out,candidates,squares); }
      out<<"# "<<ci<<' '<<first<<' '<<last<<' '<<candidates<<' '<<squares<<'\n'; out.close();
      if(!out) throw std::runtime_error("writing square roster");
      std::cout<<ci<<' '<<first<<' '<<last<<' '<<candidates<<' '<<squares<<'\n'<<std::flush;
    }
    if(!std::cin.eof()) throw std::runtime_error("invalid block request");
  } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
