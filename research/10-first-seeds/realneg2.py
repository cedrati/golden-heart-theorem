import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/realneg.py')).read().split("\nif __name__")[0])
def cands(u,D):
    out=[]
    for r in range(0,D+1):
        for p in range(-4*D,4*D+1):
            if math.gcd(p,r)!=1 or (r==0 and p!=1): continue
            g=(1,0,0,1) if r==0 else (p,-1,1,0) if r==1 else (lambda y:(p,(p*y-1)//r,r,y))(pow(p%r,-1,r))
            R=Q.rho(g); a,b=ev(R[0][0],u),ev(R[1][0],u)
            if abs(b)<1e-300: continue
            v=norm(a/b,u)
            if v is not None: out.append((v,Fr(p,r)))
    return out
def best(m,w,D):
    E=Eof(w); M=Mq(E); res=[]
    for x in halves(info(m,E)):
        lx=x[::-1]; y=lx[::2]
        for q0 in np.roots(y[::-1]):
            if abs(q0.imag)>1e-9 or q0.real>=0: continue
            u=1j*math.sqrt(-q0.real)
            A=np.array([[ev(M[i][j],u) for j in (0,1)] for i in (0,1)])
            k=(-A[0][1],A[0][0]) if abs(A[0][0])+abs(A[0][1])>abs(A[1][0])+abs(A[1][1]) else (-A[1][1],A[1][0])
            if abs(k[1])<1e-14: continue
            kap=norm(k[0]/k[1],u)
            C=sorted(cands(u,D),key=lambda t:abs(t[0]-kap))
            res.append((round(q0.real,4),round(kap,6),[(str(c),'%.1e'%abs(v-kap)) for v,c in C[:3]]))
    return res
import sys
if __name__=='__main__':
    L=[l.rstrip('\n').split('\t') for l in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not l.startswith('#')][1:]
    G=[(int(m),tuple(map(int,w.split()))) for m,w,s,_ in L if s=='GIVES']
    if sys.argv[1]=='open':
        for w in ((1,9,11,2,2),): print(w,best(28,w,int(sys.argv[2])))
    else:
        hit=miss=none=0; bad=[]
        for m,w in G:
            r=best(m,w,25)
            if not r: none+=1; continue
            ok=any(float(z[1])<1e-8 for q,k,c in r for z in c[:1])
            hit+=ok; miss+=not ok
            if not ok: bad.append((m,w,r))
        print('GIVES: racine negative ou le sol est touche',hit,'pas touche',miss,'sans racine negative',none); print(bad[:6])
