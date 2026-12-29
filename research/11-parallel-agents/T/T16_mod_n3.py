"""I(x) mod n^3 : (I(x) + (3/5) n (x^2+x^-2) lift ) / n^2 mod n est-il un polynome de Laurent symetrique en x (deg<=8) ?"""
import numpy as np, sympy as sp
from math import gcd
for n in [101,131,151]:
    j=np.arange(n,dtype=np.int64); P=(6*j*j-6*j*n+n*n).astype(np.int64)
    xs=[x for x in range(1,n)]
    I={x:int(np.dot(P,P[(j*x)%n])) for x in xs}
    inv5=pow(5,-1,n*n*n)
    rows=[];rhs=[]
    for x in xs:
        xi=pow(x,-1,n*n*n)
        r=(I[x] + 3*inv5*n*((x*x+xi*xi)))%(n**3)
        assert r%(n*n)==0, 'mod n^2'
        rhs.append((r//(n*n))%n)
        xi1=pow(x,-1,n); rows.append([ (pow(x,k,n)+pow(xi1,k,n))%n for k in range(0,9)])
    M=sp.Matrix(rows); b=sp.Matrix(rhs)
    # solve mod n by Gaussian elimination
    A=M.row_join(b); A=A.applyfunc(lambda z:z%n)
    from sympy import GF
    from sympy.polys.matrices import DomainMatrix
    dm=DomainMatrix.from_Matrix(A).convert_to(GF(n))
    rk=dm.rank(); rk0=DomainMatrix.from_Matrix(M.applyfunc(lambda z:z%n)).convert_to(GF(n)).rank()
    print(n,'rang base',rk0,'rang augmente',rk, '=> polynomial' if rk==rk0 else '=> NON polynomial (deg<=8)')
