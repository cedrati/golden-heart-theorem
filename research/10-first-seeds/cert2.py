import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/cert.py')).read().split("\nif __name__")[0])
def toq(d,s): return {(k+s)//2:v for k,v in d.items()}
def ev2k(d,K): # generic: K=(pow table fn)
    pass
def certq(a):
    m,w=a; E=Eof(w); M=Mq(E); f=toq(F(E),0); c=tpoly(f); N=[toq(M[0][0],0),toq(M[0][1],1),toq(M[1][0],-1),toq(M[1][1],0)]
    for l in PR[:300]:
        cand=[1] if l==2 else [t for t in range(l) if pow((t*t-4)%l,(l-1)//2,l)==l-1]
        for t in cand:
            if val(c,t,l)==0 and any(ev2(n,t,l)!=(0,0) for n in N): return ('q',l,t)
    return None
if __name__=='__main__':
    D=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/cert.pkl'),'rb')); rest=[(m,w) for m,w,s,r in D if s=='S' and not r]; V=[(m,w) for m,w,s,r in D if s=='V']
    with Pool(2) as p: R=p.map(certq,rest,chunksize=1); RV=p.map(certq,V,chunksize=2)
    for z,r in zip(rest,R): print(*z,r)
    print('viables rejetes',[(z,r) for z,r in zip(V,RV) if r], Counter(bool(r) for r in R))
