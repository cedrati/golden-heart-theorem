#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long U; typedef __uint128_t Q; typedef long long L;
U P;
static inline U ml(U a,U b){return (U)((Q)a*b%P);}
static inline U ad(U a,U b){U r=a+b;return r>=P?r-P:r;} static inline U sb(U a,U b){return a>=b?a-b:a+P-b;}
U pw(U a,U e){U r=1;while(e){if(e&1)r=ml(r,a);a=ml(a,a);e>>=1;}return r;}
U us[2],ui[2],di[2];
static U upow(int k,L q){ if(q>=0) return pw(us[k],q); return pw(ui[k],-q);}
typedef struct{U a,b,c,d;}M;
static M rho(L a,L b,L c,L dd,int k){M m={1,0,0,1};while(c){L q=a/c;if(a%c&&((a<0)!=(c<0)))q--;U X=upow(k,q),Y=upow(k,-q),br=ml(sb(X,Y),di[k]);U na=ml(m.a,X),nb=ad(ml(m.a,br),ml(m.b,Y)),nc=ml(m.c,X),nd=ad(ml(m.c,br),ml(m.d,Y));m.a=nb;m.b=sb(0,na);m.c=nd;m.d=sb(0,nc);
 L a2=a-q*c,b2=b-q*dd;a=c;b=dd;c=-a2;dd=-b2;}
 if(a<0){m.a=sb(0,m.a);m.b=sb(0,m.b);m.c=sb(0,m.c);m.d=sb(0,m.d);b=-b;}U X=upow(k,b),Y=upow(k,-b),br=ml(sb(X,Y),di[k]);U nb=ad(ml(m.a,br),ml(m.b,Y)),nd=ad(ml(m.c,br),ml(m.d,Y));m.b=nb;m.d=nd;m.a=ml(m.a,X);m.c=ml(m.c,X);return m;}
L gc(L a,L b){a=a<0?-a:a;b=b<0?-b:b;while(b){L t=a%b;a=b;b=t;}return a;}
L inv_mod(L a,L m){L t=0,nt=1,r=m,nr=((a%m)+m)%m;while(nr){L q=r/nr,tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return t;}
int main(int ac,char**av){
 P=strtoull(av[1],0,10); us[0]=strtoull(av[2],0,10); us[1]=strtoull(av[3],0,10);
 U x0[2],x1[2]; x0[0]=strtoull(av[4],0,10);x1[0]=strtoull(av[5],0,10);x0[1]=strtoull(av[6],0,10);x1[1]=strtoull(av[7],0,10);
 L B=atoll(av[8]); L A0=ac>9?atoll(av[9]):-B;
 for(int k=0;k<2;k++){ui[k]=pw(us[k],P-2);di[k]=pw(sb(us[k],ui[k]),P-2);}
 L n=0,f=0;
 for(L a=A0;a<=B;a++) for(L c=0;c<=B;c++){ if(gc(a,c)!=1) continue;
   if(c==0){ if(a!=1) continue; }
   L d0 = c? (c==1?0:inv_mod(a,c)) : 1;
   L dstart = c? d0 - ((d0+B)/c)*c : 1, dstep = c? c : 1;
   for(L d=dstart; d<=B; d+=dstep){ if(d<-B) continue; L b;
     if(c==0){ for(b=-B;b<=B;b++){ n++; int ok=1; for(int k=0;k<2&&ok;k++){M m=rho(1,b,0,1,k);U v0=ad(ml(m.a,x0[k]),ml(m.b,x1[k])),v1=ad(ml(m.c,x0[k]),ml(m.d,x1[k]));if(ml(v0,x1[k])!=ml(v1,x0[k]))ok=0;} if(ok){printf("F %lld %lld %lld %lld\n",1LL,b,0LL,1LL);f++;} } break; }
     if((a*d-1)%c) continue; b=(a*d-1)/c; if(b>B||b<-B) continue; n++;
     int ok=1; for(int k=0;k<2&&ok;k++){M m=rho(a,b,c,d,k);U v0=ad(ml(m.a,x0[k]),ml(m.b,x1[k])),v1=ad(ml(m.c,x0[k]),ml(m.d,x1[k]));if(ml(v0,x1[k])!=ml(v1,x0[k]))ok=0;}
     if(ok){printf("F %lld %lld %lld %lld\n",a,b,c,d);fflush(stdout);f++;}
   }}
 printf("END tested %lld found %lld\n",n,f);}
