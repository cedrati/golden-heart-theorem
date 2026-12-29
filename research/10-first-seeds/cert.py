import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
import numpy as np
from multiprocessing import Pool
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]
PR=primes(3000)
def tpoly(f): # f = c0 + sum c_k (u^k+u^-k) -> value function through Chebyshev at t
    n=max(f); return [f.get(k,0) for k in range(n+1)]
def val(c,t,mod=None):
    # sum c_k * T_k, T_0=1 , T_k=u^k+u^-k
    a,b=2,t; s=c[0]
    for k in range(1,len(c)):
        s+=c[k]*b; a,b=b,t*b-a
        if mod: b%=mod
    return s%mod if mod else s
def ev2(d,t,l): # laurent -> a+b u in F_l[u]/(u^2-tu+1)
    if not d: return (0,0)
    K=max(map(abs,d)); pw={0:(1,0)}; x=(1,0)
    for k in range(1,K+1): x=(-x[1]%l,(x[0]+t*x[1])%l); pw[k]=x
    x=(1,0)
    for k in range(1,K+1): x=((x[1]+t*x[0])%l,-x[0]%l); pw[-k]=x   # u^-1 = t-u : (a+bu)(t-u)
    return (sum(v*pw[k][0] for k,v in d.items())%l,sum(v*pw[k][1] for k,v in d.items())%l)
def certify(a):
    m,w=a; E=Eof(w); M=Mq(E); f=F(E); c=tpoly(f)
    for den in (1,2,3,4,5,7,8,11,16,31,64):   # exact rational t in (-2,2) with F<0
        for num in range(-2*den+1,2*den):
            # exact: use integers  den^n * value
            a0,b0=2,num; s=c[0]; n=len(c)-1; D=1; S=c[0]; 
            for k in range(1,n+1):
                S=S*den+c[k]*b0; a0,b0=b0,num*b0-a0*den*den
            if S<0: return ('reel',num,den)
    for l in PR:
        if l==2:
            cand=[1] # u^2+u+1 irreducible
        else:
            cand=[t for t in range(l) if pow((t*t-4)%l,(l-1)//2,l)==l-1]
        for t in cand:
            if val(c,t,l)==0 and any(ev2(M[i][j],t,l)!=(0,0) for i in (0,1) for j in (0,1)): return ('fini',l,t)
    return None
if __name__=='__main__':
    J=[]
    ger={(m,w) for m,w,_ in G}
    for m in range(1,27):
        for k in classes(m): J.append((m,k[2],'V' if (m,k[2]) in ger else 'S'))
    o=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/pred_27.pkl'),'rb')); J+=[(m,w,'V' if r=='OUI' else 'S') for m,w,r in o]
    with Pool(2) as p: R=p.map(certify,[(m,w) for m,w,_ in J],chunksize=8)
    C=Counter((s,r[0] if r else None) for (m,w,s),r in zip(J,R)); print(len(J),C)
    print('l max',max(r[1] for r in R if r and r[0]=='fini'),'den',Counter(r[2] for r in R if r and r[0]=='reel'))
    print('sans certificat',[(m,w) for (m,w,s),r in zip(J,R) if s=='S' and not r][:40])
    print('viables avec certificat (doit etre vide)',[(m,w,r) for (m,w,s),r in zip(J,R) if s=='V' and r])
    print('les 21',[(m,w,R[[x[:2] for x in J].index((m,w))]) for m,w,_ in Bd])
    pickle.dump([(m,w,s,r) for (m,w,s),r in zip(J,R)],open(_os.path.join(RES,'10-first-seeds/data/cert.pkl'),'wb'))
