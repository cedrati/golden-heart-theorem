/* Agent S2 : enumeration exhaustive des (n,Y) d'une classe de formes + test exact d2=0.
   usage: enum A B C g tu uu N m t mode(0=stats,1=dump) [Nmin]
   Forme primitive f=[A,B,C], A>0, disc Dp=B^2-4AC ; (tu,uu) : tu^2-Dp uu^2=4, unite propre fondamentale.
   Representations primitives n'=f(x,y)>0 modulo <M,-I> : domaine y>=0, (t-Bu)y < 2Aux, 2Ax+By>0.
   n=g n', b = g*B'' (B'' coeff median de f o gamma, gamma de 1re colonne (x,y)), 2mY-t = b mod 2n.
   d2 : via cocycle F (lemme de l'agent P), entiers 128 bits.                                      */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef __int128 i128; typedef long long ll;
static ll egcd(ll a, ll b, ll *x, ll *y){ ll x0=1,y0=0,x1=0,y1=1; while(b){ ll q=a/b,t; t=a-q*b;a=b;b=t; t=x0-q*x1;x0=x1;x1=t; t=y0-q*y1;y0=y1;y1=t;} *x=x0;*y=y0; return a; }
static ll fdiv(ll a, ll b){ ll q=a/b; if((a%b!=0)&&((a<0)!=(b<0))) q--; return q; }
/* 2*F1(g), g=(a,b,c,d) */
static i128 F2(ll a, ll b, ll c, ll d){ ll a00=a,b00=b,c00=c,d00=d;
  static ll qs[400]; int k=0;
  while(c!=0){ ll q=fdiv(2*a+c,2*c); a-=q*c; b-=q*d; ll ta=a,tb=b; a=c;b=d;c=-ta;d=-tb; qs[k++]=q; if(k>=400){fprintf(stderr,"overflow qs %lld %lld %lld %lld\n",a00,b00,c00,d00);exit(1);} }
  ll s=a; i128 kk=(i128)b*s;
  i128 G0=(i128)s*kk*kk, G1=(i128)s*2*kk; i128 A=s, C=0;
  for(int i=k-1;i>=0;i--){ i128 t=G0; G0=-G1; G1=t; t=A; A=-C; C=t; i128 q=qs[i];
    i128 nG0=G0+q*G1+A*q*q+C*q*(q*q+5)/3; i128 nG1=G1+2*q*A+C*q*q; G0=nG0; G1=nG1; A=A+q*C; }
  return G1;
}
static void pr128(FILE*f,i128 v){ char buf[64]; int k=0; int neg=v<0; if(neg)v=-v; if(v==0)buf[k++]='0'; while(v){buf[k++]='0'+(int)(v%10);v/=10;} if(neg)fputc('-',f); while(k)fputc(buf[--k],f); }
static ll inv_mod(ll x, ll n){ ll u,v; ll g=egcd(x,n,&u,&v); if(g!=1) return -1; u%=n; if(u<0)u+=n; return u; }
#define KEEP 40
double bestr[KEEP]; ll bestn[KEEP], besty[KEEP]; double bestd[KEEP]; int nbest=0;
static void keep(double r, ll n, ll Y, double d){
  if(nbest<KEEP){ bestr[nbest]=r;bestn[nbest]=n;besty[nbest]=Y;bestd[nbest]=d;nbest++; return; }
  int w=0; for(int i=1;i<KEEP;i++) if(bestr[i]>bestr[w]) w=i;
  if(r<bestr[w]){ bestr[w]=r;bestn[w]=n;besty[w]=Y;bestd[w]=d; }
}
int main(int argc, char**argv){
  ll A=atoll(argv[1]),B=atoll(argv[2]),C=atoll(argv[3]),g=atoll(argv[4]),tu=atoll(argv[5]),uu=atoll(argv[6]);
  ll N=atoll(argv[7]), m=atoll(argv[8]), t=atoll(argv[9]); int mode=atoi(argv[10]); ll Nmin= argc>11? atoll(argv[11]):0;
  ll Dp=B*B-4*A*C; if(A<=0||(tu*tu-Dp*uu*uu)!=4){fprintf(stderr,"bad input\n");return 1;}
  /* check automorph M=((t-Bu)/2,-Cu;Au,(t+Bu)/2) */
  { ll p=(tu-B*uu)/2, q=-C*uu, r=A*uu, s=(tu+B*uu)/2; i128 fa=(i128)A*p*p+(i128)B*p*r+(i128)C*r*r, fc=(i128)A*q*q+(i128)B*q*s+(i128)C*s*s;
    if(fa!=A||fc!=C||(i128)p*s-(i128)q*r!=1||(tu-B*uu)%2){fprintf(stderr,"bad automorph\n");return 1;} }
  ll Np=N/g; double sD=sqrtl((long double)Dp), th2=(-B+sD)/(2.0*A), s=sD/A;
  double eps=(tu+uu*sD)/2.0;
  ll ymax=(ll)(eps*sqrt((double)Np/A)*A/sD)+3;
  double slope=(double)(tu-B*uu)/(2.0*A*uu);
  ll nraw=0,nadm=0,nzero=0,ngcd=0,nnonint=0,nnon240=0; FILE*fs=fopen(getenv("S2SMALL")?getenv("S2SMALL"):"/dev/null","w"); FILE*fr=fopen(getenv("S2SAMPLE")?getenv("S2SAMPLE"):"/dev/null","w"); ll samp=getenv("S2RATE")?atoll(getenv("S2RATE")):1000;
  /* stats by decade */
  int ND=16; ll cnt[16]={0}; double minr[16], mind[16]; ll minrn[16]; for(int i=0;i<ND;i++){minr[i]=1e300;mind[i]=1e300;minrn[i]=0;}
  for(ll y=0;y<=ymax;y++){
    double L2max=(2.0*Np/A)/(s*y+sqrt(s*s*(double)y*y+4.0*Np/A));
    double xlo=th2*y; double xl2=slope*y; if(xl2>xlo) xlo=xl2;
    double xhi=th2*y+L2max;
    if(xhi<xlo-2) continue;
    ll x0=(ll)floor(xlo)-2, x1=(ll)floor(xhi)+2;
    for(ll x=x0;x<=x1;x++){
      i128 np=(i128)A*x*x+(i128)B*x*y+(i128)C*y*y;
      if(np<=0||np>Np) continue;
      if((i128)2*A*x+(i128)B*y<=0) continue;
      if(!((i128)(tu-B*uu)*y < (i128)2*A*uu*x)) continue;
      ll r,sv; ll gg=egcd(x,y,&sv,&r); /* x*sv + y*r = gg */
      if(gg!=1 && gg!=-1) continue;
      if(gg==-1){sv=-sv;r=-r;}
      /* want x*s - y*r' = 1 : s=sv, r'=-r */
      ll rr=-r, ss=sv;
      nraw++;
      ll n=(ll)np*g; if(n<Nmin) continue;
      { ll u1,v1; if(egcd(n%m,m,&u1,&v1)!=1){ngcd++; continue;} }
      ll n5=n%5; if(!(n5==0||n5==1||n5==4)) continue;
      i128 Bpp=(i128)2*A*x*rr+(i128)B*((i128)x*ss+(i128)y*rr)+(i128)2*C*y*ss;
      i128 b=(i128)g*Bpp; i128 h=b+t; if(h%2!=0){fprintf(stderr,"parity!\n");return 1;} h/=2;
      ll hm=(ll)(((h%n)+n)%n); ll mi=inv_mod(((m%n)+n)%n,n); ll Y=(ll)(((i128)hm*mi)%n);
      ll a=(Y+m)%n; if(a<0)a+=n;
      ll dY=inv_mod(Y,n), da=inv_mod(a,n);
      if(n==1||dY<0||da<0){ if(n>1){fprintf(stderr,"non unit n=%lld Y=%lld\n",n,Y);} continue; }
      nadm++;
      i128 GY=F2(Y,(ll)(((i128)Y*dY-1)/n),n,dY), Ga=F2(a,(ll)(((i128)a*da-1)/n),n,da);
      i128 P=GY-Ga; i128 Q=(i128)a*a+(i128)da*da-(i128)Y*Y-(i128)dY*dY+4;
      i128 qq=Q/n, rem=Q%n; if(rem<0){rem+=n;qq--;}
      i128 W=P-(i128)4*n+qq;   /* 2 d2 eps = W + rem/n */
      int zero=(W==0&&rem==0);
      if(rem!=0||(W%2)!=0) nnonint++; else { i128 D2=W/2; if(D2%240!=0) nnon240++;
        if(D2<(i128)480000&&D2>-(i128)480000){ fprintf(fs,"%lld %lld ",n,Y); pr128(fs,D2); fputc('\n',fs);} 
        if(nadm%samp==0){ fprintf(fr,"%lld %lld ",n,Y); pr128(fr,D2); fputc('\n',fr);} }
      double d2=((double)W+(double)rem/(double)n)/2.0;
      double rr2=fabs(d2)/(2.0*n-2.0/n);
      if(zero){ nzero++; printf("ZERO n=%lld Y=%lld\n",n,Y); fflush(stdout);}
      int dec=(int)floor(log10((double)n)); if(dec>15)dec=15;
      cnt[dec]++; if(rr2<minr[dec]){minr[dec]=rr2;minrn[dec]=n;} if(fabs(d2)<mind[dec])mind[dec]=fabs(d2);
      keep(rr2,n,Y,d2);
      if(mode==1) printf("P %lld %lld %.6g\n",n,Y,d2);
    }
  }
  printf("# d2 non entier %lld, d2 entier non divisible par 240 %lld\n",nnonint,nnon240); printf("# raw primitive reps %lld, rejetes gcd(n,m)>1 %lld, admissibles (5|12n(n^2-1)) %lld, zeros %lld, ymax %lld\n",nraw,ngcd,nadm,nzero,ymax);
  for(int i=0;i<ND;i++) if(cnt[i]) printf("# decade 10^%d : %lld couples, min r=%.4g (n=%lld), min|d2|=%.4g\n",i,cnt[i],minr[i],minrn[i],mind[i]);
  /* sort best */
  for(int i=0;i<nbest;i++) for(int j=i+1;j<nbest;j++) if(bestr[j]<bestr[i]){double t1=bestr[i];bestr[i]=bestr[j];bestr[j]=t1; t1=bestd[i];bestd[i]=bestd[j];bestd[j]=t1; ll t2=bestn[i];bestn[i]=bestn[j];bestn[j]=t2; t2=besty[i];besty[i]=besty[j];besty[j]=t2;}
  for(int i=0;i<nbest;i++) printf("# best r=%.6g n=%lld Y=%lld d2=%.10g\n",bestr[i],bestn[i],besty[i],bestd[i]);
  return 0;
}
