"""Controle : le long d'une classe r + s k, d2 (signe) est-il un polynome de degre 3 ? et d2^2 de degre 6 sur 40 points."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lines import *
for w in [(1,9,11,2,2),(2,2,5,5,5)]:
    E=Eof(w); m=mval(E); S=Strip(E); d=D2safe(E,m)
    for p in S.verts[:4]:
        a,b=p; _,x,y=egcd(a,b); g0=(y,-x)
        A=(E[0]-1,E[1],E[2],E[3]-1); gam=math.gcd(A[0]*a+A[1]*b,A[2]*a+A[3]*b); s=(m//math.gcd(m,gam))**2
        for r in range(s):
            f=lambda j:(g0[0]+j*a,g0[1]+j*b)
            if not adm(E,m,*f(r)): continue
            K=list(range(-20,20)); v=[d(f(r+s*k)) for k in K]
            P2=newton_interp(K[:7],[t*t for t in v[:7]]); ok2=all(evalp(P2,k)==t*t for k,t in zip(K,v))
            P1=newton_interp(K[:4],v[:4]); ok1=all(evalp(P1,k)==t for k,t in zip(K,v))
            print(w,p,'s',s,'r',r,'d2^2 deg<=6 sur 40 pts:',ok2,' d2 signe cubique:',ok1, 'coef dominant d2:',P1[3] if ok1 else None)
            break
