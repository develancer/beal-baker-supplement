#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Factors = std::vector<unsigned>;
using Counts = std::array<uint64_t,3>;
using byte = uint8_t;

struct Exponents { unsigned p, q, r; };

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d=2; d<=n/d; ++d) if (n%d==0) return false;
    return true;
}

unsigned powmod(unsigned x, unsigned e, unsigned m) {
    unsigned n=1;
    while (e--) n=n*x%m;
    return n;
}

struct Residues {
    unsigned l;
    std::vector<byte> triples;
    std::vector<unsigned> score;

    Residues(unsigned modulus, Exponents e)
        : l(modulus), triples(l*l), score(l) {
        std::vector<unsigned> ax(l), by(l);
        std::vector<std::vector<unsigned>> roots(l);
        for (unsigned i=0; i<l; ++i) {
            ax[i]=powmod(i,e.p,l);
            by[i]=powmod(i,e.q,l);
            roots[powmod(i,e.r,l)].push_back(i);
        }
        for (unsigned a=0; a<l; ++a) for (unsigned b=0; b<l; ++b) {
            if (!a && !b) continue;
            const std::array<unsigned,3> rhs = {
                (ax[a]+l-by[b])%l, (by[b]+l-ax[a])%l, (ax[a]+by[b])%l};
            const unsigned ab=a*b%l;
            for (unsigned total=0; total<3; ++total)
                for (unsigned c : roots[rhs[total]]) {
                    if (c==0 && (a==0 || b==0)) continue;
                    triples[(ab*c%l)*l+b] |= byte(1u<<total);
                }
        }
        for (unsigned h=0; h<l; ++h)
            for (unsigned b=0; b<l; ++b)
                score[h] += __builtin_popcount(triples[h*l+b]);
    }
};

struct FilterRow {
    unsigned mod;
    uint64_t reciprocal;
    unsigned score;
    const byte* allowed;

    unsigned index(unsigned b) const {
        const unsigned approximate=(uint64_t(b)*reciprocal)>>32;
        const unsigned remainder=b-approximate*mod;
        return remainder>=mod ? remainder-mod : remainder;
    }
};

mpz_class power(const mpz_class& x, unsigned e) {
    mpz_class y;
    mpz_pow_ui(y.get_mpz_t(),x.get_mpz_t(),e);
    return y;
}

mpz_class root(const mpz_class& x, unsigned e) {
    mpz_class y;
    mpz_root(y.get_mpz_t(),x.get_mpz_t(),e);
    return y;
}

struct Search {
    const mpz_class& N;
    Exponents e;
    unsigned cap;
    const std::vector<Residues>& tables;
    std::vector<FilterRow> filters;
    std::vector<byte> first_pair;
    uint64_t divisors=0;
    Counts survivors{}, hits{};
    std::vector<std::string> witnesses;
    std::vector<std::pair<unsigned,unsigned>> local_survivors;

    Search(const mpz_class& n, Exponents exponents, unsigned bound,
           const std::vector<Residues>& residues)
        : N(n), e(exponents), cap(bound), tables(residues) {
        for (const Residues& t : tables) {
            unsigned h=mpz_fdiv_ui(N.get_mpz_t(),t.l);
            if (t.score[h] < 3*t.l)
                filters.push_back({t.l, (uint64_t(1)<<32)/t.l,
                                   t.score[h], t.triples.data()+h*t.l});
        }
        std::stable_sort(filters.begin(),filters.end(),[](auto& a,auto& b){
            return a.score*b.mod < b.score*a.mod;
        });
        if (filters.size()>=2 && filters[0].mod*filters[1].mod<=12000) {
            const FilterRow a=filters[0], b=filters[1];
            unsigned m=a.mod*b.mod;
            first_pair.resize(m);
            for (unsigned i=0; i<m; ++i) first_pair[i]=a.allowed[i%a.mod]&b.allowed[i%b.mod];
            filters.erase(filters.begin());
            filters[0]={m,(uint64_t(1)<<32)/m,0,first_pair.data()};
        }
    }

