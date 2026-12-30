# first-order rep over Z[x]/x^2: matrices as (M0, M1) integer 2x2
import random, math
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def ad(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def mul1(P,Q): return (mm(P[0],Q[0]), ad(mm(P[0],Q[1]),mm(P[1],Q[0])))
T=([[1,1],[0,1]],[[1,0],[0,-1]]); Ti=([[1,-1],[0,1]],[[-1,0],[0,1]])
S=([[0,-1],[1,0]],[[0,0],[0,0]]); Si=([[0,1],[-1,0]],[[0,0],[0,0]])
def word(a,c):
    # find g with g e1 = (a,c) via Euclid, return product (as first-order rep) 
    # reduce (a,c) to (1,0) by applying T^k and S on left; track inverse
    ops=[]  # left mult ops applied to vector
    v=[a,c]
    acc=([[1,0],[0,1]],[[0,0],[0,0]])  # rep of product of ops
    while v[1]!=0:
        q=v[0]//v[1]
        # apply T^{-q}: (a,c)->(a-qc,c)
        for _ in range(abs(q)):
            acc=mul1(Ti if q>0 else T, acc)
        v=[v[0]-q*v[1],v[1]]
        # apply S^{-1}: (a,c)->(c,-a)
        acc=mul1(Si,acc); v=[v[1],-v[0]]
    # now v=(±1,0)
    if v[0]==-1:
        acc=mul1(S,mul1(S,acc)); v=[1,0]
    return acc  # acc * (a,c) = e1 ; so g = acc^{-1}
def inv1(P):
    A,B=P; Ai=[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
    return (Ai, [[-x for x in r] for r in mm(mm(Ai,B),Ai)])
def Lam(a,c):
    g=inv1(word(a,c))
    f=[g[0][0][0],g[0][1][0]]; w=[g[1][0][0],g[1][1][0]]
    assert f==[a,c],(f,a,c)
    return f[0]*w[1]-f[1]*w[0]
if __name__=="__main__":
    import collections
    D=collections.defaultdict(set)
    for _ in range(20000):
        c=random.randint(1,3000); a=random.randint(-3000,3000)
        if math.gcd(a,c)!=1: continue
        D[(a%49,c%49)].add(Lam(a,c)%7)
    print(len(D), sum(len(s)>1 for s in D.values()))
    D7=collections.defaultdict(set)
    for k,s in D.items(): D7[(k[0]%7,k[1]%7)]|=s
    print(sum(len(s)>1 for s in D7.values()))
    for a,c in [(1,1),(2,1),(1,2),(3,2),(5,3),(1,7),(7,1),(8,1)]: print(a,c,Lam(a,c))
