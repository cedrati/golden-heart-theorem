import sys,math; sys.path.insert(0,'../C'); sys.path.insert(0,'../O')
from lib import Eof, Mof, Dc, cprime, cf
from fastd2 import D2
from common import canon, adm
def soils(w,H,verify=True):
    E=Eof(w); m=abs(E[0]-E[3]) if False else None
    # m = a-b : det(E-I)=m^2
    dEI=(E[0]-1)*(E[3]-1)-E[1]*E[2]; m=math.isqrt(abs(dEI)); assert m*m==abs(dEI)
    d=D2(E,m); M=Mof(E) if verify else None
    out=[]
    for N in range(1,H+1):
        for e in range(-H,H+1):
            if math.gcd(e,N)!=1: continue
            p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
            if p%m or q%m or math.gcd(p,q)!=m: continue
            if d(e,N)==0:
                ok=None
                if verify:
                    D,cp=Dc(E,m,M,e,N); ok=D.iszero()
                out.append((e,N,cprime(E,m,e,N),ok))
    return E,m,out
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split(','))); H=int(sys.argv[2])
    E,m,out=soils(w,H)
    print('w',w,'E',E,'m',m,'nsoils',len(out))
    for e,N,cp,ok in out:
        print(f"{e}/{N}  cf={cf(e,N)}  c'={cp[0]}/{cp[1]} cf'={cf(*cp)} D0={ok} canonE={canon(E,e,N)}")
