import sympy as sp
from cls import *
u=sp.symbols('u'); d=u-1/u
def U_(n): return sp.Matrix([[u**n,sp.cancel((u**n-u**-n)/d)],[0,u**-n]])
S=sp.Matrix([[0,-1],[1,0]])
def rho(g):
    a,b,c,dd=g; M=sp.eye(2)
    while c:
        n=a//c; M=M*U_(n)*S; a,b,c,dd=c,dd,-(a-n*c),-(b-n*dd)
        M=M.applyfunc(sp.expand)
    return (M*U_(a*b)*a).applyfunc(sp.expand)
def lam(s,a,m):
    X=rho(gam(a,s))*sp.Matrix([1,-d]); Y=rho(gam((a-m)%s,s))*sp.Matrix([1,0])
    v=(X-Y/u).applyfunc(lambda e:sp.factor(sp.expand(e))); return v
seen={}
for s,a,m in R:
    k=(m,cyc(E_of(a,a-m,s))[1]); seen.setdefault(k,[]).append((s,a,m))
for k,v in seen.items():
    l=set()
    for t in v[:4]:
        w=lam(*t); 
        l.add((str(sp.factor(sp.expand(w[0]))),str(sp.simplify(w[1]))))
    print(k,v[:4]); [print('    ',x) for x in l]
