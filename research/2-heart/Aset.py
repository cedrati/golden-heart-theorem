# ensemble A_p : x=e/N mod 1 (1/x = fraction du flanc droit) tel que Lambda(u*taub_p)[x]_q = [x+(p-2)/p]_q ; comparaison aux orbites
import sys
from math import gcd
from classes import P,EN
def cusp(e,N,E):
    """rho(g)e1 (a unite pres) pour g(inf)=e/N"""
    u,ui,d,di=E; cf=[];a,b=e,N
    while b: q=a//b; cf.append(q); a,b=b,a-q*b
    A,B=1,0   # vecteur de l'infini
    # e/N = U^{c0} L^{c1} U^{c2}...  appliques a e1 (si dernier indice pair -> e1) ou e2
    v=(1,0) if (len(cf)-1)%2==0 else (0,1)
    if (len(cf)-1)%2==0: # finit par U^{c}: U^c e1=e1 unite ; il faut donc arriver a e2 : c0+1/(..+1/ck): U^{ck} e2
        v=(0,1)
    else: v=(1,0)
    for i in range(len(cf)-1,-1,-1):
        c=cf[i]; x=pow(u,c%(P-1),P);y=pow(ui,c%(P-1),P);q=(x-y)*di%P
        v=((x*v[0]+q*v[1])%P,y*v[1]%P) if i%2==0 else (x*v[0]%P,(q*v[0]+y*v[1])%P)
    return v
def Lam(p,E,v):
    u,ui,d,di=E; N6=(1+d*d)%P; X=pow(u,p,P);Y=pow(ui,p,P)
    t=(N6*X-Y)*di%P; tb=(X-N6*Y)*di%P
    x=pow(u,p-2,P);y=pow(ui,p-2,P)
    return ((u*tb*v[0]+(x-y)*di*v[1])%P,ui*t*v[1]%P)
def inA(e,N,p):
    n,dn=e*p+(p-2)*N,p*N; g=gcd(n,dn); n//=g;dn//=g
    if dn!=N: return False      # PROUVE : m=p => denominateurs egaux
    for E in EN:
        w=Lam(p,E,cusp(e,N,E)); z=cusp(n,dn,E)
        if (w[0]*z[1]-w[1]*z[0])%P: return False
    return True
def Aset(p,B):
    return {(e,N) for N in range(p,B+1,p) for e in range(1,N) if gcd(e,N)==1 and inA(e,N,p)}
def orbit(gens,seeds,B,slack=6):
    S=set(); st=[]
    def nrm(e,N):
        if N<0:e,N=-e,-N
        return (e%N,N) if N else (1,0)
    for s in seeds: s=nrm(*s); S.add(s); st.append(s)
    while st:
        e,N=st.pop()
        # translations k a gauche: les generateurs g T^k
        for a,b,c,d in gens:
            if N==0: r=[0]
            else:
                x0=-d*N/c if c else 0
                k0=round((x0-e)/N); sl=B//(abs(c)*N)+2; r=range(k0-sl,k0+sl+1)
            for k in r:
                E_=e+k*N; q=nrm(a*E_+b*N,c*E_+d*N)
                if q[1]<=B and q not in S: S.add(q); st.append(q)
    return S
def par(e,N,k=1): return (1-k*e*N,k*e*e,-k*N*N,1+k*e*N)
if __name__=='__main__':
    B=int(sys.argv[1])
    for p in range(3,10):
        A=Aset(p,B); O=orbit([par(1,p),par(1,p,-1)],[(1,0),(1,p)],B); O={x for x in O if x[1]}
        print('p',p,'|A_p|(N<=%d)'%B,len(A),'orbite <T,T_1/p>',len(O),'incluse',O<=A,'reste',sorted(A-O,key=lambda t:t[1])[:14],flush=True)
