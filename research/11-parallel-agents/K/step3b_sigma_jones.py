"""Sigma(gamma) (q-denominateur MGO) est-il, a unite pres, le polynome de Jones (t=-q) d'un entrelacs a 2 ponts de meme determinant ?"""
from step2_jones import *
tot=0; hit=0
for s in range(3,40):
    tab={canon_from_bracket(bracket(cf(s,x),(1,-1))) for x in range(1,s) if gcd(x,s)==1}
    for b in range(1,s):
        if gcd(b,s)!=1: continue
        y=pow(b,-1,s); g=(b,(b*y-1)//s,s,y)
        P=Sig(g); c=P.coeffs(); qc=canon(c[::2]) if all(x==0 for x in c[1::2]) else canon(c[1::2])
        tot+=1; hit+= qc in tab
print('fractions b/s, s<40 :',tot,' Sigma = Jones d un 2-ponts :',hit)
