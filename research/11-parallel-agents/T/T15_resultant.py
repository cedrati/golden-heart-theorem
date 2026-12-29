"""(a) Verifie la congruence I(x) = -(3/5) n (x^2+x^-2) mod n^2 pour n premier a 30 (composes inclus).
(b) Consequence : d2=0 => (Y^2+Y^-2) - (a^2+a^-2) = 4 mod n, a=Y+m.  Avec mY^2 - tY + m = 0 mod n : n | Res."""
import numpy as np, sympy as sp
from math import gcd
bad=0; cnt=0
for n in range(7,700):
    if gcd(n,30)!=1: continue
    j=np.arange(n,dtype=np.int64); P=(6*j*j-6*j*n+n*n).astype(np.int64)
    inv5=pow(5,-1,n)
    for x in range(1,n):
        if gcd(x,n)!=1: continue
        I=int(np.dot(P,P[(j*x)%n])); xi=pow(x,-1,n)
        cnt+=1
        if (I//n + 3*inv5*(x*x+xi*xi))%n!=0 or I%n: bad+=1
print('congruence mod n^2 : %d tests, %d echecs'%(cnt,bad))
Y=sp.symbols('Y')
for name,m,t in [('jumelles / (2,2,5,5,5)',28,-786),('(1,3,3) & (1,1,7)',4,-18),('(1,2,2)',3,-11),('(3,3,3)',6,-38)]:
    q=m*Y**2-t*Y+m; a=Y+m
    G=sp.expand((Y**4+1)*a**2 - (a**4+1)*Y**2 - 4*Y**2*a**2)   # (Y^2+Y^-2)-(a^2+a^-2)-4, * Y^2 a^2
    R=sp.resultant(q,G,Y)
    print(name,'m',m,'t',t,'Res =',R,' =',sp.factorint(R) if R!=0 else 0)
