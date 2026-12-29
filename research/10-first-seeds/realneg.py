import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/real.py')).read().split("\nif __name__")[0])
import cmath
def norm(z,u):
    for k in (0,1,-1):
        w=z/u**k
        if abs(w.imag)<1e-7*max(1,abs(w)): return w.real
    return None
def vals(u,D):
    out=[]
    for r in range(0,D+1):
        for p in range(-4*D,4*D+1):
            if math.gcd(p,r)!=1 or (r==0 and p!=1): continue
            g=(1,0,0,1) if r==0 else (p,-1,1,0) if r==1 else (lambda y:(p,(p*y-1)//r,r,y))(pow(p%r,-1,r))
            R=Q.rho(g); a,b=ev(R[0][0],u),ev(R[1][0],u)
            if abs(b)<1e-12: out.append(math.inf); continue
            v=norm(a/b,u); out.append(v if v is not None else float('nan'))
    return np.array(out)
def test(m,w,D=30):
    E=Eof(w); M=Mq(E); res=[]
    for x in halves(info(m,E))[:1]:
        lx=x[::-1]
        if any(v for i,v in enumerate(lx) if i%2): continue
        y=lx[::2]; qs=np.roots(y[::-1])
        for q0 in qs:
            if abs(q0.imag)>1e-9 or q0.real>=0: continue
            u=1j*math.sqrt(-q0.real)
            A=np.array([[ev(M[i][j],u) for j in (0,1)] for i in (0,1)])
            k=(-A[0][1],A[0][0]) if abs(A[0][0])+abs(A[0][1])>abs(A[1][0])+abs(A[1][1]) else (-A[1][1],A[1][0])
            kap=norm(k[0]/k[1],u) if abs(k[1])>1e-12 else math.inf
            V=vals(u,D); V=V[np.isfinite(V)]
            res.append((round(q0.real,4),'kappa',None if kap is None else round(kap,4),'valeurs c dans',(round(V.min(),3),round(V.max(),3)),'dist min',round(float(np.min(np.abs(V-kap))),5) if kap not in (None,math.inf) else '-'))
    return res
if __name__=='__main__':
    L=[l.rstrip('\n').split('\t') for l in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not l.startswith('#')][1:]
    sel=[(int(m),tuple(map(int,w.split())),s) for m,w,s,_ in L if s in ('OPEN','GIVES')]
    sel=[x for x in sel if x[2]=='OPEN']+[x for x in sel if x[0]==28 and x[2]=='GIVES']+[x for x in sel if x[2]=='GIVES' and x[0]!=28][:20]
    for m,w,s in sel: print(s,m,w,test(m,w),flush=True)
