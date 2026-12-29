from plib import *
import random
random.seed(1); bad=0; n=0
for c in range(-25,26):
  for a in range(-30,31):
    if gcd(a,c)!=1: continue
    g=mk(a,c)
    for k in (-2,0,3):
      h=mul(g,(1,k,0,1)); n+=1
      if F(h)[1]!=Phi1(h): bad+=1; print(h,F(h),Phi1(h)) if bad<5 else None
print(n,'bad',bad)
