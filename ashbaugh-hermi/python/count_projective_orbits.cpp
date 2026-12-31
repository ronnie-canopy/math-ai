// Codex. Independent Burnside count on subsets of nonzero binary vectors.
#include <cstdio>
#include <cstdint>
int main(){
    for(int m=2;m<=5;++m){
        int n=1<<m, image[32]={};
        std::uint64_t total=0, count=0;
        auto visit=[&](auto&& self,int k,unsigned used)->void{
            if(k<n){
                for(int x=1;x<n;++x) if(!(used&(1u<<x))){
                    unsigned more=used;
                    for(int i=0;i<k;++i){
                        image[k+i]=image[i]^x;
                        more |= 1u<<image[k+i];
                    }
                    self(self,k*2,more);
                }
                return;
            }
            unsigned seen=1;
            int cycles=0;
            for(int i=1;i<n;++i) if(!(seen&(1u<<i))){
                ++cycles;
                int j=i;
                do {seen |= 1u<<j; j=image[j];} while(j!=i);
            }
            ++count;
            total+=1ULL<<cycles;
        };
        visit(visit,1,1);
        if(total%count) return 1;
        std::printf("%d %llu %llu\n",m,(unsigned long long)count,(unsigned long long)(total/count));
    }
}
