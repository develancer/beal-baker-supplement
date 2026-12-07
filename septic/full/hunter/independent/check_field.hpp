// Own T357 Frobenius determinant/Horner implementation, extended only for T359.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <numeric>
#include <stdexcept>
#include <string>
namespace check_field {
using Poly=std::array<int,8>;
using Matrix=std::array<std::array<int,7>,7>;
inline void need(bool condition,const std::string& reason){if(!condition)throw std::runtime_error(reason);}
inline std::size_t power(int p,int n){std::size_t r=1;while(n--)r*=p;return r;}

struct Field {
    int p,chi;
    std::array<std::array<int,30>,30> products{};
    std::array<int,30> inverses{};
    std::array<std::array<int,8>,30> scales{};
    explicit Field(int prime):p(prime){
        need(p==3||p==5||p==11||p==13||p==17||p==19||p==23||p==29,"finite supported prime domain");
        need(std::gcd(7,p-1)==1,"unique seventh root requires gcd(7,p-1)=1");
        for(int a=0;a<p;a++)for(int b=0;b<p;b++)products[a][b]=a*b%p;
        for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(products[a][b]==1)inverses[a]=b;
        int exponent=1;while(7*exponent%(p-1)!=1)exponent++;
        for(int constant=0;constant<p;constant++){
            int root=constant?powmod(constant,exponent):1;
            need(constant==0||powmod(root,7)==constant,"every seventh-root scaling");
            scales[constant][0]=1;
            for(int k=1;k<=7;k++)scales[constant][k]=multiply(scales[constant][k-1],inverses[root]);
        }
        int x=1;
        for(int k=0;k<(p-1)/2;k++)x=products[x][reduce(-7)];
        need(x==1||x==p-1,"nonzero quadratic character");chi=x;
    }
    int reduce(std::int64_t x)const{int r=int(x%p);return r<0?r+p:r;}
    int multiply(int a,int b)const{return products[a][b];}
    int subtract(int a,int b)const{int r=a-b;return r<0?r+p:r;}
    int add(int a,int b)const{int r=a+b;return r>=p?r-p:r;}
    int determinant(Matrix a)const{
        int d=1;
        for(int k=0;k<7;k++){
            int pivot=k;
            while(pivot<7&&a[pivot][k]==0)pivot++;
            if(pivot==7)return 0;
            if(pivot!=k){std::swap(a[pivot],a[k]);d=p-d;}
            int v=a[k][k];d=multiply(d,v);
            for(int i=k+1;i<7;i++){
                int factor=multiply(a[i][k],inverses[v]);
                for(int j=k+1;j<7;j++)a[i][j]=subtract(a[i][j],multiply(factor,a[k][j]));
                a[i][k]=0;
            }
        }
        return d;
    }
    Matrix frobenius(const Poly& f)const{
        // At step k, v is T^k in F_p[T]/(f). Column j is T^(p*j).
        Matrix a{};a[0][0]=1;
        std::array<int,7> v{};v[0]=1;
        for(int k=1;k<=6*p;k++){
            int lead=v[6];
            for(int i=6;i>=1;i--)v[i]=subtract(v[i-1],multiply(lead,f[7-i]));
            v[0]=subtract(0,multiply(lead,f[7]));
            if(k%p==0)for(int i=0;i<7;i++)a[i][k/p]=v[i];
        }
        return a;
    }
    int classify(const Poly& f,int* determinant_out=nullptr)const{
        need(f[0]==1,"monic septic");
        int d=determinant(frobenius(f));
        need(d==0||d==1||d==p-1,"Frobenius determinant in zero/plus/minus one");
        if(determinant_out)*determinant_out=d;
        return d==0?0:(multiply(d,chi)==1?1:2);
    }
    Poly translated(const Poly& f)const{
        int t=subtract(0,multiply(f[1],inverses[7%p]));
        // Repeated Horner composition by (T+t); ascending work coefficients.
        Poly a{};a[0]=1;
        for(int k=1;k<=7;k++){
            Poly b{};
            for(int j=0;j<k;j++){
                b[j]=add(b[j],multiply(t,a[j]));
                b[j+1]=add(b[j+1],a[j]);
            }
            b[0]=add(b[0],f[k]);a=b;
        }
        std::reverse(a.begin(),a.end());
        need(a[0]==1&&a[1]==0,"exact depressed Horner translation");return a;
    }
    int powmod(int a,int n)const{int b=1;while(n){if(n&1)b=multiply(b,a);a=multiply(a,a);n>>=1;}return b;}
    Poly normalized(const Poly& h)const{
        need(h[0]==1&&h[1]==0,"normalization applies to depressed monic septic");
        Poly g=h;for(int k=1;k<=7;k++)g[k]=multiply(g[k],scales[h[7]][k]);
        need(g[7]==int(h[7]!=0),"complete zero/one constant branch");return g;
    }
    std::size_t normalized_index(const Poly& h)const{
        std::size_t i=int(h[7]!=0);for(int k=2;k<=6;k++)i=i*p+multiply(h[k],scales[h[7]][k]);return i;
    }
};

}
