#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long U; typedef __uint128_t Q; typedef long long L;
U P;
static inline U ml(U a,U b){return (U)((Q)a*b%P);}
static inline U ad(U a,U b){U r=a+b;return r>=P?r-P:r;} static inline U sb(U a,U b){return a>=b?a-b:a+P-b;}
U pw(U a,U e){U r=1;while(e){if(e&1)r=ml(r,a);a=ml(a,a);e>>=1;}return r;}
#define MK 16
U us[MK],ui[MK],di[MK];
static U upow(int k,L q){ if(q>=0) return pw(us[k],q); return pw(ui[k],-q);}
typedef struct{U a,b,c,d;}M;
static M rho(L a,L b,L c,L dd,int k){M m={1,0,0,1};while(c){L q=a/c;if(a%c&&((a<0)!=(c<0)))q--;U X=upow(k,q),Y=upow(k,-q),br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);
 L a2=a-q*c,b2=b-q*dd;a=c;b=dd;c=-a2;dd=-b2;}
 if(a<0){m.a=sb(0,m.a);m.b=sb(0,m.b);m.c=sb(0,m.c);m.d=sb(0,m.d);b=-b;}U X=upow(k,b),Y=upow(k,-b),br=ml(sb(X,Y),di[k]);U nb=ad(ml(m.a,br),ml(m.b,Y)),nd=ad(ml(m.c,br),ml(m.d,Y));m.b=nb;m.d=nd;m.a=ml(m.a,X);m.c=ml(m.c,X);return m;}
static void col(L e,L N,int k,U*x,U*y){M m={1,0,0,1};L a=e,c=N;while(c){L q=a/c;if(a%c&&((a<0)!=(c<0)))q--;U X=upow(k,q),Y=upow(k,-q),br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);L a2=a-q*c;a=c;c=-a2;}*x=m.a;*y=m.c;}
L gc(L a,L b){a=a<0?-a:a;b=b<0?-b:b;while(b){L t=a%b;a=b;b=t;}return a;}
int main(int ac,char**av){
 /* stdin: P nf r k0 k1 (x 2nf) \n id m E00 E01 E10 E11 ; args NMAX N0 W [print] */
 L NM=atoll(av[1]),N0=atoll(av[2]),WW=atoll(av[3]); int pr=ac>4;
 int nf; scanf("%llu %d",&P,&nf); U K0[MK],K1[MK];
 for(int j=0;j<2*nf;j++){scanf("%llu %llu %llu",&us[j],&K0[j],&K1[j]);}
 int nr=2*nf; us[nr]=1234567891234567ULL%P; us[nr+1]=7654321987654321ULL%P;
 for(int k=0;k<nr+2;k++){ui[k]=pw(us[k],P-2);di[k]=pw(sb(us[k],ui[k]),P-2);}
 L id,m,a,b,c,dd; scanf("%lld %lld %lld %lld %lld %lld",&id,&m,&a,&b,&c,&dd);
 U X[2][4]; for(int t=0;t<2;t++){int k=nr+t; M R=rho(b,a,dd,c,k); U d=sb(us[k],ui[k]);
   X[t][0]=sb(ad(ml(R.a,d),R.b),1);X[t][1]=sb(R.a,ml(R.b,d));X[t][2]=ad(ml(R.c,d),R.d);X[t][3]=sb(sb(R.c,ml(R.d,d)),1);}
 static L cnt[1<<10][2]; L tot=0;
 for(L N=N0;N<=NM;N++){ L lo=N?-WW*N:1, hi=N?WW*N:1;
   for(L e=lo;e<=hi;e++){ if(N==0&&e!=1) continue; L p=(a-1)*e+b*N,q=c*e+(dd-1)*N; if(p%m||q%m)continue; if(gc(e,N)!=1||gc(p,q)!=m)continue; p/=m;q/=m; tot++;
     int key=0; for(int f=0;f<nf;f++){int ok=1; for(int r=0;r<2;r++){int k=2*f+r; U x,y; col(e,N,k,&x,&y); if(ml(x,K1[k])!=ml(y,K0[k])) ok=0;} if(ok) key|=1<<f;}
     int sol=1; for(int t=0;t<2&&sol;t++){int k=nr+t; U x,y,z,w; col(e,N,k,&x,&y); col(p,q,k,&z,&w); U r=ad(ml(X[t][0],x),ml(X[t][1],y)),s=ad(ml(X[t][2],x),ml(X[t][3],y)); if(ml(r,w)!=ml(s,z)) sol=0;}
     cnt[key][sol]++;
     if(pr && (key||sol)) printf("P %lld %lld key=%d sol=%d\n",e,N,key,sol);
   }}
 printf("R %lld m=%lld tot=%lld",id,m,tot); for(int k=0;k<(1<<nf);k++) for(int s=0;s<2;s++) if(cnt[k][s]) printf(" [f=%d,sol=%d]:%lld",k,s,cnt[k][s]); printf("\n");
}
