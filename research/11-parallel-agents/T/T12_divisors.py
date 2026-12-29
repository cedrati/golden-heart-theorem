"""Decomposition par diviseurs : C(n,x) = sum_{d|n,d>1} C*(d,x), C* = somme sur k premiers a d.
Cible 4(n^2-1)/15 = sum_{d|n,d>1} 4 J2(d)/15. Test : les solutions satisfont-elles l'equation diviseur par diviseur ?"""
import pickle, sys, mpmath as mp
from math import gcd
from sympy import divisors, factorint
mp.mp.dps=40
def Cstar(d,x):
    return mp.fsum(mp.csc(mp.pi*k/d)**2*mp.csc(mp.pi*k*x/d)**2 for k in range(1,d) if gcd(k,d)==1)
def J2(d):
    r=d*d
    for p in factorint(d): r=r*(p*p-1)//(p*p)
    return r
exec(open('T11_census_coinc.py').read().split("res=pickle")[0])
res=pickle.load(open(sys.argv[1],'rb'))
from collections import Counter
st=Counter()
for n,a,b in res:
    if n>620: continue
    loc=all(abs(Cstar(d,b%d)-Cstar(d,a%d)-mp.mpf(4*J2(d))/15)<1e-20 for d in divisors(n) if d>1)
    Js=set(); Ss=set()
    for ap in reps(a,n):
        J=Jw(mat(ap,n)); Js.add(normal(J)); Js.add(normal(J.mirror()))
    for bp in reps(b,n):
        S_=Sig(mat(bp,n)); Ss.add(normal(S_)); Ss.add(normal(S_.mirror()))
    co=bool(Js&Ss); prime=len(factorint(n))==1 and list(factorint(n).values())==[1]
    st[(co,loc,prime)]+=1
    if not co: print('non-coinc',n,factorint(n),a,b,'local-par-diviseur:',loc)
print('(coincidence, equation diviseur par diviseur, n premier):',dict(st))
