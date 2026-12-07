// T360 native exact evaluator: FLINT integer Euclidean resultants and Newton interpolation.
#pragma once
#include <flint/fmpz.h>
#include <flint/fmpz_poly.h>
#include <chrono>
#include <utility>

using Squares=std::array<W,7>;
struct SquarePoint{I x,y;Z discriminant,root;};
constexpr std::array<int,3> SQMOD={33263,82861,190747};
constexpr std::array<int,8> XDEG={7,6,6,4,3,2,1,0};
bool support(int i,int j){return i>=0&&j>=0&&i<8&&j<8&&5*i+6*j<=42&&!(i==7&&j==1);}
struct SquareTables{
    std::array<std::vector<std::uint64_t>,3> bits;
    SquareTables(){for(int k=0;k<3;++k){I m=SQMOD[k];bits[k].resize((m+63)/64);for(I x=0;x<m;++x){I r=x*x%m;bits[k][r/64]|=std::uint64_t(1)<<(r%64);}}}
    bool pass(int k,unsigned r)const{return bits[k][r/64]>>(r%64)&1;}
};
const SquareTables square_tables;
struct SquareMetrics{
    std::uint64_t survivors=0,resultants=0,polynomials=0,direct_points=0,exact_points=0;
    std::array<std::uint64_t,3> modular_points{};
    double setup_seconds=0,direct_seconds=0,exact_seconds=0;
    std::array<double,3> modular_seconds{};
    bool timed=false;
    std::uint64_t prefixes=0,admitted_a5=0,a5_with_survivors=0;
    std::ostream*trace=nullptr;std::string context;
};
using Clock=std::chrono::steady_clock;
double elapsed(Clock::time_point a){return std::chrono::duration<double>(Clock::now()-a).count();}
struct ResultantOracle{
    std::array<I,5> p;bool normalized;fmpz_poly_t f,g;fmpz_t result;
    ResultantOracle(std::array<I,5> prefix,bool norm):p(prefix),normalized(norm){
        if(norm)for(int i=0;i<4;++i)if(p[i]%7)throw std::runtime_error("nonintegral normalized prefix");
        fmpz_poly_init(f);fmpz_poly_init(g);fmpz_init(result);
        fmpz_poly_set_coeff_si(f,7,1);fmpz_poly_set_coeff_si(f,0,p[4]);
        for(int i=0;i<4;++i)fmpz_poly_set_coeff_si(f,6-i,p[i]);
    }
    ~ResultantOracle(){fmpz_poly_clear(f);fmpz_poly_clear(g);fmpz_clear(result);}
    ResultantOracle(const ResultantOracle&)=delete;
    Z value(I x,I y){
        if(normalized&&(x%7||y%7))throw std::runtime_error("nonintegral normalized tail");
        fmpz_poly_set_coeff_si(f,2,x);fmpz_poly_set_coeff_si(f,1,y);
        const std::array<I,7>a={1,p[0],p[1],p[2],p[3],x,y};
        for(int i=0;i<7;++i){I v=(7-i)*a[i];if(normalized)v/=7;fmpz_poly_set_coeff_si(g,6-i,v);}
        fmpz_poly_resultant_euclidean(result,f,g);Z z;fmpz_get_mpz(z.get_mpz_t(),result);return normalized?z:-z;
    }
};
struct SquarePolynomial{
    std::array<std::array<Z,8>,8> c{};
    std::array<std::array<std::array<unsigned,8>,8>,3> reduced{};
    bool normalized;
    SquarePolynomial(ResultantOracle&oracle,SquareMetrics&metrics):normalized(oracle.normalized){
        auto start=Clock::now();std::array<std::array<Z,8>,8> v{},dx{},difference{};
        I scale=normalized?7:1;
        for(int i=0;i<8;++i)for(int j=0;j<8;++j)if(support(i,j)){v[i][j]=oracle.value(scale*i,scale*j);++metrics.resultants;}
        for(int j=0;j<8;++j){std::array<Z,8> temp;int degree=XDEG[j];for(int i=0;i<=degree;++i)temp[i]=v[i][j];
            for(int k=0;k<=degree;++k){dx[k][j]=temp[0];for(int i=0;i<degree-k;++i)temp[i]=temp[i+1]-temp[i];}}
        for(int i=0;i<8;++i){std::array<Z,8> temp;int degree=0;while(degree+1<8&&support(i,degree+1))++degree;for(int j=0;j<=degree;++j)temp[j]=dx[i][j];
            for(int k=0;k<=degree;++k){difference[i][k]=temp[0];for(int j=0;j<degree-k;++j)temp[j]=temp[j+1]-temp[j];}}
        std::array<std::array<I,8>,8> falling{};std::array<unsigned long,8> fact{};falling[0][0]=1;fact[0]=1;
        for(int i=1;i<8;++i){fact[i]=fact[i-1]*i;for(int u=0;u<i;++u){falling[i][u]-=(i-1)*falling[i-1][u];falling[i][u+1]+=falling[i-1][u];}}
        for(int i=0;i<8;++i)for(int j=0;j<8;++j)if(support(i,j)){
            auto divisor=fact[i]*fact[j];auto&z=difference[i][j];if(!mpz_divisible_ui_p(z.get_mpz_t(),divisor))throw std::runtime_error("nonintegral Newton coefficient");Z a=z/divisor;
            for(int u=0;u<=i;++u)for(int w=0;w<=j;++w)if(falling[i][u]&&falling[j][w])c[u][w]+=a*falling[i][u]*falling[j][w];
        }
        for(int k=0;k<3;++k)for(int i=0;i<8;++i)for(int j=0;j<8;++j)reduced[k][i][j]=unsigned(mpz_fdiv_ui(c[i][j].get_mpz_t(),SQMOD[k]));
        ++metrics.polynomials;if(metrics.timed)metrics.setup_seconds+=elapsed(start);
    }
    std::array<Z,8> specialize(I x)const{
        if(normalized){if(x%7)throw std::runtime_error("normalized x domain");x/=7;}
        std::array<Z,8>a{};for(int j=0;j<8;++j)for(int i=XDEG[j];i>=0;--i)a[j]=a[j]*x+c[i][j];return a;
    }
    Z value(I x,I y)const{auto a=specialize(x);return at(a,y);}
    Z at(const std::array<Z,8>&a,I y)const{if(normalized){if(y%7)throw std::runtime_error("normalized y domain");y/=7;}Z v=0;for(int j=7;j>=0;--j)v=v*y+a[j];return v;}
    template<unsigned M>std::array<unsigned,8> specialize_mod(int k,I x)const{
        if(normalized){if(x%7)throw std::runtime_error("normalized modular x domain");x/=7;}
        unsigned r=residue(x,M);std::array<unsigned,8>a{};
        for(int j=0;j<8;++j)for(int i=XDEG[j];i>=0;--i)a[j]=unsigned((std::uint64_t(a[j])*r+reduced[k][i][j])%M);
        return a;
    }
    template<unsigned M>unsigned at_mod(const std::array<unsigned,8>&a,I y)const{
        if(normalized){if(y%7)throw std::runtime_error("normalized modular y domain");y/=7;}
        unsigned r=residue(y,M),v=0;for(int j=7;j>=0;--j)v=unsigned((std::uint64_t(v)*r+a[j])%M);
        return normalized?v:unsigned((std::uint64_t(M-v)*7)%M);
    }
};
struct SquareFiber{
    std::array<I,5> prefix;bool normalized;SquareMetrics&metrics;int method;
    std::unique_ptr<ResultantOracle>oracle;std::unique_ptr<SquarePolynomial>polynomial;
    std::vector<std::pair<I,I>>pending;Squares counts{};std::vector<SquarePoint>roster;
    I previous_x=std::numeric_limits<I>::min();std::array<bool,3> ready{};bool exact_ready=false;
    std::array<std::array<unsigned,8>,3> specialized{};std::array<Z,8> exact_coefficients{};
    const std::vector<std::pair<std::uint64_t,std::uint64_t>>*windows=nullptr;
    std::uint64_t seen=0,selected=0;size_t window_index=0;
    SquareFiber(std::array<I,5> p,bool norm,SquareMetrics&m,int mode=0,const std::vector<std::pair<std::uint64_t,std::uint64_t>>*w=nullptr):prefix(p),normalized(norm),metrics(m),method(mode),windows(w){}
    ResultantOracle&get_oracle(){if(!oracle)oracle=std::make_unique<ResultantOracle>(prefix,normalized);return *oracle;}
    void exact_decision(I x,I y,const Z&value){
        ++metrics.exact_points;Z f=normalized?value:Z(-7*value);
        if(f==0){++counts[3];return;}if(f<0){++counts[4];return;}
        if(!mpz_perfect_square_p(f.get_mpz_t())){++counts[5];return;}
        Z root;mpz_sqrt(root.get_mpz_t(),f.get_mpz_t());Z d=value;
        if(normalized){root*=2401;d=-823543*value;}
        if(root<=0||root*root!=-7*d)throw std::runtime_error("exact square witness mismatch");
        ++counts[6];roster.push_back({x,y,d,root});
    }
    void direct(I x,I y){
        auto start=Clock::now();Z value=get_oracle().value(x,y);++metrics.resultants;++metrics.direct_points;
        if(metrics.timed)metrics.direct_seconds+=elapsed(start);
        Z f=normalized?value:Z(-7*value);
        for(int k=0;k<3;++k){auto tick=metrics.timed?Clock::now():Clock::time_point{};++metrics.modular_points[k];bool pass=square_tables.pass(k,unsigned(mpz_fdiv_ui(f.get_mpz_t(),SQMOD[k])));if(metrics.timed)metrics.modular_seconds[k]+=elapsed(tick);if(!pass){++counts[k];return;}}
        auto tick=metrics.timed?Clock::now():Clock::time_point{};exact_decision(x,y,value);if(metrics.timed)metrics.exact_seconds+=elapsed(tick);
    }
    template<int K,unsigned M>bool modular(I x,I y){
        auto tick=metrics.timed?Clock::now():Clock::time_point{};++metrics.modular_points[K];
        if(!ready[K]){specialized[K]=polynomial->specialize_mod<M>(K,x);ready[K]=true;}
        bool pass=square_tables.pass(K,polynomial->at_mod<M>(specialized[K],y));if(metrics.timed)metrics.modular_seconds[K]+=elapsed(tick);if(!pass)++counts[K];return pass;
    }
    void interpolated(I x,I y){
        if(x!=previous_x){previous_x=x;ready.fill(false);exact_ready=false;}
        if(!modular<0,33263>(x,y)||!modular<1,82861>(x,y)||!modular<2,190747>(x,y))return;
        auto tick=metrics.timed?Clock::now():Clock::time_point{};
        if(!exact_ready){exact_coefficients=polynomial->specialize(x);exact_ready=true;}
        exact_decision(x,y,polynomial->at(exact_coefficients,y));if(metrics.timed)metrics.exact_seconds+=elapsed(tick);
    }
    void add(I x,I y){
        auto index=seen++;
        if(windows){while(window_index<windows->size()&&(*windows)[window_index].second<=index)++window_index;if(window_index==windows->size()||index<(*windows)[window_index].first)return;}
        ++selected;
        if(metrics.trace)*metrics.trace<<'['<<'"'<<metrics.context<<'"'<<','<<prefix[4]<<','<<prefix[1]<<','<<prefix[2]<<','<<prefix[3]<<','<<x<<','<<y<<"]\n";
        ++metrics.survivors;
        if(method==1){direct(x,y);return;}
        if(polynomial){interpolated(x,y);return;}
        pending.emplace_back(x,y);
        if(method==2||pending.size()>37){polynomial=std::make_unique<SquarePolynomial>(get_oracle(),metrics);for(auto [xx,yy]:pending)interpolated(xx,yy);pending.clear();}
    }
    void word(I x,I k,I divisor,std::uint64_t bits){
        auto count=std::uint64_t(__builtin_popcountll(bits));
        if(windows){while(window_index<windows->size()&&(*windows)[window_index].second<=seen)++window_index;if(window_index==windows->size()||seen+count<=(*windows)[window_index].first){seen+=count;return;}}
        while(bits){int bit=__builtin_ctzll(bits);add(x,divisor*(k+bit));bits&=bits-1;}
    }
    void finish(){
        for(auto [x,y]:pending)direct(x,y);
        pending.clear();
        std::sort(roster.begin(),roster.end(),[](const SquarePoint&a,const SquarePoint&b){return std::pair<I,I>{a.x,a.y}<std::pair<I,I>{b.x,b.y};});
        for(size_t k=1;k<roster.size();++k)if(roster[k-1].x==roster[k].x&&roster[k-1].y==roster[k].y)throw std::runtime_error("duplicate square pair");
        if(W(roster.size())!=counts[6])throw std::runtime_error("roster count mismatch");
    }
    void output_roster(std::ostream&out)const{out<<'[';for(size_t k=0;k<roster.size();++k){if(k)out<<',';auto&p=roster[k];out<<'['<<p.x<<','<<p.y<<','<<p.discriminant<<','<<p.root<<']';}out<<']';}
};
