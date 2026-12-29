import sys,random; sys.path.insert(0,'/tmp/agents/D')
from lib import *
from math import gcd
P=(1<<61)-1
class F:
    __slots__=('v',)
    def __init__(s,v): s.v=v%P
    def __add__(s,o): return F(s.v+(o.v if isinstance(o,F) else o))
    __radd__=__add__
    def __sub__(s,o): return F(s.v-(o.v if isinstance(o,F) else o))
    def __rsub__(s,o): return F((o.v if isinstance(o,F) else o)-s.v)
    def __mul__(s,o): return F(s.v*(o.v if isinstance(o,F) else o))
    __rmul__=__mul__
    def __neg__(s): return F(-s.v)
    def __truediv__(s,o): return s*F(pow((o.v if isinstance(o,F) else o),P-2,P))
    def __rtruediv__(s,o): return F(o)*F(pow(s.v,P-2,P))
    def __pow__(s,n): return F(pow(s.v,n,P)) if n>=0 else F(pow(pow(s.v,P-2,P),-n,P))
US=[F(random.Random(5).randrange(2,P)),F(random.Random(6).randrange(2,P))]
def Mnum(h,u):
    R=rho_num(h,u,F(1)); d=u-u**-1
    K=[[d,F(1)],[F(1),-d]]
    X=mmul(R,K,lambda a,b:a*b,lambda a,b:a+b); X[0][0]=X[0][0]-1; X[1][1]=X[1][1]-1; return X
def vec(e,N,u):
    g=complete(e,N) if N else ((1,0,0,1) if e==1 else (-1,0,0,-1))
    R=rho_num(g,u,F(1)); return R[0][0],R[1][0]
def sols(E,NM,first=False):
    h=imul(E,W); Ms=[Mnum(h,u) for u in US]; out=[]; bad=[]
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N; g=gcd(p,q)
            if g==0: continue
            p//=g;q//=g
            ok=True
            for u,M in zip(US,Ms):
                x,y=vec(e,N,u); z,w=vec(p,q,u)
                r=M[0][0]*x+M[0][1]*y; s=M[1][0]*x+M[1][1]*y
                if (r*w-s*z).v: ok=False;break
            if ok:
                out.append((e,N,g))
                if first: return out
    return out
if __name__=='__main__':
    E=tuple(map(int,sys.argv[1:5])); NM=int(sys.argv[5])
    print(sols(E,NM))
