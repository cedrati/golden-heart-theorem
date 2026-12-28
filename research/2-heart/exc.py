# defauts non toriques : ensemble A_lambda, orbites
from Aset import P,EN,cusp,orbit
from math import gcd
def lamv(co,u,sh): return sum(c*pow(u,(k-sh)%(P-1),P) for k,c in co.items())%P
LM={'m3[9]':({10:1,4:1,0:1},5,3),'m4[1,1,7]':({10:1,6:1,2:1,0:1},5,4),'m6[3,3,3]':({10:1,8:1,6:1,4:2,0:1},5,6),'tor3':({6:1,4:1,0:1},3,3)}
def run(name,B):
    co,sh,m=LM[name]; k=sum(c*(e-sh) for e,c in co.items())   # (l-lbar)/delta en u=1 = lambda'(1)
    A={}
    par=[]
    for E in EN:
        u,ui,d,di=E; l=lamv(co,u,sh); lb=lamv(co,ui,sh); par.append((l,(l-lb)*di%P,lb))
    for N in range(1,B+1):
        for e in range(N):
            if gcd(e,N)>1: continue
            n,D=e*m+k*N,m*N; g=gcd(n,D)
            ok=True
            for E,(l,mu,lb) in zip(EN,par):
                v=cusp(e,N,E); z=cusp(n//g,D//g,E); w=((l*v[0]+mu*v[1])%P,lb*v[1]%P)
                if (w[0]*z[1]-w[1]*z[0])%P: ok=False;break
            if ok: A[(e,N)]=D//g
    return k,A
def para(e,N,k=1): return (1-k*e*N,k*e*e,-k*N*N,1+k*e*N)
for n in LM:
    k,A=run(n,900); S=set(A); print(n,'lambda\'(1)=',k,'|A|',len(A),'plus petits',sorted(A.items(),key=lambda t:t[0][1])[:12])
    gens=[];ext=[];O=set()
    while S-O and len(ext)<8:
        x=min(S-O,key=lambda t:(t[1],t[0])); ext.append(x); gens+=[para(*x),para(*x,-1)]
        O={y for y in orbit(gens,[(1,0)]+ext,900) if y[1]}
    print('    generateurs paraboliques',ext,'reste',len(S-O),'orbite incluse',O<=S)
