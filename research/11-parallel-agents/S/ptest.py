from tw import *
import ast
idx=[l.rstrip('\n').split('\t') for l in open('idx.txt')]
def inG(E,m,p):
    a,b,c,d=E; Ai=(a-1,b,c,d-1); adj=(d-1,-b,-c,a-1)
    q=imul(imul(Ai,p),adj)
    if any(t%(m*m) for t in q): return None
    q=tuple(t//(m*m) for t in q)
    for r in reps:
        M=Mmat(r,E)
        if not prop(mm(M,r.rho(p)),mm(r.rho(q),M)): return False
    return q
# tilde check
r=reps[0]
for L in [(1,0,1,1),(1,0,-1,1),(1,1,0,1),(1,-1,0,1)]:
    print(L, prop(mm(r.rho(L),r.K0),mm(r.K0,r.rho((1,1,0,1)))))
for i in [108,109,110,111,112,113,114,115]:
    _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
    h=imul(E,W); hi=(h[3],-h[1],-h[2],h[0]); hi=tuple(-t for t in hi)  # det h = 1? check
    deth=h[0]*h[3]-h[1]*h[2]
    hinv=(h[3]*deth,-h[1]*deth,-h[2]*deth,h[0]*deth)
    res=[]
    for L in [(1,0,1,1),(1,0,-1,1)]:
        P=imul(imul(h,L),hinv); res.append((P,inG(E,m,P)))
    print(i,w,st,deth,res)
