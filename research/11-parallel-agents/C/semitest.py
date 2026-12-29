import sys,pickle,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from semi2 import fixed,cfx,semis_of
from fractions import Fraction as Fr
def test(w,depth=60,verbose=False):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mof(E)
    A=(E[0]-1,E[1],E[2],E[3]-1); adj=(A[3],-A[1],-A[2],A[0])
    xs=fixed(E); cands=set()
    for x in xs:
        for s in semis_of(cfx(x,depth)):
            p,r=s.numerator,s.denominator
            # as c'
            a,b=adj[0]*p+adj[1]*r, adj[2]*p+adj[3]*r
            if a%m==0 and b%m==0:
                a//=m;b//=m; g=gcd(a,b); 
                if g==1:
                    if b<0 or (b==0 and a<0): a,b=-a,-b
                    cands.add((a,b))
            # as c
            cands.add((p,r))
    n=0; zeros=[]; maxN=0
    for e,N in cands:
        if N<=0: continue
        cp=cprime(E,m,e,N)
        if cp is None: continue
        n+=1; maxN=max(maxN,N)
        D,_=Dc(E,m,M,e,N)
        if D.iszero(): zeros.append((e,N))
    return n,maxN,zeros
if __name__=='__main__':
    F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
    if sys.argv[1]=='fert':
        ok=0
        for m,w,E,c,cp in F:
            n,mx,z=test(w,int(sys.argv[2]))
            ok+=bool(z)
        print('fertiles avec un zero parmi les semi-convergents:',ok,'/',len(F))
    else:
        for w in [(1,9,11,2,2),(9,11,2,2,1),(11,2,2,1,9),(2,2,1,9,11),(2,1,9,11,2),(1,2,2,11,9),(2,2,11,9,1),(2,11,9,1,2),(11,9,1,2,2),(9,1,2,2,11)]:
            n,mx,z=test(w,int(sys.argv[2])); print(w,'candidats admissibles',n,'denominateur max %.2e'%mx,'zeros',z,flush=True)
