// Exact GMP root discovery and envelope floors. No floating decisions.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>

using Z=mpz_class;
using R=mpq_class;
const std::array<int,6> ks={-2,-1,3,4,5,6};
Z zp(const Z&x,unsigned n){ Z y;mpz_pow_ui(y.get_mpz_t(),x.get_mpz_t(),n);return y; }
R rat(Z n,Z d=1){R x(n,d);x.canonicalize();return x;}
R rp(R x,int n){if(n<0){x=1/x;n=-n;}R y=1;while(n){if(n&1)y*=x;x*=x;n>>=1;}return y;}
R mx(R a,R b){return a>b?a:b;}
Z fl(R x){Z y;mpz_fdiv_q(y.get_mpz_t(),x.get_num_mpz_t(),x.get_den_mpz_t());return y;}
int sg(R x){return mpq_sgn(x.get_mpq_t());}

int compare_radical(R a,R x,R b,R y,const Z&t){
    if(t<0)return 1;
    R h=R(t*t)-a*a*x-b*b*y;
    R z=4*a*a*b*b*x*y;
    if(h<0)return 1;
    if(h==0)return z>0?1:0;
    return -sg(h*h-z);
}
R sqrt_lower(R x){
    Z v=(x.get_num()<<256)/x.get_den(), z;
    mpz_sqrt(z.get_mpz_t(),v.get_mpz_t());
    return rat(z,Z(1)<<128);
}
Z floor_radical(R a,R x,R b,R y){
    Z t=fl(a*sqrt_lower(x)+b*sqrt_lower(y));
    while(compare_radical(a,x,b,y,t+1)>=0)++t;
    if(compare_radical(a,x,b,y,t)<0)throw std::runtime_error("radical floor lower bound");
    return t;
}
Z moment(R q,long n,int m,R w,int k){
    R v=(q-m*w)/(7-m), scale=k<0?R(zp(Z(n),-k)):R(1);
    if(k%2==0)return fl(scale*(m*rp(w,k/2)+(7-m)*rp(v,k/2)));
    return floor_radical(scale*m*rp(w,(k-1)/2),w,scale*(7-m)*rp(v,(k-1)/2),v);
}
R power_bound(R l,R h,int k){
    switch(k){
    case -2:return 1/(l*l);
    case -1:return (1/l)*mx(R(1),R(1/l));
    case 3:return mx(R(1),h);
    case 4:return h;
    case 5:return h*mx(R(1),h);
    case 6:return h*h;
    default:throw std::runtime_error("unknown moment");
    }
}
bool precise(R q,long n,int m,R l,R h){
    if(l<=0)return false;
    R vl=(q-m*h)/(7-m),vu=(q-m*l)/(7-m);
    if(vl<=0)return false;
    for(int k:ks){
        R scale=k<0?R(zp(Z(n),-k)):R(1);
        R error=(h-l)*scale*m*std::abs(k)*(power_bound(l,h,k)+power_bound(vl,vu,k))/2;
        if(error>rat(1,Z(1)<<32))return false;
    }
    return true;
}
struct Root{int bits;Z j;std::array<Z,6> floor;};
Root root(R q,long n,int m){
    if(n<=0||n>=78000||q<7||q>=176||R(Z(n)*n)>rp(q/7,7))throw std::runtime_error("outside norm domain");
    Root r;
    R w;
    if(R(Z(n)*n)==rp(q/7,7)){
        r.bits=0;r.j=1;w=q/7;
    }else{
        Z qp=zp(q.get_num(),7);
        Z rhs=zp(Z(7),7)*zp(Z(7-m),7-m)*Z(n)*n*zp(q.get_den(),7);
        Z j=0;
        bool done=false;
        for(int b=1;b<=192;++b){
            j*=2;
            Z mid=j+1, two=Z(1)<<b;
            Z value=qp*zp(mid,m)*zp(7*two-m*mid,7-m)-(rhs<<(7*b));
            if(value<=0)++j;
            if(b>=64&&b%16==0){
                R l=q*rat(j,7*two),h=q*rat(j+1,7*two);
                if(precise(q,n,m,l,h)){r.bits=b;r.j=j;w=l;done=true;break;}
            }
        }
        if(!done)throw std::runtime_error("finite precision cap exhausted");
    }
    for(unsigned i=0;i<6;++i)r.floor[i]=moment(q,n,m,w,ks[i]);
    return r;
}
int main(int argc,char** argv){
    const bool witnesses=argc==2&&std::string(argv[1])=="--witness";
    if(argc>1&&!witnesses)return 2;
    try{
        std::string qn,qd;long n;
        while(std::cin>>qn>>qd>>n){
            R q=rat(Z(qn),Z(qd));
            std::array<Root,6> rows;
            std::array<Z,6> maxima={0,0,0,0,0,0};
            for(int m=1;m<=6;++m){
                rows[m-1]=root(q,n,m);
                for(unsigned i=0;i<6;++i)maxima[i]=std::max(maxima[i],rows[m-1].floor[i]);
            }
            std::cout<<n;
            if(witnesses){
                for(const auto& r:rows) std::cout<<" "<<r.bits<<" "<<r.j;
            }else{
                for(const auto& bound:maxima) std::cout<<" "<<bound;
            }
            std::cout<<"\n";

        }
        if(!std::cin.eof())throw std::runtime_error("malformed input request");
    }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
    return 0;
}
