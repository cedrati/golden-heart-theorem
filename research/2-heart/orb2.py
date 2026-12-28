import sys
from Aset import *
def mm(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
iv=lambda M:(M[3],-M[1],-M[2],M[0])
B=int(sys.argv[1])
for p in range(3,13):
    A=Aset(p,B)
    for BB in (B,):
        O={x for x in orbit([par(1,p),par(1,p,-1)],[(1,0),(1,p)],BB) if 0<x[1]<=B}
        rest=sorted(A-O,key=lambda t:t[1])
        if not rest: break
    E=(1-p-p*p,2-p*p,p,p-1); Z=mm(E,E)
    O2={x for x in orbit([par(1,p),par(1,p,-1),Z,iv(Z)],[(1,0),(1,p)],BB) if 0<x[1]<=B}
    # generateurs supplementaires : paraboliques en les plus petits points restants
    gens=[par(1,p),par(1,p,-1)];ext=[];O3=O
    while A-O3:
        e,N=min(A-O3,key=lambda t:t[1]); ext.append((e,N)); gens+=[par(e,N),par(e,N,-1)]
        O3={x for x in orbit(gens,[(1,0),(1,p)]+ext,BB) if 0<x[1]<=B}
        if len(ext)>3: break
    print('p',p,'A',len(A),'orbite',len(O),'avec zeta',len(O2),'inclus',O2<=A,'points a ajouter',ext,'zeta',Z,flush=True)
