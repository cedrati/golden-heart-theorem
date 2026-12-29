/* jet2: like /tmp/adn/jet.c but K<=8, 128-bit keys, progress, optional count of good pairs.
   usage: jet2 file LOG2CAP [all]   (all: do not stop at first good pair, count them) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int N,K;
typedef struct {int c[8];} R;
static R rm(R a,R b){R r; for(int i=0;i<K;i++){long s=0; for(int j=0;j<=i;j++) s+=(long)a.c[j]*b.c[i-j]; r.c[i]=s%N;} return r;}
static R ra(R a,R b){R r; for(int i=0;i<K;i++) r.c[i]=(a.c[i]+b.c[i])%N; return r;}
static int req(R a,R b){for(int i=0;i<K;i++) if(a.c[i]!=b.c[i]) return 0; return 1;}
static R rd(FILE*f){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) if(fscanf(f,"%d",&r.c[i])!=1) exit(3); return r;}
typedef struct {R v[4];} P;
static u128 key(P*p){u128 k=0; for(int t=0;t<4;t++) for(int i=0;i<K;i++) k=k*N+p->v[t].c[i]; return k;}
static P unkey(u128 k){P p; memset(&p,0,sizeof p); for(int t=3;t>=0;t--) for(int i=K-1;i>=0;i--){p.v[t].c[i]=k%N; k/=N;} return p;}
static u128 *tab; static uint64_t cap, cnt=0;
static int ins(u128 k){k+=1; uint64_t lo=(uint64_t)k, hi=(uint64_t)(k>>64);
  uint64_t h=((lo^(hi*0xC2B2AE3D27D4EB4FULL))*0x9E3779B97F4A7C15ULL); h^=h>>29; uint64_t i=h&(cap-1);
  while(tab[i]){ if(tab[i]==k) return 0; i=(i+1)&(cap-1);} tab[i]=k; cnt++; return 1;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d %d",&N,&K)!=2) return 3; int nh; if(fscanf(f,"%d",&nh)!=1) return 3;
  int all=argc>3;
  R (*H)[8]=malloc(sizeof(R[8])*nh); for(int h=0;h<nh;h++) for(int t=0;t<8;t++) H[h][t]=rd(f);
  int ns; if(fscanf(f,"%d",&ns)!=1) return 3; P*S=malloc(sizeof(P)*ns); for(int s=0;s<ns;s++) for(int t=0;t<4;t++) S[s].v[t]=rd(f);
  R M[4]; for(int t=0;t<4;t++) M[t]=rd(f); int nx; if(fscanf(f,"%d",&nx)!=1) return 3; R*X=malloc(sizeof(R)*nx); for(int i=0;i<nx;i++) X[i]=rd(f);
  cap=1ULL<<atoi(argv[2]); tab=calloc(cap,sizeof(u128)); if(!tab){printf("mem\n");return 1;}
  uint64_t scap=cap/2; u128 *stack=malloc(sizeof(u128)*scap); uint64_t sp=0, done=0, good=0;
  if(!stack){printf("mem\n");return 1;}
  for(int s=0;s<ns;s++){u128 k=key(&S[s]); if(ins(k)) stack[sp++]=k;}
  int found=0;
  while(sp){
    P p=unkey(stack[--sp]); done++;
    if((done&((1<<22)-1))==0){fprintf(stderr,"done=%llu cnt=%llu good=%llu\n",(unsigned long long)done,(unsigned long long)cnt,(unsigned long long)good);}
    R w0=ra(rm(M[0],p.v[0]),rm(M[1],p.v[1])), w1=ra(rm(M[2],p.v[0]),rm(M[3],p.v[1]));
    int g=0; for(int i=0;i<nx && !g;i++) if(req(w0,rm(X[i],p.v[2])) && req(w1,rm(X[i],p.v[3]))) g=1;
    if(g){ good++; found=1; if(!all) break; }
    for(int h=0;h<nh;h++){
      P q; R*A=H[h];
      q.v[0]=ra(rm(A[0],p.v[0]),rm(A[1],p.v[1])); q.v[1]=ra(rm(A[2],p.v[0]),rm(A[3],p.v[1]));
      q.v[2]=ra(rm(A[4],p.v[2]),rm(A[5],p.v[3])); q.v[3]=ra(rm(A[6],p.v[2]),rm(A[7],p.v[3]));
      u128 k=key(&q); if(ins(k)){ if(sp>=scap){printf("stack\n");return 1;} stack[sp++]=k; }
      if(cnt>cap*0.7){printf("full %llu good=%llu\n",(unsigned long long)cnt,(unsigned long long)good); return 1;}
    }
  }
  printf("%s pairs=%llu good=%llu%s\n",found?"ok":"EXCLU",(unsigned long long)cnt,(unsigned long long)good, (found&&!all)?" (stopped at first)":"");
  return 0;
}
