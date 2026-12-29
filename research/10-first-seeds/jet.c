#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int N,K;            /* ring Z/N [e]/(e^K) , K<=4 */
typedef struct {int c[4];} R;
static R rm(R a,R b){R r; for(int i=0;i<K;i++){long s=0; for(int j=0;j<=i;j++) s+=(long)a.c[j]*b.c[i-j]; r.c[i]=s%N;} return r;}
static R ra(R a,R b){R r; for(int i=0;i<K;i++) r.c[i]=(a.c[i]+b.c[i])%N; return r;}
static int req(R a,R b){for(int i=0;i<K;i++) if(a.c[i]!=b.c[i]) return 0; return 1;}
static R rd(FILE*f){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) fscanf(f,"%d",&r.c[i]); return r;}
typedef struct {R v[4];} P;     /* pair: (a0,a1,b0,b1) */
static uint64_t key(P*p){uint64_t k=0; for(int t=0;t<4;t++) for(int i=0;i<K;i++) k=k*N+p->v[t].c[i]; return k;}
static uint64_t *tab; static uint64_t cap; static uint64_t cnt=0;
static int ins(uint64_t k){k+=1; uint64_t h=(k*0x9E3779B97F4A7C15ULL)>>1; uint64_t i=h&(cap-1); while(tab[i]){ if(tab[i]==k) return 0; i=(i+1)&(cap-1);} tab[i]=k; cnt++; return 1;}
static P unkey(uint64_t k){P p; for(int t=3;t>=0;t--) for(int i=K-1;i>=0;i--){p.v[t].c[i]=k%N; k/=N;} return p;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); fscanf(f,"%d %d",&N,&K); int nh; fscanf(f,"%d",&nh);
  R (*H)[8]=malloc(sizeof(R[8])*nh); for(int h=0;h<nh;h++) for(int t=0;t<8;t++) H[h][t]=rd(f);
  int ns; fscanf(f,"%d",&ns); P*S=malloc(sizeof(P)*ns); for(int s=0;s<ns;s++) for(int t=0;t<4;t++) S[s].v[t]=rd(f);
  R M[4]; for(int t=0;t<4;t++) M[t]=rd(f); int nx; fscanf(f,"%d",&nx); R*X=malloc(sizeof(R)*nx); for(int i=0;i<nx;i++) X[i]=rd(f);
  cap=1ULL<<atoi(argv[2]); tab=calloc(cap,8); if(!tab){printf("mem\n");return 1;}
  uint64_t *stack=malloc(8*(cap/2)); uint64_t sp=0;
  for(int s=0;s<ns;s++){uint64_t k=key(&S[s]); if(ins(k)) stack[sp++]=k;}
  int found=0;
  while(sp){
    P p=unkey(stack[--sp]);
    R w0=ra(rm(M[0],p.v[0]),rm(M[1],p.v[1])), w1=ra(rm(M[2],p.v[0]),rm(M[3],p.v[1]));
    for(int i=0;i<nx && !found;i++) if(req(w0,rm(X[i],p.v[2])) && req(w1,rm(X[i],p.v[3]))) found=1;
    if(found) break;
    for(int h=0;h<nh;h++){
      P q; R*A=H[h];
      q.v[0]=ra(rm(A[0],p.v[0]),rm(A[1],p.v[1])); q.v[1]=ra(rm(A[2],p.v[0]),rm(A[3],p.v[1]));
      q.v[2]=ra(rm(A[4],p.v[2]),rm(A[5],p.v[3])); q.v[3]=ra(rm(A[6],p.v[2]),rm(A[7],p.v[3]));
      uint64_t k=key(&q); if(ins(k)){ if(sp>=cap/2){printf("stack\n");return 1;} stack[sp++]=k; }
      if(cnt>cap*0.7){printf("full %llu\n",(unsigned long long)cnt); return 1;}
    }
  }
  printf("%s pairs=%llu\n",found?"ok":"EXCLU",(unsigned long long)cnt); return 0;
}
