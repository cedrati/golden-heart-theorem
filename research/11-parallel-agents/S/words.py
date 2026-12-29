import itertools,sys
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def inv(A): return (A[3],-A[1],-A[2],A[0])
def canon(A):
    return A if (A[2]>0 or (A[2]==0 and A[3]>0)) else tuple(-x for x in A)
def explore(gens,L,Bmax=None):
    G=[];
    for g in gens: G+= [g,inv(g)]
    seen={canon((1,0,0,1)):()}; fr=[((1,0,0,1),())]
    par=[]
    for l in range(L):
        nf=[]
        for A,w in fr:
            for j,g in enumerate(G):
                if w and (w[-1]^1)==j: continue
                B=mul(A,g); cb=canon(B)
                if cb in seen:
                    if seen[cb]!=w+(j,): pass
                    continue
                seen[cb]=w+(j,); nf.append((B,w+(j,)))
                if abs(B[0]+B[3])<=2: par.append((B,w+(j,)))
        fr=nf
    return seen,par
if __name__=='__main__':
    gens=[tuple(map(int,s.split(','))) for s in sys.argv[2:]]
    seen,par=explore(gens,int(sys.argv[1]))
    print('elements',len(seen),'parabolic/elliptic',par[:5])
    # small elements
    sm=sorted([ (max(map(abs,A)),A,w) for A,w in seen.items() if max(map(abs,A))<=3000],key=lambda t:t[0])
    print('elements with entries<=3000:',[(A,w) for _,A,w in sm])
