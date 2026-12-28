#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long U;typedef __uint128_t W;typedef long long L;
#define P ((1ULL<<61)-1)
static inline U ml(U a,U b){W x=(W)a*b;U r=(U)(x&P)+(U)(x>>61);return r>=P?r-P:r;}
static inline U ad(U a,U b){U r=a+b;return r>=P?r-P:r;}static inline U sb(U a,U b){return a>=b?a-b:a+P-b;}
U pw(U a,U e){U r=1;while(e){if(e&1)r=ml(r,a);a=ml(a,a);e>>=1;}return r;}
#define MX 3000001
U *pu[2],*pi[2];U d[2],di[2];
typedef struct{U a,b,c,d;}M;
static void rho(L x,L y,int k,M*R){ // first column +-(x,y)
 M m={1,0,0,1};while(y){L q=x>=0?(x+y-1)/y:-((-x)/y),r=q*y-x;
  U X,Y;if(q>=0){X=pu[k][q];Y=pi[k][q];}else{X=pi[k][-q];Y=pu[k][-q];}
  U br=ml(sb(X,Y),di[k]);M n;n.a=ml(m.a,X);n.b=ad(ml(m.a,br),ml(m.b,Y));n.c=ml(m.c,X);n.d=ad(ml(m.c,br),ml(m.d,Y));
  m.a=n.b;m.b=sb(0,n.a);m.c=n.d;m.d=sb(0,n.c);x=y;y=r;} // y sign ignored: use (y,r)
 *R=m;}
L gc(L a,L b){while(b){L t=a%b;a=b;b=t;}return a<0?-a:a;}
int par(U a,U c,U a2,U c2){return ml(a,c2)==ml(c,a2);}
int main(int ac,char**av){L LIM=atoll(av[1]);FILE*f=fopen("in.txt","r");U u[2];fscanf(f,"%llu %llu",u,u+1);
 for(int k=0;k<2;k++){pu[k]=malloc(8*MX);pi[k]=malloc(8*MX);U v=pw(u[k],P-2);pu[k][0]=pi[k][0]=1;for(int i=1;i<MX;i++){pu[k][i]=ml(pu[k][i-1],u[k]);pi[k][i]=ml(pi[k][i-1],v);}d[k]=sb(u[k],v);di[k]=pw(d[k],P-2);}
 L s,st,m,t;U X[2][3];
 while(fscanf(f,"%lld %lld %lld %lld",&s,&st,&m,&t)==4){for(int k=0;k<2;k++)for(int j=0;j<3;j++)fscanf(f,"%llu",&X[k][j]);
  L cnt=0,fe=0,fN=0,N;for(N=st;!fN&&cnt<LIM&&N<MX/2;N+=st)for(L e=0;e<N;e++){if(gc(e,N)!=1)continue;L e2=e+t*(N/st)/(m/ (L)1>0?1:1)*0;W dummy=0;(void)dummy;
    // e2 = e + t*N/m
    L num=t*(N/st);L q=m/st; /* m = q*st, t = q*t0 */ e2=e+num/q; if(gc(e2,N)!=1)continue;cnt++;
    int ok=1;for(int k=0;k<2&&ok;k++){M a,b;rho(e,N,k,&a);rho(e2,N,k,&b);
     U p=ad(ml(X[k][0],a.a),ml(X[k][1],a.c)),r=ml(X[k][2],a.c);if(!par(p,r,b.a,b.c)){ok=0;break;}
     U wa=sb(a.a,ml(d[k],a.b)),wc=sb(a.c,ml(d[k],a.d)),va=sb(b.a,ml(d[k],b.b)),vc=sb(b.c,ml(d[k],b.d));
     p=ad(ml(X[k][0],wa),ml(X[k][1],wc));r=ml(X[k][2],wc);if(!par(p,r,va,vc))ok=0;}
    if(ok){fe=e;fN=N;break;}}
  if(fN)printf("s %lld m %lld pas %lld : %lld/%lld (N=%lld*pas)\n",s,m,st,fe,fN,fN/st);else printf("s %lld m %lld pas %lld : RIEN jusqu a N=%lld*pas\n",s,m,st,N/st);fflush(stdout);}
}
