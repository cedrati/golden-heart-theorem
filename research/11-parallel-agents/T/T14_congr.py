"""Congruence de I(x)=36 n^4 S22(x,n) modulo n^2 (analogue de 12 n s(x,n) = x + x^{-1} mod n pour Dedekind).
Test : I(x)/n mod n  =?  alpha*(x^2 + x^-2) + beta  mod n."""
import numpy as np
from math import gcd
for n in [101,103,107,109,113,127,131,137,139,149,151,157]:
    j=np.arange(n,dtype=np.int64); P=(6*j*j-6*j*n+n*n).astype(np.int64)
    xs=[x for x in range(2,n) if gcd(x,n)==1]
    vals={x:int(np.dot(P,P[(j*x)%n])) for x in [1]+xs}
    assert all(v%n==0 for v in vals.values())
    # solve alpha,beta from x=2,3 then check all
    def u(x): xi=pow(x,-1,n); return (x*x+xi*xi)%n
    found=None
    for a in range(n):
        b=(vals[2]//n - a*u(2))%n
        if all((vals[x]//n - a*u(x)-b)%n==0 for x in xs[:12]):
            found=(a,b); break
    ok=found and all((vals[x]//n - found[0]*u(x)-found[1])%n==0 for x in xs)
    print(n,found,ok, 'alpha*30 mod n =', (found[0]*30)%n if found else None, 'beta*30 mod n',(found[1]*30)%n if found else None)
