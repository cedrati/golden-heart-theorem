import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import pickle,sys,itertools
exec(open(_os.path.join(RES,'10-first-seeds/adn.py')).read().split("if __name__")[0])
G,Bd=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/halves.pkl'),'rb'))
def Eof(w):
    E=(1,0,0,1)
    for q in w: E=im(E,(q,1,1,0))
    return tuple(-t for t in E)
def Mq(E):
    M=Q.mm(Q.rho(im(E,W)),Q.K0); M=[[dict(M[i][j]) for j in (0,1)] for i in (0,1)]
    for i in (0,1): M[i][i]=Q.pa(M[i][i],{0:1},-1)
    return M
def pure(M):
    return all(k%2==(i+j)%2 for i in (0,1) for j in (0,1) for k in M[i][j])
def halves(I):
    # all x as coefficient tuples (constant term nonzero), up to unit/sign
    L=[]
    ch=[[(co,e,a) for a in range(e+1)] for co,e,_ in I['pairs']]
    base=[1]
    def pmul(a,b):
        r=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]+=x*y
        return r
    for co,e,_ in I['selfm']:
        for _ in range(e//2): base=pmul(base,co)
    for c in itertools.product(*ch):
        x=base
        for co,e,a in c:
            for _ in range(a): x=pmul(x,co)
            for _ in range(e-a): x=pmul(x,co[::-1])
        L.append(tuple(x))
    return L
if __name__=='__main__':
    c=Counter()
    for nm,S in (('germe',G),('21',Bd)):
        for m,w,I in S:
            p=pure(Mq(Eof(w))); c[nm,p]+=1
            if not p: print('parite mauvaise',nm,m,w)
    print(c)
