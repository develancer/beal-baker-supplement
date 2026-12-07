#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

constexpr unsigned B_MAX = 29581293;
constexpr unsigned MODULI = 80;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}
bool prime(unsigned n) {
    for (unsigned d=2; d*d<=n; ++d) if (n%d==0) return false;
    return n>=2;
}
unsigned power_mod(unsigned x, unsigned n, unsigned p) {
    unsigned result=1;
    while (n) {
        if (n&1) result=result*x%p;
        x=x*x%p; n>>=1;
    }
    return result;
}
unsigned decimal_mod(const std::string& number, unsigned p) {
    unsigned r=0;
    for (char c : number) {
        require(c>='0' && c<='9',"nondecimal support");
        r=(r*10 + unsigned(c-'0'))%p;
    }
    return r;
}

struct Modulus {
    unsigned p;
    uint64_t reciprocal;
    std::vector<uint8_t> table;

    explicit Modulus(unsigned p): p(p),reciprocal((uint64_t(1)<<32)/p),table(size_t(p)*p) {
        std::vector<bool> image(p);
        for (unsigned u=1; u+1<p; ++u)
            image[power_mod(u,3,p)*power_mod(u+1,5,p)%p]=true;
        std::vector<unsigned> inverse_power(p);
        for (unsigned i=1;i<p;++i)
            inverse_power[i]=power_mod(power_mod(i,p-2,p),103,p);
        for (unsigned n=1;n<p;++n) {
            unsigned numerator=power_mod(n,15,p);
            for (unsigned b=1;b<p;++b) {
                unsigned k=numerator*inverse_power[b]%p;
                table[size_t(n)*p+b]=unsigned(image[k]) | (unsigned(image[p-k])<<1);
            }
        }
    }
    unsigned residue(unsigned value) const {
        // floor(2^32/p) underestimates the quotient by at most one for value<2^32.
        unsigned q=(uint64_t(value)*reciprocal)>>32, r=value-q*p;
        return r>=p ? r-p : r;
    }
};
struct Active {
    const Modulus* m;
    const uint8_t* masks;
};
std::vector<Active> select(const std::vector<Modulus>& mods,const std::string& n) {
    std::vector<Active> active;
    for (const auto& m : mods) {
        unsigned r=decimal_mod(n,m.p);
        if (r) active.push_back({&m,m.table.data()+size_t(r)*m.p});
    }
    return active;
}
unsigned sieve(const std::vector<Active>& active,unsigned b) {
    unsigned signs=3;
    for (const auto& a:active) {
        signs &= a.masks[a.m->residue(b)];
        if (!signs) break;
    }
    return signs;
}

struct Census {
    uint64_t divisors=0, plus=0, minus=0;
    unsigned largest=0;
};

void visit(int id,const std::vector<unsigned>& factors,size_t start,unsigned b,
           const std::vector<Active>& active,Census& census,unsigned limit) {
    ++census.divisors;
    census.largest=std::max(census.largest,b);
    unsigned signs=sieve(active,b);
    if (signs) {
        census.plus += bool(signs&1);
        census.minus += bool(signs&2);
        std::cout << "C " << id << ' ' << b << ' ' << signs << '\n';
    }
    unsigned allowed=limit/b;
    for (size_t j=start;j<factors.size() && factors[j]<=allowed;++j)
        visit(id,factors,j+1,b*factors[j],active,census,limit);
}

std::vector<Modulus> make_moduli() {
    std::vector<Modulus> mods;
    for (unsigned p=401;mods.size()<MODULI;++p) if (prime(p)) mods.emplace_back(p);
    return mods;
}

