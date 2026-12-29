"""Pour chaque paire du recensement general (T7) : est-ce une coincidence polynomiale
Sigma(b/n) = +-u^k J(a/n) (a miroir et representants +-x^{+-1} pres) ?"""
import pickle, sys
from tlib import *
def mat(x,n):
    # matrice de SL2(Z) de premiere colonne (x,n)
    g,u,v=xgcd(x,n); assert g==1
    # u x + v n = 1 -> (x, -v; n, u)
    return (x,-v,n,u)
def xgcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=xgcd(b,a%b); return (g,y,x-(a//b)*y)
def normal(p):
    c=p.coeffs()
    if not c: return ()
    if c[0]<0: c=[-z for z in c]
    return tuple(c)
def reps(x,n): return {x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n}
res=pickle.load(open(sys.argv[1],'rb'))
good=0; bad=[]
for n,a,b in res:
    Js=set()
    for ap in reps(a,n):
        J=Jw(mat(ap,n)); Js.add(normal(J)); Js.add(normal(J.mirror()))
    Ss=set()
    for bp in reps(b,n):
        S_=Sig(mat(bp,n)); Ss.add(normal(S_)); Ss.add(normal(S_.mirror()))
    if Js&Ss: good+=1
    else: bad.append((n,a,b))
print('paires:',len(res),' coincidences polynomiales:',good,' non:',len(bad)); print('non-coincidences:',bad[:30])
