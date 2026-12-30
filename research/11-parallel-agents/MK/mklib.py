"""MK : realisation de (tr X, tr G, tr XG) dans une classe donnee ; outils PARI."""
import os,sys,math
from fractions import Fraction as Fr
HERE=os.path.dirname(os.path.abspath(__file__))
for d in ('PU','S2','W2'): sys.path.insert(0,os.path.join(HERE,'..',d))
from pulib import mul,det,inv,Mw,cf,EnY,pairX,d2 as d2nY,m
import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
DD=153665; x0=-784            # disc O_K ; tr X
bnf=pari.bnfinit('w^2-%d'%DD,1)
def tr(A): return A[0]+A[3]
def kappa(x,y,z): return -x*x+y*y-z*z+x*y*z-2       # tr[X,G] pour det X=-1, det G=1
def gram(x,y,z): return (kappa(x,y,z)-2)//4
def ideal_of_X(X):
    """X=(a b;c d), xi = x/2 + w (w=sqrt D) ; vecteur ligne (c, xi-a) : a = Z c + Z (xi - a)"""
    a,b,c,d=X; x=a+d; assert x%2==0
    e1=pari('(%d)'%c); e2=pari('(%d) + w - (%d)'%(x//2,a))
    M=pari.matconcat([pari.nfalgtobasis(bnf,e1),pari.nfalgtobasis(bnf,e2)])
    return pari.idealhnf(bnf,M)
def cls(I): return tuple(int(v) for v in pari.bnfisprincipal(bnf,I,0))
CYC=tuple(int(v) for v in bnf.bnf_get_cyc())
# ---------- arithmetique de K = Q(w), w^2 = D : element (p,q) = p + q w ----------
def kmul(u,v): return (u[0]*v[0]+DD*u[1]*v[1], u[0]*v[1]+u[1]*v[0])
def kconj(u): return (u[0],-u[1])
def knorm(u): return u[0]*u[0]-DD*u[1]*u[1]
def kinv(u): n=Fr(knorm(u)); return (u[0]/n,-u[1]/n)
EPS=(-392,1)                      # unite fondamentale (norme -1), = xi
def basis_of_X(X):
    a,b,c,d=X; return [(Fr(c),Fr(0)),(Fr(x0//2-a),Fr(1))]
def coords(v,B):
    """v = s B0 + t B1 (rationnels)"""
    (a0,a1),(b0,b1)=B; dt=a0*b1-a1*b0
    return ((v[0]*b1-v[1]*b0)/dt, (a0*v[1]-a1*v[0])/dt)
def matphi(alpha,beta,B):
    """matrice de phi(v)=alpha v + beta conj(v) dans la base ligne B : phi(B_j)=sum_i B_i G_ij"""
    cols=[coords((kmul(alpha,Bj)[0]+kmul(beta,kconj(Bj))[0], kmul(alpha,Bj)[1]+kmul(beta,kconj(Bj))[1]),B) for Bj in B]
    return (cols[0][0],cols[1][0],cols[0][1],cols[1][1])
def alpha_of(y,z): return (Fr(y,2), Fr(2*z-x0*y,4*DD))
def isint(M): return all(Fr(v).denominator==1 for v in M)
def ideals_of_norm(N):
    """toutes les ideaux entiers de norme N (liste de HNF PARI)"""
    out=[pari.idealhnf(bnf,1)]
    for p,e in pari.factor(N).mattranspose():
        p=int(p); e=int(e)
        P=pari.idealprimedec(bnf,p)
        loc=[]
        if len(P)==2:
            for i in range(e+1): loc.append(pari.idealmul(bnf,pari.idealpow(bnf,P[0],i),pari.idealpow(bnf,P[1],e-i)))
        else:
            f=int(P[0][3]); 
            if e%f: return []
            loc.append(pari.idealpow(bnf,P[0],e//f))
        out=[pari.idealmul(bnf,I,J) for I in out for J in loc]
    return out
def nf2k(v):
    v=pari.nfbasistoalg(bnf,v).lift()   # polynome en w
    return (Fr(str(pari.polcoef(v,0))),Fr(str(pari.polcoef(v,1))))
def realise(X,y,z,pump=False,allsol=False):
    """existe-t-il G entiere, det 1, tr G=y, tr XG=z (et, si pump, G stabilise (X-I)Z^2) ?
       renvoie la liste des G trouves (un par ideal c et signe)"""
    x=tr(X); assert x==x0 and det(X)==-1
    g=gram(x,y,z)
    if g==0: return None
    B=basis_of_X(X); al=alpha_of(y,z)
    A=ideal_of_X(X); Ab=pari.idealinv(bnf,pari.nfgaloisapply(bnf,pari('-w'),A))  # conj(a)^-1
    bI=pari.idealmul(bnf,A,Ab)                                                  # b = a / conj(a)
    sols=[]
    for C in ideals_of_norm(abs(g)):
        r=pari.bnfisprincipal(bnf,pari.idealmul(bnf,bI,C),1)
        if any(int(v) for v in r[0]): continue
        gam=nf2k(r[1])
        if knorm(gam)!=-g: gam=kmul(gam,EPS)
        assert knorm(gam)==-g
        for sg in (1,-1):
            gm=(sg*gam[0],sg*gam[1]); beta=kmul(gm,(Fr(0),Fr(1,DD)))   # gamma / w
            G=matphi(al,beta,B)
            if isint(G):
                G=tuple(int(v) for v in G)
                assert det(G)==1 and tr(G)==y and tr(mul(X,G))==z
                if pump:
                    XI=(X[0]-1,X[1],X[2],X[3]-1); dXI=det(XI)
                    adj=(XI[3],-XI[1],-XI[2],XI[0])
                    P=mul(mul(adj,G),XI)
                    if any(v%dXI for v in P): continue
                sols.append(G)
                if not allsol: return sols
    return sols
def X_of_ideal(I):
    """matrice entiere de la multiplication par xi = -392 + w sur une Z-base (u1,u2) de I (convention ligne)"""
    H=pari.idealhnf(bnf,I); Bz=[nf2k(H[j]) for j in range(2)]   # colonnes = elements de I
    M=matphi(EPS,(Fr(0),Fr(0)),Bz); assert isint(M)
    return tuple(int(v) for v in M)
GEN=[g for g in bnf.bnf_get_gen()]
def ideal_in_class(c):
    I=pari.idealhnf(bnf,1)
    for gi,ci in zip(GEN,c): I=pari.idealmul(bnf,I,pari.idealpow(bnf,gi,ci))
    return pari.idealred(bnf,I) if False else I
def classcond(X,y,z):
    """condition de classe seule : existe c entier, N c = |g|, b c principal"""
    g=gram(x0,y,z); A=ideal_of_X(X); Ab=pari.idealinv(bnf,pari.nfgaloisapply(bnf,pari('-w'),A)); bI=pari.idealmul(bnf,A,Ab)
    return any(not any(int(v) for v in pari.bnfisprincipal(bnf,pari.idealmul(bnf,bI,C),0)) for C in ideals_of_norm(abs(g)))
