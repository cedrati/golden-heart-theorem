import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
from cypari import pari
pari.allocatemem(2*10**9)
import sys,time
def toq(d,s): return {(k+s)//2:v for k,v in d.items()}
def lp(d):
    if not d: return pari(0)
    lo=min(d); return pari('q')**lo*pari('Pol')(pari([d.get(k,0) for k in range(max(d),lo-1,-1)]),'q')
def classes_of(m,w):
    E=Eof(w); M=Mq(E); N=[[toq(M[0][0],0),toq(M[0][1],1)],[toq(M[1][0],-1),toq(M[1][1],0)]]
    out=[]
    for x in halves(info(m,E)):
        lx=x[::-1]
        if any(v for i,v in enumerate(lx) if i%2): continue
        y=lx[::2]
        if y[-1]<0: y=[-t for t in y]
        P=pari('Pol')(pari(y[::-1]),'q')
        if not int(pari.polisirreducible(P)) or pari.poldegree(P)<1: out.append(('red',)); continue
        t=time.time(); bnf=pari.bnfinit(P,1); nf=pari('b->b.nf')(bnf)
        A=pari.matrix(2,2,[pari.Mod(lp(N[i][j]),P) for i in (0,1) for j in (0,1)])
        K=pari.matker(A)
        if int(pari.matsize(K)[1])!=1: out.append(('rang',)); continue
        a,b=pari.lift(K[0,0]),pari.lift(K[1,0])
        I=pari.idealadd(nf,pari.idealhnf(nf,a),pari.idealhnf(nf,b))
        c=pari.bnfisprincipal(bnf,I,0)
        out.append((int(pari.poldegree(P)),str(pari('b->b.cyc')(bnf)),str(c),round(time.time()-t)))
    return out
if __name__=='__main__':
    L=[l.rstrip('\n').split('\t') for l in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not l.startswith('#')][1:]
    sel=[(int(m),tuple(map(int,w.split())),s) for m,w,s,_ in L if s in ('OPEN','GIVES')]
    sel=[x for x in sel if x[2]=='OPEN']+[x for x in sel if x[0]==28 and x[2]=='GIVES']+[x for x in sel if x[2]=='GIVES' and x[0]!=28]
    for m,w,s in sel:
        try: r=classes_of(m,w)
        except Exception as e: r=['err '+str(e)[:60]]
        print(s,m,w,r,flush=True)
