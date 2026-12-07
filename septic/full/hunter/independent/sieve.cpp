// Verify every stored finite-field character by a Frobenius determinant.
#include "check_field.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <vector>
#include <omp.h>
using check_field::Field;
using check_field::Poly;
using check_field::need;
using check_field::power;

std::vector<std::uint8_t> read(const std::filesystem::path& path,std::size_t count){
    std::ifstream in(path,std::ios::binary);
    need(bool(in),"cannot open sieve bank");
    std::vector<std::uint8_t> bytes(count);
    in.read(reinterpret_cast<char*>(bytes.data()),std::streamsize(bytes.size()));
    need(in.gcount()==std::streamsize(bytes.size())&&in.peek()==EOF,"wrong bank length");
    return bytes;
}
void verify(int p,const std::filesystem::path& directory){
    const Field field(p);bool normalize=p>13;
    auto filename=[&](const std::string& kind){return directory/("prime-"+std::to_string(p)+"-"+kind+".bin");};
    std::size_t n=normalize?2*power(p,5):power(p,6);
    auto labels=read(filename(normalize?"normalized":"depressed"),n);
    unsigned failures=0;
    #pragma omp parallel for reduction(+:failures) schedule(static)
    for(std::size_t pos=0;pos<n;pos++){
        std::size_t code=pos;Poly f{};f[0]=1;
        for(int j=normalize?6:7;j>=2;j--){f[j]=code%p;code/=p;}
        if(normalize)f[7]=int(code);
        failures+=field.classify(f)!=labels[pos];
    }
    need(!failures,"Frobenius determinant mismatch");
    int width=normalize?4:2;std::size_t rows=4*power(p,5);
    auto masks=read(filename("masks"),rows*2*width);
    #pragma omp parallel for reduction(+:failures) schedule(static)
    for(std::size_t j=0;j<rows;j++){
        std::size_t code=j;Poly f{};f[0]=1;
        for(int k=5;k>=2;k--){f[k]=code%p;code/=p;} f[7]=code%p;f[1]=int(code/p);
        std::uint32_t zeros=0,negatives=0;
        for(int a6=0;a6<p;a6++){
            f[6]=a6;Poly h=field.translated(f);std::size_t index=0;
            if(normalize)index=field.normalized_index(h);
            else for(int k=2;k<=7;k++)index=index*p+h[k];
            int c=labels[index];zeros|=std::uint32_t(c==0)<<a6;negatives|=std::uint32_t(c==2)<<a6;
        }
        for(int k=0;k<width;k++){
            failures+=masks[2*width*j+k]!=((zeros>>(8*k))&255);
            failures+=masks[2*width*j+width+k]!=((negatives>>(8*k))&255);
        }
    }
    need(!failures,"joint sieve mask mismatch");std::cout<<p<<" Frobenius labels "<<n<<" complete trace-mask rows "<<rows<<std::endl;
}
int main(int argc,char** argv){try{
    need(argc==3,"usage: sieve WORK JOBS");int jobs=std::stoi(argv[2]);need(jobs>0,"positive jobs");omp_set_num_threads(jobs);
    for(int p:{11,13,17,19,23})verify(p,argv[1]);return 0;
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
