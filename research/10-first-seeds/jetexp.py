import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
"""export the data of jet.test to a text file for jet.c"""
exec(open(_os.path.join(RES,'10-first-seeds/jet.py')).read().split("\nif __name__")[0])
import sys
def export(w,m,N,k,fn):
    E=Eof(w); A,P,ev=setup(N,k); reps,gens,conj=gammaR(E,m); cache={}
    def R(g):
        if g not in cache: cache[g]=mat(A,ev,Q.rho(g))
        return cache[g]
    H=[(R(g),R(conj(g))) for g in gens]
    Rm=(E[0]-1,E[1],E[2],E[3]-1); e1=(A.c(1),A.c(0)); starts=set()
    for r in reps:
        p=Rm[0]*r[0]+Rm[1]*r[2]; q=Rm[2]*r[0]+Rm[3]*r[2]; g_=gcd(p,q); p//=g_; q//=g_
        if q<0: p,q=-p,-q
        kk=(p,0,0,p) if q==0 else (p,-1,1,0) if q==1 else (lambda y:(p,(p*y-1)//q,q,y))(pow(p%q,-1,q))
        starts.add((mv(A,R(r),e1),mv(A,R(kk),e1)))
    Mm=mat(A,ev,Mq(E)); xs=set()
    for x in halves(info(m,E)):
        lx=x[::-1]
        for sh in range(-len(lx),len(lx)+1): xs.add(ev({i+sh:v for i,v in enumerate(lx) if v}))
    xs|={A.neg(z) for z in xs}
    el=lambda z:' '.join(map(str,z))
    with open(fn,'w') as f:
        f.write('%d %d\n'%(N,k))
        f.write('%d\n'%len(H))
        for X,Y in H: f.write(' '.join(el(X[i][j]) for i in (0,1) for j in (0,1))+' '+' '.join(el(Y[i][j]) for i in (0,1) for j in (0,1))+'\n')
        f.write('%d\n'%len(starts))
        for a,b in starts: f.write(' '.join(el(z) for z in a+b)+'\n')
        f.write(' '.join(el(Mm[i][j]) for i in (0,1) for j in (0,1))+'\n')
        f.write('%d\n'%len(xs))
        for z in xs: f.write(el(z)+'\n')
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split(','))); export(w,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
