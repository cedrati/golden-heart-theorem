# Regle conjecturee : bords de numerateur N=pM, r = M +- e, l1 = r + (p-2)M, ou M/e est un point de l'orbite de l'infini
# sous <T^p, S> (fraction continue signee a coefficients multiples de p). Verification pour tous les r<N.
exec(open('flank.py').read().split("for p,NM in")[0])
import sys
def inorb(M,e,p):
    # descente : M/e -> e/(M - k p e), k entier le plus proche ; gagne si on arrive a 1/0
    M,e=abs(M),abs(e)
    while e:
        if M<e: M,e=e,M; continue
        k=round(M/(p*e)); r=abs(M-k*p*e)
        if r>=M or (k==0): return False
        M=r
        M,e=e,M
        if M<e: M,e=e,M
    return M==1
def flanks(N,l1):   # suites c avec matrice (N,l1;..)
    c=cf(N,l1)[::-1]; o=[c]
    if c[0]>1: o.append([1,c[0]-1]+c[1:])
    return o
def exact(p,N,r):
    l1=r+N*(p-2)//p
    if not 0<l1<N or gcd(l1,N)>1: return None
    L=flanks(N,l1)[0]; R=cf(N,r); ML,MR=mat(L),mat(R); assert (ML[0],ML[1],MR[0],MR[2])==(N,l1,N,r)
    for x in (1,2,5):
        X=mul(mul(ML,mat([x+p-1,1,x])),MR);Y=mul(mul(ML,mat([x,x+p+1])),MR)
        s=X[0]
        if s!=Y[0]: return None
        a,b=X[2]%s,Y[2]%s
        if not(eq(a,b,s) or eq(s-a,s-b,s)): return False
    return True
for p,NM in ((3,460),(4,520),(5,650),(6,650),(7,700)):
    t=[0,0,0,0]; bad=[]
    for N in range(p,NM,p):
        for r in range(1,N):
            if gcd(r,N)>1: continue
            z=exact(p,N,r)
            if z is None: continue
            pr=inorb(N//p,r-N//p,p); t[2*z+pr]+=1
            if z!=pr: bad.append((N,r,z,pr))
    print('p',p,'N<',NM,'| non/non',t[0],'predit mais faux',t[1],'exact non predit',t[2],'exact et predit',t[3],bad[:8],flush=True)
