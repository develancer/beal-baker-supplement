// T359: own T357 Euclidean resultants, normalized constant0/1 complete banks.
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Coeff=std::array<int,8>;
using Counts=std::array<std::uint64_t,3>;
struct Field {
    int p;std::array<int,24> inverse{};std::array<std::array<int,8>,24> powers{};std::array<std::array<int,8>,24> scales{};
    explicit Field(int prime):p(prime){
        if(p!=3&&p!=5&&p!=11&&p!=13&&p!=17&&p!=19&&p!=23)throw std::runtime_error("unsupported prime");
        for(int a=0;a<p;++a){powers[a][0]=1;for(int j=1;j<8;++j)powers[a][j]=powers[a][j-1]*a%p;}
        for(int a=1;a<p;++a)for(int b=1;b<p;++b)if(a*b%p==1)inverse[a]=b;
        int e=1;while(e<p-1&&7*e%(p-1)!=1)++e;if(e==p-1)throw std::runtime_error("nonunique seventh root");
        for(int a=1;a<p;++a){int u=power(a,e);for(int i=0;i<=7;++i)scales[a][i]=power(inverse[u],i);}
    }
    int reduce(long long value)const{int r=int(value%p);return r<0?r+p:r;}
    int power(int a,int exponent)const{int value=1;while(exponent){if(exponent&1)value=value*a%p;a=a*a%p;exponent>>=1;}return value;}
    int character_label(int value)const{return value==0?0:power(value,(p-1)/2)==1?1:2;}
};

int resultant(Coeff a,int m,Coeff b,int n,const Field&f){
    int value=1;
    while(n>0){
        if(m<n){std::swap(a,b);std::swap(m,n);if((m*n)&1)value=(f.p-value)%f.p;}
        const int leading=b[n],inv=f.inverse[leading];
        for(int k=m;k>=n;--k){
            int factor=a[k]*inv%f.p;
            for(int j=0;j<n;++j)a[k-n+j]=f.reduce(a[k-n+j]-factor*b[j]);
            a[k]=0;
        }
        int r=n-1;while(r>=0&&a[r]==0)--r;
        if(r<0)return 0;
        if((m*n)&1)value=(f.p-value)%f.p;
        value=value*f.powers[leading][m-r]%f.p;
        std::swap(a,b);m=n;n=r;
    }
    return value*f.powers[b[0]][m]%f.p;
}

int polynomial_resultant(const Coeff&a,const Field&f){
    Coeff derivative{};for(int j=1;j<=7;++j)derivative[j-1]=j*a[j]%f.p;
    return resultant(a,7,derivative,6,f);
}
int label(const Coeff&a,const Field&f){
    // disc(f)=(-1)^21 Res(f,f') for monic degree7; hence -7disc=7Res.
    return f.character_label(7*polynomial_resultant(a,f)%f.p);
}

std::array<std::array<int,8>,8> translation_matrix(int shift,const Field&f){
    std::array<std::array<int,8>,8> matrix{};
    for(int k=0;k<=7;++k){int binomial=1;for(int j=0;j<=k;++j){matrix[j][k]=binomial*f.powers[shift][k-j]%f.p;binomial=binomial*(k-j)/(j+1);}}
    return matrix;
}
Coeff translate(const Coeff&a,const std::array<std::array<int,8>,8>&matrix,const Field&f){
    Coeff result{};for(int j=0;j<=7;++j){int value=0;for(int k=j;k<=7;++k)value+=matrix[j][k]*a[k];result[j]=value%f.p;}return result;
}
std::size_t ipow(int p,int n){std::size_t v=1;for(int i=0;i<n;++i)v*=p;return v;}
void save(const std::filesystem::path&path,const std::vector<std::uint8_t>&values){
    if(std::filesystem::exists(path))throw std::runtime_error("immutable output already exists");
    std::ofstream out(path,std::ios::binary);out.write(reinterpret_cast<const char*>(values.data()),std::streamsize(values.size()));out.close();
    if(!out)throw std::runtime_error("binary output failed");
}
void counts(std::ostream&out,const Counts&c){out<<'['<<c[0]<<','<<c[1]<<','<<c[2]<<']';}

