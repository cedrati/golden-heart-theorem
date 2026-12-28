#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long U;typedef __uint128_t W;typedef long long L;
#define P ((1ULL<<61)-1)
static inline U ml(U a,U b){W x=(W)a*b;U r=(U)(x&P)+(U)(x>>61);return r>=P?r-P:r;}
static inline U ad(U a,U b){U r=a+b;return r>=P?r-P:r;}static inline U sb(U a,U b){return a>=b?a-b:a+P-b;}
U pw(U a,U e){U r=1;while(e){if(e&1)r=ml(r,a);a=ml(a,a);e>>=1;}return r;}
#define B 8192
U lo[2][2][B],hi[2][2][B],d[2],di[2];
static inline U pp(int k,int s,L q){return q<B?lo[k][s][q]:ml(lo[k][s][q&(B-1)],hi[k][s][q>>13]);}
typedef struct{U a,b,c,d;}M;
static void rho(L x,L y,int k,M*R){M m={1,0,0,1};while(y){L q=x>=0?(x+y-1)/y:-((-x)/y),r=q*y-x;U X,Y;if(q>=0){X=pp(k,0,q);Y=pp(k,1,q);}else{X=pp(k,1,-q);Y=pp(k,0,-q);}
  U br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);x=y;y=r;}*R=m;}
L gc(L a,L b){while(b){L t=a%b;a=b;b=t;}return a<0?-a:a;}
L iv(L a,L n){L r=n,nr=((a%n)+n)%n,t=0,nt=1;while(nr){L q=r/nr,z=t-q*nt;t=nt;nt=z;z=r-q*nr;r=nr;nr=z;}return r==1?((t%n)+n)%n:-1;}
int main(int ac,char**av){L NMAX=atoll(av[1]);double dummy;FILE*f=fopen(ac>2?av[2]:"in.txt","r");U u[2];if(fscanf(f,"%llu %llu",u,u+1)!=2)return 1;
 for(int k=0;k<2;k++){U v=pw(u[k],P-2);U bs[2]={u[k],v};for(int s=0;s<2;s++){lo[k][s][0]=hi[k][s][0]=1;U g=pw(bs[s],B);for(int i=1;i<B;i++){lo[k][s][i]=ml(lo[k][s][i-1],bs[s]);hi[k][s][i]=ml(hi[k][s][i-1],g);}}d[k]=sb(u[k],v);di[k]=pw(d[k],P-2);}
 L s,st,m,t;U X[2][3];
 while(fscanf(f,"%lld %lld %lld %lld",&s,&st,&m,&t)==4){for(int k=0;k<2;k++)for(int j=0;j<3;j++)if(fscanf(f,"%llu",&X[k][j])!=1)return 1;
  L q=m/st,t0=t/q;L*I=malloc(8*st);for(L i=0;i<st;i++)I[i]=st>1?iv(i,st):0;L fe=0,fN=0,cnt=0,N,k;L*A=malloc(8*st);
  for(k=1;(N=k*st)<=NMAX&&!fN;k++){if(k!=s&&k!=2*s)continue;L sh=k*t0;int na=0;for(L x=0;x<st;x++){L y=(((x+sh)%st)+st)%st;if(I[x]<0||I[y]<0)continue;L p=(x+I[x])%st,r=(y+I[y])%st;if((p*p-r*r)%st==0)A[na++]=x;}
   for(L j=0;j<k&&!fN;j++)for(int i=0;i<na;i++){L e=j*st+A[i],e2=e+sh;if(gc(e,N)!=1||gc(e2,N)!=1)continue;
    if(k>40){L z=(e+iv(e,N))%N,w=((e2+iv(e2,N))%N+N)%N;if(((__int128)z*z-(__int128)w*w)%N!=0)continue;}
    cnt++;int ok=1;for(int kk=0;kk<2&&ok;kk++){M a,b;rho(e,N,kk,&a);rho(e2,N,kk,&b);U p=ad(ml(X[kk][0],a.a),ml(X[kk][1],a.c)),r=ml(X[kk][2],a.c);if(ml(p,b.c)!=ml(r,b.a)){ok=0;break;}
     U wa=sb(a.a,ml(d[kk],a.b)),wc=sb(a.c,ml(d[kk],a.d)),va=sb(b.a,ml(d[kk],b.b)),vc=sb(b.c,ml(d[kk],b.d));p=ad(ml(X[kk][0],wa),ml(X[kk][1],wc));r=ml(X[kk][2],wc);if(ml(p,vc)!=ml(r,va))ok=0;}
    if(ok){fe=e;fN=N;break;}}}
  if(fN)printf("s %lld m %lld pas %lld : %lld/%lld (N=%lld*pas)\n",s,m,st,fe,fN,fN/st);else printf("s %lld m %lld pas %lld : RIEN jusqu a N=%lld (%lld*pas), %lld essais\n",s,m,st,k*st,k,cnt);fflush(stdout);free(I);free(A);}
}
