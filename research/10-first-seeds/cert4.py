import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/cert2.py')).read().split("\nif __name__")[0])
from sympy import Poly, GF
q_=sp.symbols('q'); s_=sp.symbols('s')
def pmod(p,g,l): # lists high->low, g monic
    p=[x%l for x in p]
    while len(p)>=len(g):
        c=p[0]
        if c:
            for i in range(len(g)): p[i]=(p[i]-c*g[i])%l
        p.pop(0)
    return p
def certext(a,LM=120,first=True):
    m,w=a; E=Eof(w); M=Mq(E); f=toq(F(E),0); N=[toq(M[0][0],0),toq(M[0][1],1),toq(M[1][0],-1),toq(M[1][1],0)]
    n=max(f); hi=[f.get(n-i,0) for i in range(2*n+1)] # F(q) q^n
    Ns=[]
    for d in N:
        if d: lo,h=min(d),max(d); Ns.append([d.get(h-i,0) for i in range(h-lo+1)])
    for l in PR[:LM]:
        fa=Poly(hi,q_,modulus=l).factor_list()[1]
        for g,e in fa:
            c=[int(x)%l for x in g.all_coeffs()]; 
            if c[0]!=1: iv_=pow(c[0],-1,l); c=[x*iv_%l for x in c]
            r=c[::-1]
            if r[0]==0: continue
            iv_=pow(r[0],-1,l); r=[x*iv_%l for x in r]
            if r!=c or c==[1,l-1]: continue     # self-reciprocal irreducible, q=1 excluded  (l=2: q=-1=1 excluded)
            if any(any(pmod(p,c,l)) for p in Ns): return ('ext',l,c,'mult',e)
    return None
if __name__=='__main__':
    D=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/cert.pkl'),'rb')); rest=[(m,w) for m,w,s,r in D if s=='S' and not r]; V=[(m,w) for m,w,s,r in D if s=='V']
    with Pool(2) as p: R=p.map(certext,rest,chunksize=1); RV=p.map(certext,V,chunksize=2)
    for z,r in zip(rest,R): print(*z,r)
    print(Counter(bool(r) for r in R),'viables rejetes',[(z,r) for z,r in zip(V,RV) if r]); pickle.dump(dict(zip(rest,R)),open(_os.path.join(RES,'10-first-seeds/data/cert4.pkl'),'wb'))
