// Q2b : pour G = M_V fixe (trace 34), toutes les X entieres de trace -784, det -1, tr(XG)=tau, |x|<=B.
// X=(x,y;z,w), w=-784-x. Sortie : x y z w
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 i128;
int main(int argc,char**argv){
  long g00=atol(argv[1]),g01=atol(argv[2]),g10=atol(argv[3]),g11=atol(argv[4]),tau=atol(argv[5]),B=atol(argv[6]);
  for(long x=-B;x<=B;x++){
    long w=-784-x;
    // tr(XG)= x g00 + y g10 + z g01 + w g11 = tau ; det: x w - y z = -1
    // y = (tp - z g01)/g10 , tp = tau - x g00 - w g11
    i128 tp=(i128)tau-(i128)x*g00-(i128)w*g11;
    i128 K=(i128)x*w+1; // = y z
    // z (tp - z g01) = K g10  ->  g01 z^2 - tp z + K g10 = 0
    i128 A=g01, Bq=-tp, C=K*g10;
    if(A==0){ if(Bq!=0 && (-C)%Bq==0){ i128 z=-C/Bq; i128 num=tp-z*g01; if(num%g10==0) printf("%ld %ld %ld %ld\n",x,(long)(num/g10),(long)z,w);} continue;}
    i128 Dd=Bq*Bq-4*A*C; if(Dd<0) continue;
    long double s=sqrtl((long double)Dd); i128 r=(i128)s; while(r*r>Dd) r--; while((r+1)*(r+1)<=Dd) r++;
    if(r*r!=Dd) continue;
    for(int sg=-1;sg<=1;sg+=2){ i128 num=-Bq+sg*r; if(num%(2*A)) continue; i128 z=num/(2*A);
      i128 yn=tp-z*g01; if(yn%g10) continue; printf("%ld %ld %ld %ld\n",x,(long)(yn/g10),(long)z,w); if(r==0)break;}
  }
}
