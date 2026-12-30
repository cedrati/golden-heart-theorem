from lam import word, inv1, mm
import math, random, itertools
import sympy as sp
rows=[]
for _ in range(400):
    c=random.randint(-200,200); a=random.randint(-200,200)
    if math.gcd(a,c)!=1: continue
    g=inv1(word(a,c)); G,A=g
    Gi=[[G[1][1],-G[0][1]],[-G[1][0],G[0][0]]]
    C=mm(Gi,A)
    rows.append((G,C))
a,b,c,d=sp.symbols('a b c d')
mons=[a*a,a*b,a*c,b*b,b*c,b*d,c*c,c*d,d*d,sp.Integer(1)]
for (i,j) in [(0,0),(0,1),(1,0),(1,1)]:
    X=sp.Matrix([[m.subs({a:G[0][0],b:G[0][1],c:G[1][0],d:G[1][1]}) for m in mons] for G,C in rows])
    y=sp.Matrix([C[i][j] for G,C in rows])
    sol=(X.T*X).LUsolve(X.T*y)
    res=X*sol-y
    print(i,j,sum(mons[k]*sol[k] for k in range(len(mons))), max(abs(r) for r in res))
