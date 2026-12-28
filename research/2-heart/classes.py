# Enumeration de TOUTES les classes (det -1, trace m^2) = mots cycliques impairs, et test de la trace quantique torique
import sys
from functools import lru_cache
P=(1<<61)-1
pts=[123456789012345,987654321987654]
def env(u):
    ui=pow(u,P-2,P); d=(u-ui)%P; di=pow(d,P-2,P); return ui,d,di
EN=[(u,)+env(u) for u in pts]
def qtr(w,e):
    u,ui,d,di=e; M=(1,0,0,1)
    for i,c in enumerate(w):   # alternance U^c, L^c ; termine par K0 (longueur impaire)
        x=pow(u,c,P);y=pow(ui,c,P);q=(x-y)*di%P
        A,B,C,D=M
        M=(A*x%P,(A*q+B*y)%P,C*x%P,(C*q+D*y)%P) if i%2==0 else ((A*x+B*q)%P,B*y%P,(C*x+D*q)%P,D*y%P)
    A,B,C,D=M
    return ((A-D)*d+B+C)%P       # tr(M*K0), K0=(d,1;1,-d)
def tt(m,e):
    u,ui,d,di=e; N6=(1+d*d)%P; X=pow(u,m,P);Y=pow(ui,m,P)
    return (N6*X-Y)*di%P*((X-N6*Y)%P)%P*di%P
def words(t):
    """mots cycliques de longueur impaire, trace t (canoniques, avec puissances)"""
    out=set()
    # trace croissante en chaque lettre et avec ajout de lettres : DFS sur produits
    def rec(w,M):
        A,B,C,D=M
        if A+D>t and len(w)%2: return
        if len(w)%2 and A+D==t:
            out.add(min(w[i:]+w[:i] for i in range(len(w))))
        if min(A,1)*1>t: return
        c=w[0] if w else 1   # premiere lettre minimale
        while True:
            M2=(A*c+B,A,C*c+D,C)
            if M2[0]>t: break     # A<=trace
            rec(w+(c,),M2); c+=1
    rec((),(1,0,0,1)); return out
if __name__=='__main__':
    for m in range(1,int(sys.argv[1])+1):
        W=words(m*m); g=[w for w in W if all((qtr(w,e)-e[2]**2-tt(m,e))%P==0 for e in EN)]
        print('m',m,'classes trace m^2:',len(W),'toriques:',sorted(g),flush=True)
