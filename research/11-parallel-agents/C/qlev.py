"""Passage au niveau q=u^2 : V_c=(A,uB)/u^l, M'=diag(1,u) M diag(1,1/u)."""
import sys; sys.path.insert(0,'/tmp/agents/C')
from lib import *
import numpy as np
def toq(a):
    """Laurent en u de parite pure -> (shift_q, coeffs) ; a = u^p * f(u^2)"""
    if a.iszero(): return (0,[0])
    c=a.coeffs(); s=a.s
    assert all(x==0 for i,x in enumerate(c) if i%2), 'parite'
    return (s, c[::2])   # a = u^s * sum c[j] q^j
def Mprime(E):
    M=Mof(E)
    return [[M[0][0], M[0][1]*UI],[M[1][0]*U, M[1][1]]]
def Vq(e,N):
    v=vc(e,N); a=v[0]; b=v[1]*U
    # common parity
    if a.iszero(): p=b.s%2
    else: p=a.s%2
    if not b.iszero(): assert b.s%2==p
    return [a,b],p
def evq(a,qs,us=None):
    """evaluate Laurent-in-u a (pure parity p) at q values: returns u^{-p} a(u) as function of q"""
    s,c=toq(a)
    # a = u^s f(q); s=p+2k -> u^{-p} a = q^k f(q)
    k=(s-(s%2))//2
    f=np.polyval(c[::-1],qs)
    return f*qs**k
