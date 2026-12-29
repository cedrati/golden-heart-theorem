#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long U;typedef __uint128_t Q;typedef long long L;
#define P ((1ULL<<61)-1)
static inline U ml(U a,U b){Q x=(Q)a*b;U r=(U)(x&P)+(U)(x>>61);return r>=P?r-P:r;}
static inline U ad(U a,U b){U r=a+b;return r>=P?r-P:r;}static inline U sb(U a,U b){return a>=b?a-b:a+P-b;}
U pw(U a,U e){U r=1;while(e){if(e&1)r=ml(r,a);a=ml(a,a);e>>=1;}return r;}
#define B 65536
U pt[2][2*B+1],d[2],di[2];static inline U pp(int k,L q){if(q>B||q<-B)return pw(pt[k][B+(q>0?1:-1)],q>0?q:-q);return pt[k][q+B];}
typedef struct{U a,b,c,d;}M;
static M rho(L a,L b,L c,L dd,int k){M m={1,0,0,1};while(c){L q=a/c;if(a%c&&((a<0)!=(c<0)))q--;U X=pp(k,q),Y=pp(k,-q),br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);
 L a2=a-q*c,b2=b-q*dd;a=c;b=dd;c=-a2;dd=-b2;}
 if(a<0){m.a=sb(0,m.a);m.b=sb(0,m.b);m.c=sb(0,m.c);m.d=sb(0,m.d);b=-b;}U X=pp(k,b),Y=pp(k,-b),br=ml(sb(X,Y),di[k]);U nb=ad(ml(m.a,br),ml(m.b,Y)),nd=ad(ml(m.c,br),ml(m.d,Y));m.b=nb;m.d=nd;m.a=ml(m.a,X);m.c=ml(m.c,X);return m;}
/* first column only of rho(g) with g.inf=e/N, up to unit */
static void col(L e,L N,int k,U*x,U*y){M m={1,0,0,1};L a=e,c=N;while(c){L q=a/c;if(a%c&&((a<0)!=(c<0)))q--;U X=pp(k,q),Y=pp(k,-q),br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);L a2=a-q*c;a=c;c=-a2;}*x=m.a;*y=m.c;}
L gc(L a,L b){a=a<0?-a:a;b=b<0?-b:b;while(b){L t=a%b;a=b;b=t;}return a;}
int main(int ac,char**av){L NM=atoll(av[1]);U us[2]={123456789123456789ULL%P,987654321987654321ULL%P};for(int k=0;k<2;k++){U v=pw(us[k],P-2);pt[k][B]=1;for(int i=1;i<=B;i++){pt[k][B+i]=ml(pt[k][B+i-1],us[k]);pt[k][B-i]=ml(pt[k][B-i+1],v);}d[k]=sb(us[k],v);di[k]=pw(d[k],P-2);}
 L id,m,a,b,c,dd;while(scanf("%lld %lld %lld %lld %lld %lld",&id,&m,&a,&b,&c,&dd)==6){U X[2][4];for(int k=0;k<2;k++){M R=rho(b,a,dd,c,k);X[k][0]=sb(ad(ml(R.a,d[k]),R.b),1);X[k][1]=sb(R.a,ml(R.b,d[k]));X[k][2]=ad(ml(R.c,d[k]),R.d);X[k][3]=sb(sb(R.c,ml(R.d,d[k])),1);}
  L cnt=0,fe=0,fN=-1; L N0=atoll(av[2]); L EM=atoll(av[3]);
  for(L N=N0;N<=NM&&fN<0;N++){ int rs[64]; int nr=0; L mm=m;
    for(L r=0;r<mm;r++){ L p=(a-1)*r+b*N, q=c*r+(dd-1)*N; if(((p%mm)+mm)%mm==0 && ((q%mm)+mm)%mm==0) rs[nr++]=r; }
    if(N==0){ rs[0]=1; nr=1; }
    for(int ri=0;ri<nr && fN<0;ri++){ if(N==0) continue; L lo=-EM, hi=EM; L e0=lo+((rs[ri]-lo)%mm+mm)%mm;
     for(L e=e0;e<=hi;e+=mm){ if(e>=-3*N && e<=3*N) continue;L p=(a-1)*e+b*N,q=c*e+(dd-1)*N;if(p%m||q%m)continue;if(gc(e,N)!=1||gc(p,q)!=m)continue;p/=m;q/=m;cnt++;int ok=1;for(int k=0;k<2&&ok;k++){U x,y,z,w;col(e,N,k,&x,&y);col(p,q,k,&z,&w);U r=ad(ml(X[k][0],x),ml(X[k][1],y)),s=ad(ml(X[k][2],x),ml(X[k][3],y));if(ml(r,w)!=ml(s,z))ok=0;}if(ok){fe=e;fN=N;break;}}
    }
  }
  printf("%lld %lld %lld %lld\n",id,fe,fN,cnt);fflush(stdout);}}
