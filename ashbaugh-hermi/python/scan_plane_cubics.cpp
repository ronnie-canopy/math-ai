// Scan for Section 29 of notes/claude-s3-elliptic-conditions.md.
// Every cubic G = F + q L1 in the coordinates x, e of a plane in R^4, modulo a prime p, with F of nonzero
// discriminant and nonzero coefficients of x^3 and e^3. For each it finds the number of harmonic multiples of degree k.
//   c++ -O3 -std=c++17 -o /tmp/scan python/scan_plane_cubics.cpp && /tmp/scan 29 8     (prime k < p < 4096, then 3 <= k <= 23)
// The second line gives the largest n_N for each N separately. The rows below it list nu, b, B, c, d and n_3, ..., n_k for
// F = x^3+b x^2 e+B x e^2+nu e^3 and L1 = c x+d e. A scan suggests the maximum. It proves nothing over C.
// n_N = dim{W form of degree N in x,e : F+L divides B(Delta)W}, Delta=4 d_x d_e *(1/2)... with q=2st+2xe use Lap=2 d_x d_e.
// q^j coefficient: Lap(q^j U)=4j(k-j+1) q^{j-1}U for total degree k in 4 variables.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <thread>
#include <mutex>
#include <algorithm>
using namespace std; typedef long long ll; int P,K;
int pw(ll a,int e){ll r=1;a%=P;if(a<0)a+=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
int inv(int a){return pw(a,P-2);}
int beta[32],INV[4096];
// unknown quotient h = sum_j h_j, deg h_j = N-3-2j. f=(F+L)h must equal B W, W=F h_0. Unknown W only via h_0: divide degree by degree.
// f_{N-2j}=beta_j Lap^j W ; F h_j = f_{N-2j} - L h_{j-1}. Linear conditions = remainders mod F, and final ones.
int nN(int N,const int*F,const int*L){ int n0=N-3+1; // columns h_0 basis
  static thread_local int h[24][24][24]; int rows[200][24],nr=0;
  static thread_local int W[24][24];
  for(int c=0;c<n0;c++)for(int i=0;i<=N;i++){int d=i-c;W[c][i]=(d>=0&&d<=3)?F[d]:0;}
  for(int c=0;c<n0;c++)for(int i=0;i<n0;i++)h[0][c][i]=(i==c);
  int lap[24][24];for(int c=0;c<n0;c++)for(int i=0;i<=N;i++)lap[c][i]=W[c][i];
  for(int j=1;2*j<=N+2;j++){int D=N-2*j;int R[24][24]={};
    // lap <- 2 d_x d_e lap (index i = power of e; F[0]=x^3 coefficient)
    if(D>=0){for(int c=0;c<n0;c++){int t[24]={};for(int i=1;i<=D+1;i++)t[i-1]=(ll)lap[c][i]*2%P*i%P*(D+2-i)%P;for(int i=0;i<24;i++)lap[c][i]=t[i];
      for(int i=0;i<=D;i++)R[c][i]=(ll)beta[j]*t[i]%P;}
    }
    int dh=D+2-3; // degree of h_{j-1}
    if(D>=0&&dh>=0)for(int c=0;c<n0;c++)for(int i=0;i<=dh;i++){int v=h[j-1][c][i];if(v)for(int u=0;u<2;u++)R[c][i+u]=(R[c][i+u]+(ll)(P-L[u])*v)%P;}
    if(D<0)break;
    int dq=D-3; // divide by F (F[0]=1)
    for(int c=0;c<n0;c++){ for(int i=0;i<=dq;i++){int v=R[c][i];h[j][c][i]=v;if(v)for(int u=0;u<=3;u++)R[c][i+u]=(R[c][i+u]+(ll)(P-F[u])*v)%P;} }
    for(int i=max(0,dq+1);i<=D;i++){bool nz=0;for(int c=0;c<n0;c++){rows[nr][c]=R[c][i];nz|=R[c][i]!=0;}if(nz)nr++;}
    // incremental elimination
    int r=0;for(int c=0;c<n0&&r<nr;c++){int p=-1;for(int a=r;a<nr;a++)if(rows[a][c]){p=a;break;}if(p<0)continue;swap(rows[p],rows[r]);int iv=INV[rows[r][c]];for(int b=0;b<n0;b++)rows[r][b]=(ll)rows[r][b]*iv%P;
      for(int a=0;a<nr;a++)if(a!=r&&rows[a][c]){int m=P-rows[a][c];for(int b=0;b<n0;b++)rows[a][b]=(rows[a][b]+(ll)m*rows[r][b])%P;}r++;}
    nr=r;if(r==n0)return 0;}
  return n0-nr;}
// The form and Laplacian arrays store coefficients indexed from 0 through K.
int argument(const char* s) {
  char* end=nullptr;
  long n=strtol(s,&end,10);
  return (*end || n<3 || n>=4096) ? 0 : int(n);
}
int main(int a,char**v){
  if(a!=3 || !(P=argument(v[1])) || !(K=argument(v[2])) || K>23 || P<=K){
    fprintf(stderr,"usage: scan PRIME K, 3 <= K <= 23 and K < PRIME < 4096\n");
    return 2;
  }
  for(int d=2;d*d<=P;d++)if(P%d==0){fprintf(stderr,"PRIME must be prime\n");return 2;}
  // Each n_N is at most N-2, the number of quotient columns.
  const int bins=(K-2)*(K-2)+1;
  vector<int>reps;{vector<char>seen(P);for(int u=1;u<P;u++)if(!seen[u]){reps.push_back(u);for(int l=1;l<P;l++)seen[(ll)u*pw(l,6)%P]=1;}}for(int i=1;i<P;i++)INV[i]=inv(i);beta[0]=1;for(int j=1;j<=K/2;j++)beta[j]=(ll)(P-1)*beta[j-1]%P*INV[(4*j*(K-j+1))%P]%P;
  int lune=((K+1)/2)*((K+1)/2-1)/2;mutex mu;vector<long>hist(bins);int mir=0;vector<int>mx(64);vector<pair<int,vector<int>>>top;vector<thread>th;int nt=8;
  for(int t=0;t<nt;t++)th.emplace_back([&,t]{vector<long>H(bins);int Z=0;vector<int>m(64);vector<pair<int,vector<int>>>tp;
    for(int nu:reps)for(int b=t;b<P;b+=nt)for(int B=0;B<P;B++){ // F=x^3+b x^2 e+B x e^2+e^3
      ll disc=((ll)b*b%P*B%P*B-4LL*B%P*B%P*B-4LL*b%P*b%P*b%P*nu+18LL*b*B%P*nu-27LL*nu%P*nu)%P;if(disc%P==0)continue;
      for(int c=0;c<P;c++)for(int d=0;d<P;d++){bool zero=!c&&!d;int F[4]={1,b,B,nu},L[2]={c,d};vector<int>n;int T=0;
        for(int N=3;N<=K;N++){int x=nN(N,F,L);n.push_back(x);T+=(N<K?2:1)*x;}
        if(zero){Z=max(Z,T);continue;}H[T]++;for(int N=3;N<=K;N++)m[N]=max(m[N],n[N-3]);if(T>=max(K-2,lune)-1){n.insert(n.begin(),{nu,b,B,c,d});tp.push_back({T,n});}}}
    lock_guard<mutex>g(mu);mir=max(mir,Z);for(int i=0;i<64;i++)mx[i]=max(mx[i],m[i]);for(int i=0;i<bins;i++)hist[i]+=H[i];top.insert(top.end(),tp.begin(),tp.end());});
  for(auto&x:th)x.join();printf("p=%d k=%d K=%d L=%d, largest with L_1=0: %d, histogram for nonzero L_1:",P,K,K-2,lune,mir);for(int i=0;i<bins;i++)if(hist[i])printf(" %d:%ld",i,hist[i]);puts("");
  printf("  largest n_N for nonzero L_1, N=3..k:");for(int N=3;N<=K;N++)printf(" %d",mx[N]);puts("");
  sort(top.rbegin(),top.rend());for(int i=0;i<(int)top.size()&&i<8;i++){printf("  T=%d",top[i].first);for(int x:top[i].second)printf(" %d",x);puts("");}}