void controls(const std::vector<Modulus>& mods) {
    for (const auto& m:mods) {
        for (unsigned x:std::array<unsigned,9>{0,1,m.p-1,m.p,m.p+1,B_MAX-1,B_MAX,B_MAX+1,std::numeric_limits<unsigned>::max()})
            require(m.residue(x)==x%m.p,"reduction boundary");
        for (unsigned x=0;x<3*m.p;++x) require(m.residue(x)==x%m.p,"small reduction");
        // The first entry is the valuation of |a b c| at 2.
        for (auto v:std::array<std::array<unsigned,3>,3>{{{69,10,1},{62,9,1},{75,11,2}}}) {
            unsigned n=power_mod(2,v[0],m.p);
            auto mask=m.table[size_t(n)*m.p+m.residue(1U<<v[1])];
            require(mask&v[2],"lost a prescribed positive witness");
        }
    }
    for (const auto& m : mods) {
        const unsigned p=m.p;
        if (p!=401 && p!=409 && p!=929) continue;
        std::vector<unsigned> inv(p),fifth(p),cube(p),eleventh(p);
        for (unsigned a=1;a<p;++a) {
            inv[a]=power_mod(a,p-2,p); fifth[a]=power_mod(a,5,p);
            cube[a]=power_mod(a,3,p); eleventh[a]=power_mod(a,11,p);
        }
        for (unsigned n : std::array<unsigned,2>{1,210}) {
            std::vector<bool> direct(p);
            for (unsigned b=1;b<p;++b) {
                unsigned ac=n*inv[b]%p;
                for (unsigned a=1;a<p && !direct[b];++a)
                    direct[b]=(fifth[a]+eleventh[b])%p == cube[ac*inv[a]%p];
            }
            for (unsigned b=1;b<p;++b) {
                unsigned expected=unsigned(direct[b]) | (unsigned(direct[p-b])<<1);
                require(m.table[size_t(n)*p+b]==expected,"signed normalized residue mismatch");
            }
        }
    }
    for (auto n:std::array<unsigned,4>{2,6,21,30030}) {
        std::vector<unsigned> factors;
        for (unsigned p=2;p<=n;++p) if (n%p==0 && prime(p)) factors.push_back(p);
        auto active=select(mods,std::to_string(n));
        Census census;
        visit(n,factors,0,1,active,census,B_MAX);
        require(census.divisors==(1ULL<<factors.size()) && census.largest==n,"toy divisor census");
        std::cout << "T " << n << ' ' << census.divisors << ' ' << census.largest << ' '
                  << census.plus << ' ' << census.minus << '\n';
    }
    // A cap exactly equal to a divisor must include it, a cap one less must drop it.
    std::vector<unsigned> f={2,3,5,7};
    auto a=select(mods,"210");
    Census below,at;
    visit(-1,f,0,1,a,below,29);
    visit(-2,f,0,1,a,at,30);
    require(at.divisors==below.divisors+1 && at.largest==30 && below.largest==21,"divisor boundary");
    std::cout << "PASS 3 positive placements, 4 literal counts, cap and reduction boundaries, "
              << mods.size() << " primes " << mods.front().p << ".." << mods.back().p << '\n';
}

int main(int argc,char** argv) {
    try {
        auto mods=make_moduli();
        if (argc==2 && std::string(argv[1])=="pilot") {controls(mods);return 0;}
        require(argc==3,"pass inclusive start and exclusive end");
        int begin=std::stoi(argv[1]),end=std::stoi(argv[2]),rows=0;
        require(0<=begin && begin<end && end<=14837,"index range");
        std::string line;
        while (std::getline(std::cin,line)) {
            std::istringstream input(line);
            int index;
            std::string n;
            require(bool(input>>index>>n),"bad input row");
            if (index<begin || index>=end) continue;
            require(index==begin+rows,"missing input index");
            std::vector<unsigned> factors;
            unsigned p;
            while (input>>p) {
                require(p<=397 && prime(p) && (factors.empty() || p>factors.back()),"invalid prime support");
                factors.push_back(p);
            }
            require(factors.size()==32,"wrong number of prime factors");
            auto active=select(mods,n);
            require(active.size()==MODULI,"unexpected ramification");
            Census cs;
            visit(index,factors,0,1,active,cs,B_MAX);
            std::cout << "R " << index << ' ' << n << ' ' << cs.divisors << ' ' << cs.largest << ' '
                      << cs.plus << ' ' << cs.minus << '\n';
            ++rows;
            if (rows%32==0) std::cout.flush();
        }
        require(rows==end-begin,"missing rows in requested interval");
        std::cout << "PASS " << begin << ' ' << end << ' ' << rows << '\n';
    } catch (const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
