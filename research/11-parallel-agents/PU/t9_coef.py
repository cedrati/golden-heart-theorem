from pumpcore import *
import random, collections
from sympy import Rational, symbols, solve
random.seed(3)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
def coefs(vals,mu):
    g=[v-vals[0] for v in vals]
    b=[g[i+3]-(mu+1)*g[i+2]+(mu+1)*g[i+1]-g[i] for i in range(3)]  # (E-1)(E^2-mu E+1) g = alpha*(2-mu)
    alpha=Fr(b[0],2-mu)
    # g1 = alpha + u1(mu/2-1)+u2/2 ; g2 = 2alpha + u1((mu^2-2)/2-1) + u2 mu/2
    a11,a12,c1=Fr(mu,2)-1,Fr(1,2),g[1]-alpha
    a21,a22,c2=Fr(mu*mu-2,2)-1,Fr(mu,2),g[2]-2*alpha
    D=a11*a22-a12*a21; u1=(c1*a22-a12*c2)/D; u2=(a11*c2-a21*c1)/D
    return alpha,u1,u2
if __name__!="__main__": raise SystemExit
out=collections.Counter(); rows=[]
for (n,Y,dd) in random.sample(L,300):
    u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); s=Fr(rofg(gw),m)
    for i in range(1,len(u)+1):
        for V in Vs:
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G1,s) is None: continue
            vals,G2,ng=seq(gw,G1,6); mu=(G1[0]+G1[3])**2-2
            a,u1,u2=coefs(vals,mu)
            if (a,u1,u2)!=(0,0,0): rows.append((a,u1,u2,u2/u1 if u1 else None, a/u1 if u1 else None))
            out[(a==0,u1==0,u2==0)]+=1
print(out)
for r in rows[:15]: print([str(x) for x in r])
