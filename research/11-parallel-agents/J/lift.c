/* lift.c : exact-ish lifting test.
   usage: lift file_at_target(N,K)  N0 K0  N1 K1  m  seed  [maxfib_log2]
   base level (N0,K0): full BFS of pair orbits with transversals (target precision).
   For each component (base orbit of a start s): Schreier generators of Stab_base(s), reduced to their
   affine action on the fibre pi^{-1}(s) (lifts of s at target), m random subproducts (Babai) -> T.
   Fibre F(s) = <T>-orbit of the seeds (all starts landing in this component, transported to s).
   Then for every good base point p (condition at base level), test tau_p * F(s): first at intermediate
   level (N1,K1) (grouping), then at target.  Prints ok/EXCLU with counts.
   Matrices are in SL2 (det 1), inverse = adjugate (checked). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int N,K,N0,K0,N1,K1,NA; /* NA = N/N0 */
typedef struct {int c[8];} R;
static R rm(R a,R b){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++){long s=0; for(int j=0;j<=i;j++) s+=(long)a.c[j]*b.c[i-j]; r.c[i]=s%N;} return r;}
static R ra(R a,R b){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) r.c[i]=(a.c[i]+b.c[i])%N; return r;}
static R rs(R a,R b){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) r.c[i]=(a.c[i]-b.c[i]+N)%N; return r;}
static R rneg(R a){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) r.c[i]=(N-a.c[i])%N; return r;}
static int req(R a,R b){for(int i=0;i<K;i++) if(a.c[i]!=b.c[i]) return 0; return 1;}
static R rone(void){R r; memset(&r,0,sizeof r); r.c[0]=1%N; return r;}
static R rzero(void){R r; memset(&r,0,sizeof r); return r;}
static R red(R a,int n,int k){R r; memset(&r,0,sizeof r); for(int i=0;i<k;i++) r.c[i]=a.c[i]%n; return r;}
/* reduction mod J = Ann(I): coeff i<K-K0 mod N, i>=K-K0 mod NA */
static R redJ(R a){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) r.c[i]= (i<K-K0)? a.c[i] : a.c[i]%NA; return r;}
static R rd(FILE*f){R r; memset(&r,0,sizeof r); for(int i=0;i<K;i++) if(fscanf(f,"%d",&r.c[i])!=1) exit(3); return r;}
typedef struct {R v[4];} P;
typedef struct {R m[8];} G;   /* pair of 2x2 matrices: m[0..3] acts on v0,v1 ; m[4..7] on v2,v3 */
static P act(const G*g,const P*p){P q; const R*A=g->m;
  q.v[0]=ra(rm(A[0],p->v[0]),rm(A[1],p->v[1])); q.v[1]=ra(rm(A[2],p->v[0]),rm(A[3],p->v[1]));
  q.v[2]=ra(rm(A[4],p->v[2]),rm(A[5],p->v[3])); q.v[3]=ra(rm(A[6],p->v[2]),rm(A[7],p->v[3])); return q;}
static G gmul(const G*a,const G*b){G c; for(int t=0;t<2;t++){const R*A=a->m+4*t,*B=b->m+4*t; R*C=c.m+4*t;
  C[0]=ra(rm(A[0],B[0]),rm(A[1],B[2])); C[1]=ra(rm(A[0],B[1]),rm(A[1],B[3]));
  C[2]=ra(rm(A[2],B[0]),rm(A[3],B[2])); C[3]=ra(rm(A[2],B[1]),rm(A[3],B[3]));} return c;}
static G ginv(const G*a){G c; for(int t=0;t<2;t++){const R*A=a->m+4*t; R*C=c.m+4*t;
  R det=rs(rm(A[0],A[3]),rm(A[1],A[2])); if(!req(det,rone())){fprintf(stderr,"det!=1\n"); exit(4);}
  C[0]=A[3]; C[1]=rneg(A[1]); C[2]=rneg(A[2]); C[3]=A[0];} return c;}
