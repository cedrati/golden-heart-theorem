import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
import numpy as np, math
from fractions import Fraction as Fr
def ev(d,u): return sum(v*u**k for k,v in d.items())
def slopes(u,D=40):
    # slope of v_c = rho(g)e1 for c=p/r ; v_c computed by Euclid word
    out=[]
    for r in range(0,D+1):
        for p in range(-3*D,3*D+1):
            if math.gcd(p,r)!=1: continue
            if r==0 and p!=1: continue
            # g with g.inf = p/r
            if r==0: g=(1,0,0,1)
            elif r==1: g=(p,-1,1,0)
            else: y=pow(p%r,-1,r); g=(p,(p*y-1)//r,r,y)
            R=Q.rho(g); a,b=ev(R[0][0],u),ev(R[1][0],u)
            out.append(math.atan2(b,a)%math.pi)   # angle of the line
    return np.array(out)
def test(m,w):
    E=Eof(w); M=Mq(E); res=[]
    for x in halves(info(m,E)):
        lx=x[::-1]
        if any(v for i,v in enumerate(lx) if i%2): continue
        y=lx[::2]; qs=np.roots(y[::-1])
        for q0 in qs:
            if abs(q0.imag)>1e-9 or q0.real<=0: continue
            for u in (math.sqrt(q0.real),-math.sqrt(q0.real)):
                A=np.array([[ev(M[i][j],u) for j in (0,1)] for i in (0,1)])
                # kernel
                k=np.array([-A[0][1],A[0][0]]) if abs(A[0][0])+abs(A[0][1])>abs(A[1][0])+abs(A[1][1]) else np.array([-A[1][1],A[1][0]])
                ang=math.atan2(k[1],k[0])%math.pi
                S=np.sort(slopes(u)); gaps=np.diff(np.concatenate([S,[S[0]+math.pi]]))
                i=np.argmax(gaps); lo,hi=S[i],S[i]+gaps[i]
                inside_gap=(lo<ang<hi) or (lo<ang+math.pi<hi)
                res.append((round(q0.real,4),round(u,3),'HORS ARC' if inside_gap else 'dans arc',round(gaps[i],3)))
    return res
if __name__=='__main__':
    L=[l.rstrip('\n').split('\t') for l in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not l.startswith('#')][1:]
    sel=[(int(m),tuple(map(int,w.split())),s) for m,w,s,_ in L if s in ('OPEN','GIVES')]
    sel=[x for x in sel if x[2]=='OPEN']+[x for x in sel if x[0]==28 and x[2]=='GIVES']+[x for x in sel if x[2]=='GIVES' and x[0]!=28][:30]
    for m,w,s in sel: print(s,m,w,test(m,w),flush=True)