void generate(int p,const std::filesystem::path&directory,int workers){
    if(workers<1||workers>6)throw std::runtime_error("workers outside1..6");
    Field field(p);const std::size_t per_trace=ipow(p,5),entries=2*per_trace,rows=4*per_trace;
    std::vector<std::uint8_t> table(entries),masks(8*rows);
    #pragma omp parallel for num_threads(workers) schedule(static)
    for(std::int64_t index=0;index<std::int64_t(entries);++index){
        Coeff polynomial{};polynomial[7]=1;polynomial[0]=int(std::size_t(index)/per_trace);std::size_t digits=std::size_t(index)%per_trace;
        // Order constant0/1,b2,b3,b4,b5,b6.
        for(int j=1;j<=5;++j){polynomial[j]=int(digits%p);digits/=p;}
        table[std::size_t(index)]=std::uint8_t(label(polynomial,field));
    }
    std::array<std::array<std::array<int,8>,8>,4> matrices{};std::array<int,4> shifts{};
    for(int tau=0;tau<4;++tau){shifts[tau]=field.reduce(-tau*field.inverse[7%p]);matrices[tau]=translation_matrix(shifts[tau],field);}
    #pragma omp parallel for num_threads(workers) schedule(static)
    for(std::int64_t index=0;index<std::int64_t(rows);++index){
        const int tau=int(std::size_t(index)/per_trace);std::size_t digits=std::size_t(index)%per_trace;
        Coeff polynomial{};polynomial[7]=1;polynomial[6]=tau%p;
        // Row order tau,a7,a2,a3,a4,a5; a6 varies over mask bits.
        polynomial[2]=int(digits%p);digits/=p;
        polynomial[3]=int(digits%p);digits/=p;
        polynomial[4]=int(digits%p);digits/=p;
        polynomial[5]=int(digits%p);digits/=p;
        polynomial[0]=int(digits);
        Coeff shifted=translate(polynomial,matrices[tau],field);
        std::uint32_t zero=0,reject=0;
        for(int y=0;y<p;++y){
            int b6=(shifted[1]+y)%p,b7=(shifted[0]+shifts[tau]*y)%p;
            std::size_t at=b7?1:0;
            for(int j=5;j>=1;--j){int coefficient=j==1?b6:shifted[j];if(b7)coefficient=coefficient*field.scales[b7][7-j]%p;at=at*p+coefficient;}
            int value=table[at];
            if(value==0)zero|=std::uint32_t(1u<<y);
            if(value==2)reject|=std::uint32_t(1u<<y);
        }
        const std::size_t at=8*std::size_t(index);for(int j=0;j<4;++j){masks[at+j]=std::uint8_t(zero>>(8*j));masks[at+4+j]=std::uint8_t(reject>>(8*j));}
    }
    Counts th{},mh{};std::array<Counts,2> planes{};std::array<Counts,4> traces{};
    for(size_t i=0;i<table.size();++i){++th[table[i]];++planes[i/per_trace][table[i]];}
    for(std::size_t row=0;row<rows;++row){
        unsigned zero=0,reject=0;for(int j=0;j<4;++j){zero|=unsigned(masks[8*row+j])<<(8*j);reject|=unsigned(masks[8*row+4+j])<<(8*j);}
        if((zero&reject)||((zero|reject)>>p))throw std::runtime_error("invalid emitted mask");
        Counts c={std::uint64_t(__builtin_popcount(zero)),std::uint64_t(p-__builtin_popcount(zero|reject)),std::uint64_t(__builtin_popcount(reject))};
        for(int k=0;k<3;++k){mh[k]+=c[k];traces[row/per_trace][k]+=c[k];}
    }
    save(directory/("prime-"+std::to_string(p)+"-normalized.bin"),table);save(directory/("prime-"+std::to_string(p)+"-masks.bin"),masks);
    std::cout<<"{\"prime\":"<<p<<",\"normalized_histogram\":";counts(std::cout,th);std::cout<<",\"constant_histograms\":[";counts(std::cout,planes[0]);std::cout<<',';counts(std::cout,planes[1]);std::cout<<"],\"mask_histogram\":";counts(std::cout,mh);std::cout<<",\"trace_histograms\":[";
    for(int tau=0;tau<4;++tau){if(tau)std::cout<<',';counts(std::cout,traces[tau]);}std::cout<<"]}\n";
}

void probe(){
    int p;while(std::cin>>p){Field field(p);Coeff coefficients{};for(int j=7;j>=0;--j){long long value;if(!(std::cin>>value))throw std::runtime_error("truncated probe");coefficients[j]=field.reduce(value);}if(coefficients[7]!=1)throw std::runtime_error("probe not monic");
        int shift=field.reduce(-coefficients[6]*field.inverse[7%p]);Coeff b=translate(coefficients,translation_matrix(shift,field),field);
        std::cout<<"{\"prime\":"<<p<<",\"resultant\":"<<polynomial_resultant(coefficients,field)<<",\"label\":"<<label(coefficients,field)<<",\"translated\":[";for(int j=7;j>=0;--j){if(j!=7)std::cout<<',';std::cout<<b[j];}std::cout<<"]}\n";
    }
    if(!std::cin.eof())throw std::runtime_error("malformed probe");
}
int main(int argc,char**argv){try{
    if(argc==2&&std::string(argv[1])=="--probe"){probe();return 0;}
    if(argc!=7||std::string(argv[1])!="--prime"||std::string(argv[3])!="--out-dir"||std::string(argv[5])!="--workers")throw std::runtime_error("usage native-engine --prime P --out-dir DIR --workers W");
    generate(std::stoi(argv[2]),argv[4],std::stoi(argv[6]));
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
