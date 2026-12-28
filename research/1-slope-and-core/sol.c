#include <stdio.h>
#include <stdlib.h>
typedef long long L;
int main(int c,char**v){L S=atoll(v[1]);int M=atoi(v[2]);
for(L m=3;m<=M;m++)for(L s=m+3;s<S;s++){L r=s%m; if(r!=1&&r!=m-1)continue;
 L f=((m*1*(1-m)+2-m)%s+s)%s; // value at a=1
 L d=((m*(3-m)+2)%s+s)%s, e=(2*m)%s; // f(2)-f(1)
 for(L a=1;a<s;a++){ if(!f&&a>m)printf("%lld %lld %lld\n",s,a,m); f+=d; if(f>=s)f-=s; d+=e; if(d>=s)d-=s;}}}