static G gid(void){G g; for(int i=0;i<8;i++) g.m[i]=rzero(); g.m[0]=g.m[3]=g.m[4]=g.m[7]=rone(); return g;}
static P psub(P a,P b){P r; for(int t=0;t<4;t++) r.v[t]=rs(a.v[t],b.v[t]); return r;}
static P padd(P a,P b){P r; for(int t=0;t<4;t++) r.v[t]=ra(a.v[t],b.v[t]); return r;}
static u128 pkey(const P*p,int n,int k){u128 x=0; for(int t=0;t<4;t++) for(int i=0;i<k;i++) x=x*n+(p->v[t].c[i]%n); return x;}
static P punkey(u128 x){P p; memset(&p,0,sizeof p); for(int t=3;t>=0;t--) for(int i=K-1;i>=0;i--){p.v[t].c[i]=x%N; x/=N;} return p;}
static P preduce(const P*p,int n,int k){P q; for(int t=0;t<4;t++) q.v[t]=red(p->v[t],n,k); return q;}
/* generic open-addressing hash u128 -> int */
typedef struct {u128*k; int*v; uint64_t cap,n;} HM;
static uint64_t hh(u128 k){uint64_t lo=(uint64_t)k,hi=(uint64_t)(k>>64); uint64_t h=(lo^(hi*0xC2B2AE3D27D4EB4FULL))*0x9E3779B97F4A7C15ULL; return h^(h>>31);}
static void hinit(HM*h,uint64_t cap){h->cap=cap; h->n=0; h->k=calloc(cap,sizeof(u128)); h->v=malloc(cap*sizeof(int)); if(!h->k||!h->v){printf("mem\n");exit(1);}}
static void hfree(HM*h){free(h->k); free(h->v);}
static int hget(HM*h,u128 k){k+=1; uint64_t i=hh(k)&(h->cap-1); while(h->k[i]){ if(h->k[i]==k) return h->v[i]; i=(i+1)&(h->cap-1);} return -1;}
static int hput(HM*h,u128 k,int v){ /* returns existing value or -1 if inserted */
  k+=1; uint64_t i=hh(k)&(h->cap-1); while(h->k[i]){ if(h->k[i]==k) return h->v[i]; i=(i+1)&(h->cap-1);}
  if(h->n > h->cap*0.7){printf("hash full\n"); exit(1);} h->k[i]=k; h->v[i]=v; h->n++; return -1;}
/* data */
int nh,ns,nx; G*H,*Hi; P*S; R M[4]; R*X;
static int cond(const P*p,int n,int k){ /* condition at level (n,k) */
  R w0=red(ra(rm(M[0],p->v[0]),rm(M[1],p->v[1])),n,k), w1=red(ra(rm(M[2],p->v[0]),rm(M[3],p->v[1])),n,k);
  R b0=p->v[2],b1=p->v[3];
  for(int i=0;i<nx;i++){ if(req(w0,red(rm(X[i],b0),n,k)) && req(w1,red(rm(X[i],b1),n,k))) return 1;} return 0;}
/* affine map on fibre: w -> L w + c ; L = G mod J, c in I^4 */
typedef struct {G L; P c;} AF;
static AF afcomp(const AF*a,const AF*b){ /* a o b */ AF r; r.L=gmul(&a->L,&b->L); for(int i=0;i<8;i++) r.L.m[i]=redJ(r.L.m[i]);
  r.c=padd(act(&a->L,&b->c),a->c); return r;}
static u128 afkey(const AF*a){u128 x=0; uint64_t h1=1469598103934665603ULL,h2=0x9E3779B97F4A7C15ULL;
  for(int i=0;i<8;i++) for(int j=0;j<K;j++){h1=(h1^a->L.m[i].c[j])*1099511628211ULL; h2=(h2+a->L.m[i].c[j]+1)*0xC2B2AE3D27D4EB4FULL; h2^=h2>>29;}
  for(int t=0;t<4;t++) for(int j=0;j<K;j++){h1=(h1^a->c.v[t].c[j])*1099511628211ULL; h2=(h2+a->c.v[t].c[j]+1)*0xC2B2AE3D27D4EB4FULL; h2^=h2>>29;}
  x=((u128)h1<<64)|h2; return x;}
