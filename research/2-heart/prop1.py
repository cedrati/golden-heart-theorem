import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sympy as sp
from seedwords import rho,u,d,U_
from seedgen import gof
import pickle
from cls import cyc,E_of,mul
ok=True
for e,N in [(1,3),(2,5),(3,7),(5,12),(7,19),(11,30)]:
    g=gof(e,N); M=rho(g); P=(M*U_(1)*M.inv()).applyfunc(sp.cancel)
    J=sp.cancel(M[1,0]-d*M[1,1]); Jb=J.subs(u,1/u)
    r=sp.simplify((U_(1)*P).trace()-(2-J*Jb)); ok&= r==0
print('Prop 1 (tr rho(T P_c) = 2 - J Jbar) sur 6 pointes :',ok)
# classes : graine scalaire m=2 et p=1 vs recensement
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
W=(0,1,1,0); inv=lambda M:(M[3],-M[1],-M[2],M[0])
E2=ecls(mul(mul(inv((0,-1,1,-3)),(-1,2,-1,1)),W))
# p=1 : g1=S^-1 L^0 T = S^-1 T, g2 = S^-1 T^2
Si=(0,1,-1,0); E1=ecls(mul(mul(inv(mul(Si,(1,2,0,1))),mul(Si,(1,1,0,1))),W))
Cn=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
from collections import Counter
c=Counter()
for L in Cn.values():
    for r in L:
        k=ecls(E_of(r['a'],r['b'],r['s']))
        if k in (E1,E2): c[(('p=1' if k==E1 else 'm=2 scalaire'),r['m'],r['gold'])]+=1
print('classes E1',E1,'E2',E2); print(c)
print('lignes dorees du recensement :',sum(r['gold'] for L in Cn.values() for r in L))