    void interval(unsigned total, const mpz_class& b, const mpz_class& B,
                  const mpz_class& S, const mpz_class& T,
                  mpz_class lo, mpz_class hi, bool increasing) {
        while (lo<=hi) {
            mpz_class a=(lo+hi)/2, A=power(a,e.p);
            mpz_class unit;
            if (total==0) unit=A-B;
            else if (total==1) unit=B-A;
            else unit=A+B;
            mpz_class lhs=power(a,e.r)*unit;
            if (lhs==T) {
                if (mpz_divisible_p(S.get_mpz_t(),a.get_mpz_t())) {
                    mpz_class c=S/a, C=power(c,e.r);
                    if (unit!=C || a*b*c!=N)
                        throw std::runtime_error("invalid exact root");
                    mpz_class g,ab=a*b;
                    mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
                    if (g!=1) return;
                    mpz_gcd(g.get_mpz_t(),ab.get_mpz_t(),c.get_mpz_t());
                    if (g!=1) return;
                    std::ostringstream hit;
                    hit<<total<<','<<a<<','<<b<<','<<c;
                    witnesses.push_back(hit.str());
                    ++hits[total];
                }
                return;
            }
            if ((lhs<T)==increasing) lo=a+1;
            else hi=a-1;
        }
    }

    void examine(unsigned v) {
        ++divisors;
        unsigned mask=7;
        for (const auto& f : filters) {
            mask &= f.allowed[f.index(v)];
            if (mask==0) return;
        }
        local_survivors.emplace_back(v,mask);
        const mpz_class b=v, B=power(b,e.q), S=N/b, T=power(S,e.r);
        for (unsigned total=0; total<3; ++total) {
            if (!(mask&(1u<<total))) continue;
            ++survivors[total];
            if (total==0) {
                interval(0,b,B,S,T,root(B,e.p)+1,S,true);
            } else if (total==1) {
                mpz_class end=root(B-1,e.p);
                if (end>S) end=S;
                mpz_class split=root((e.r*B)/(e.r+e.p),e.p);
                if (split>end) split=end;
                interval(1,b,B,S,T,1,split,true);
                interval(1,b,B,S,T,split+1,end,false);
            } else {
                mpz_class end=root(T,e.r+e.p);
                if (end>S) end=S;
                interval(2,b,B,S,T,1,end,true);
            }
        }
    }

    void run(const Factors& primes) {
        std::array<Factors,2> products{{{1},{1}}};
        for (size_t i=0; i<primes.size(); ++i) {
            if (primes[i]==2 || primes[i]==3 || primes[i]==5) continue;
            auto& sub=products[i%2];
            const unsigned bound=cap/primes[i];
            const size_t count=sub.size();
            for (size_t j=0; j<count; ++j)
                if (sub[j]<=bound) sub.push_back(sub[j]*primes[i]);
        }
        std::sort(products[1].begin(),products[1].end());
        for (unsigned x : products[0]) {
            const unsigned max_y=cap/x;
            for (unsigned y : products[1]) {
                if (y>max_y) break;
                examine(x*y);
            }
        }
        std::cout<<divisors;
        for (auto [b,mask] : local_survivors) std::cout<<"\tS,"<<b<<','<<mask;
        for (const auto& hit: witnesses) std::cout<<"\tH,"<<hit;
        std::cout<<'\n';
    }
};

int main(int argc, char** argv) {
    if (argc!=7) throw std::runtime_error("checker p q r b-cap sieve-prime-upper D");
    const Exponents e{unsigned(std::stoul(argv[1])),unsigned(std::stoul(argv[2])),
                      unsigned(std::stoul(argv[3]))};
    const unsigned cap=std::stoul(argv[4]), upper=std::stoul(argv[5]);
    const unsigned multiplier=std::stoul(argv[6]);
    if (!cap || cap>30000000 || upper>1028 || !e.p || !e.q || !e.r || !multiplier)
        throw std::runtime_error("unsupported parameters");
    std::vector<Residues> tables;
    for (unsigned l=2; l<=upper; ++l) if (prime(l)) tables.emplace_back(l,e);
    for (std::string line; std::getline(std::cin,line);) {
        std::istringstream input(line);
        mpz_class declared;
        if (!(input>>declared) || declared<=0) throw std::runtime_error("bad product");
        Factors factors;
        mpz_class R=1;
        for (unsigned f; input>>f;) {
            if (!prime(f) || (!factors.empty() && f<=factors.back()))
                throw std::runtime_error("bad squarefree factorization");
            factors.push_back(f);
            R*=f;
        }
        if (!input.eof() || factors.empty() || declared!=R) throw std::runtime_error("bad row");
        const mpz_class full_product=multiplier*R;
        Search(full_product,e,cap,tables).run(factors);
    }
}
