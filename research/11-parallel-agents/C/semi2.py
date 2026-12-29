import sys,pickle,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt, floor
mp.dps=200
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
def fixed(E):
    a,b,c,d=E  # c x^2 + (d-a) x - b = 0
    D=(d-a)**2+4*b*c; r=sqrt(mpf(D))
    return [(a-d+r)/(2*c),(a-d-r)/(2*c)]
def cfx(x,n):
    out=[]
    for _ in range(n):
        f=floor(x); out.append(int(f)); x=x-f
        if x==0: break
        x=1/x
    return out
def semis_of(L):
    S=set()
    for j in range(1,len(L)+1):
        for t in range(1,L[j-1]+1):
            seq=L[:j-1]+[t]
            x=Fr(seq[-1])
            for a in seq[-2::-1]: x=a+1/x
            S.add(x)
    return S
if __name__=='__main__':
    from collections import Counter; C=Counter(); bad=[]
    for m,w,E,c,cp in F:
        xs=fixed(E); S=[semis_of(cfx(x,40)) for x in xs]
        X=Fr(*c) if c[1] else 'inf'; Y=Fr(*cp) if cp[1] else 'inf'
        key=tuple(int(X in s) for s in S)+tuple(int(Y in s) for s in S)
        C[key]+=1
        if sum(key)==0: bad.append((m,w,c,cp,[cfx(x,12) for x in xs]))
    print(C); print(len(bad)); [print(b) for b in bad[:12]]
