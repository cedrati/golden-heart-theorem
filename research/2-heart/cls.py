import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# classes de conjugaison E = gamma_b'^-1 gamma_a W (det -1, trace -m^2) pour chaque coincidence
import pickle
from collections import Counter,defaultdict
from math import gcd,isqrt
R=pickle.load(open(_os.path.join(RES,'1-slope-and-core/hits.pkl'),'rb'))
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def gam(a,s):
    a%=s; d=pow(a,-1,s); return (a,(a*d-1)//s,s,d)
inv=lambda M:(M[3],-M[1],-M[2],M[0])
TiSi=mul((1,-1,0,1),(0,1,-1,0))
def E_of(a,b,s): # a,b entiers avec a-b=+-m ; gamma non reduits mod s
    ga=gam(a,s); k=(a-ga[0])//s; ga=mul((1,k,0,1),ga)
    gb=gam(b,s); k=(b-gb[0])//s; gb=mul((1,k,0,1),gb)
    return mul(mul(inv(mul(gb,TiSi)),ga),(0,1,1,0))
def cyc(E):
    """periode (mot cyclique) du point fixe attractif de E (det -1), en matrices (c,1;1,0); renvoie (signe, mot canonique)"""
    a,b,c,d=E; t=a+d; D=t*t+4; sg=1
    if t<0: a,b,c,d,t,sg=-a,-b,-c,-d,-t,-1
    # point fixe x=(a-d+sqrt D)/(2c) -> forme (P+sqrtD)/Q
    if c==0: return None
    P,Q=a-d,2*c
    if (D-P*P)%Q: raise ValueError
    r=isqrt(D); 
    seen={};w=[]
    while (P,Q) not in seen:
        seen[(P,Q)]=len(w)
        q=(P+r)//Q if Q>0 else (P+r+1)//Q
        w.append(q); P=q*Q-P; Q=(D-P*P)//Q
    per=w[seen[(P,Q)]:]
    # puissance: trace du produit
    M=(1,0,0,1)
    n=0
    while True:
        for q in per: M=mul(M,(q,1,1,0))
        n+=1
        if M[0]+M[3]>=t: break
    w=per*n; assert M[0]+M[3]==t,(E,per,n,t)
    rots=[tuple(w[i:]+w[:i]) for i in range(len(w))]
    return sg,min(rots)
if __name__=='__main__':
    print(cyc(E_of(25,28,89)),cyc(E_of(234,238,751)))
    C=defaultdict(Counter)
    for s,a,m in R:
        E=E_of(a,a-m,s); C[m][(E[0]+E[3],cyc(E))]+=1
    for m in sorted(C):
        print('m',m)
        for k,v in C[m].most_common(): print('   ',k,v)