static uint64_t rng=88172645463325252ULL; static uint64_t xr(void){rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d %d",&N,&K)!=2) return 3;
  N0=atoi(argv[2]);K0=atoi(argv[3]);N1=atoi(argv[4]);K1=atoi(argv[5]); int m=atoi(argv[6]); rng^=atoll(argv[7])*0x9E3779B97F4A7C15ULL;
  int fl=argc>8?atoi(argv[8]):24; int all=argc>9; NA=N/N0;
  if(fscanf(f,"%d",&nh)!=1) return 3; H=malloc(sizeof(G)*nh); Hi=malloc(sizeof(G)*nh);
  for(int h=0;h<nh;h++){ for(int t=0;t<8;t++) H[h].m[t]=rd(f); Hi[h]=ginv(&H[h]); }
  if(fscanf(f,"%d",&ns)!=1) return 3; S=malloc(sizeof(P)*ns); for(int s=0;s<ns;s++) for(int t=0;t<4;t++) S[s].v[t]=rd(f);
  for(int t=0;t<4;t++) M[t]=rd(f); if(fscanf(f,"%d",&nx)!=1) return 3; X=malloc(sizeof(R)*nx); for(int i=0;i<nx;i++) X[i]=rd(f);
  fprintf(stderr,"N=%d K=%d base %d/%d mid %d/%d m=%d nh=%d ns=%d nx=%d\n",N,K,N0,K0,N1,K1,m,nh,ns,nx);
  /* base BFS */
  int cap0=1<<22; HM hb; hinit(&hb,1ULL<<23);
  G*tau=malloc(sizeof(G)*cap0),*taui=malloc(sizeof(G)*cap0); int*comp=malloc(sizeof(int)*cap0); P*pt=malloc(sizeof(P)*cap0);
  int np=0,nc=0; int*croot=malloc(sizeof(int)*ns),*cend=malloc(sizeof(int)*ns);
  /* seeds per comp, as fibre offsets */
  P*seed=malloc(sizeof(P)*ns); int*seedc=malloc(sizeof(int)*ns); int nseed=0;
  for(int s=0;s<ns;s++){
    u128 bk=pkey(&S[s],N0,K0); int q=hget(&hb,bk);
    if(q>=0){ P sp=act(&taui[q],&S[s]); seed[nseed]=psub(sp,pt[croot[comp[q]]]); seedc[nseed]=comp[q]; nseed++; continue;}
    int c=nc++; croot[c]=np; hput(&hb,bk,np); tau[np]=gid(); taui[np]=gid(); comp[np]=c; pt[np]=S[s]; np++;
    seed[nseed]=psub(S[s],S[s]); seedc[nseed]=c; nseed++;
    for(int i=croot[c];i<np;i++){
      for(int h=0;h<nh;h++){ P q2=act(&H[h],&pt[i]); u128 k2=pkey(&q2,N0,K0);
        if(hget(&hb,k2)<0){ if(np>=cap0){printf("base too big\n");return 1;} hput(&hb,k2,np); pt[np]=q2; tau[np]=gmul(&H[h],&tau[i]); taui[np]=gmul(&taui[i],&Hi[h]); comp[np]=c; np++; } }
    }
    cend[c]=np;
  }
  long good0=0; for(int i=0;i<np;i++) if(cond(&pt[i],N0,K0)) good0++;
  fprintf(stderr,"base points=%d comps=%d seeds=%d good_base=%ld\n",np,nc,nseed,good0);
  long totfib=0,totgood1=0,totgood=0; int found=0;
  for(int c=0;c<nc && (all||!found);c++){
    int r=croot[c]; P sh=pt[r];
    {int gb=0; for(int i=r;i<cend[c];i++) if(cond(&pt[i],N0,K0)){gb=1;break;} if(!gb && !getenv("ALLCOMP")) continue;}
    /* Schreier gens -> affine, dedup, random subproducts */
    HM hd; hinit(&hd,1ULL<<23); AF*acc=malloc(sizeof(AF)*m); AF idA; idA.L=gid(); for(int t=0;t<4;t++) idA.c.v[t]=rzero();
    for(int j=0;j<m;j++) acc[j]=idA; long D=0,tot=0;
    for(int i=r;i<cend[c];i++) for(int h=0;h<nh;h++){
      P q2=act(&H[h],&pt[i]); int j2=hget(&hb,pkey(&q2,N0,K0)); G t1=gmul(&H[h],&tau[i]); G sg=gmul(&taui[j2],&t1); tot++;
      AF a; a.L=sg; for(int t=0;t<8;t++) a.L.m[t]=redJ(a.L.m[t]); a.c=psub(act(&sg,&sh),sh);
      u128 kk=afkey(&a); if(hput(&hd,kk,1)>=0) continue; D++;
      uint64_t bits=0; for(int j=0;j<m;j++){ if((j&63)==0) bits=xr(); if(bits&1) acc[j]=afcomp(&a,&acc[j]); bits>>=1; }
    }
    hfree(&hd);
    /* fibre orbit */
    HM hf; hinit(&hf,1ULL<<fl); uint64_t fcap=(1ULL<<fl)*7/10+2; u128*fb=malloc(sizeof(u128)*fcap); if(!fb){printf("mem\n");exit(1);} long nf=0;
    for(int s=0;s<nseed;s++) if(seedc[s]==c){ {u128 kk=pkey(&seed[s],N,K); if(hput(&hf,kk,nf)<0) fb[nf++]=kk;} }
    for(long i=0;i<nf;i++){ P fi=punkey(fb[i]); if((i&((1<<20)-1))==0 && i) fprintf(stderr,"  fibre bfs %ld/%ld\n",i,nf); for(int j=0;j<m;j++){ P w=padd(act(&acc[j].L,&fi),acc[j].c); u128 kk=pkey(&w,N,K); if(hput(&hf,kk,nf)<0){ if((uint64_t)nf>=fcap){printf("fibre full\n");exit(1);} fb[nf++]=kk;} }}
    totfib+=nf*(long)(cend[c]-r);
    /* group fibre by mid level */
    HM hg; hinit(&hg,1ULL<<fl); int*gfirst=malloc(sizeof(int)*nf),*gnext=malloc(sizeof(int)*nf); int ng=0; int*grep=malloc(sizeof(int)*nf);
    for(long i=0;i<nf;i++){ P fbi=punkey(fb[i]); P full=padd(sh,fbi); u128 k1=pkey(&full,N1,K1); int g=hget(&hg,k1); if(g<0){g=ng++; hput(&hg,k1,g); gfirst[g]=-1;} gnext[i]=gfirst[g]; gfirst[g]=i; }
    long good1=0,goodt=0;
    for(int i=r;i<cend[c] && (all||!found);i++){ if(!cond(&pt[i],N0,K0)) continue;
      for(int g=0;g<ng && (all||!found);g++){ int i0=gfirst[g]; P fbi0=punkey(fb[i0]); P full=padd(sh,fbi0); P q=act(&tau[i],&full); if(!cond(&q,N1,K1)) continue; good1++;
        for(int e=i0;e>=0;e=gnext[e]){ P fbe=punkey(fb[e]); P fu=padd(sh,fbe); P q2=act(&tau[i],&fu); if(cond(&q2,N,K)){ goodt++; found=1; if(!all) break; } } } }
    fprintf(stderr,"comp %d: base=%d schreier=%ld distinct_aff=%ld fibre=%ld midgroups=%d good_mid=%ld good_target=%ld\n",c,cend[c]-r,tot,D,nf,ng,good1,goodt);
    totgood1+=good1; totgood+=goodt;
    hfree(&hf); hfree(&hg); free(fb); free(gfirst); free(gnext); free(grep); free(acc);
  }
  printf("%s base=%d comps=%d good_base=%ld total_target_pairs=%ld good_mid=%ld good_target=%ld%s\n",found?"ok":"EXCLU",np,nc,good0,totfib,totgood1,totgood,found?" (stopped at first)":"");
  return 0;
}
