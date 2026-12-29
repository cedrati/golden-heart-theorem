import sys,math,time; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
def adm_res(E,m):
    A=(E[0]-1,E[1],E[2],E[3]-1); res={}
    for Nr in range(m):
        res[Nr]=[er for er in range(m) if (A[0]*er+A[1]*Nr)%m==0 and (A[2]*er+A[3]*Nr)%m==0]
    return res
def scan(E,m,NM,EW,cb):
    M=Mj(E); res=adm_res(E,m)
    for N in range(1,NM+1):
        for er in res[N%m]:
            lo=-EW*N; e0=lo+((er-lo)%m)
            for e in range(e0,EW*N+1,m):
                if gcd(e,N)!=1: continue
                v,cp=d2(E,m,M,e,N)
                if cp is None: continue
                cb(e,N,cp,v)
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); EW=int(sys.argv[3]); E=Eof(w); m=math.isqrt(-E[0]-E[3])
    Z=[];cnt=[0,0,0]
    def cb(e,N,cp,v):
        cnt[0]+=1
        if v==0: Z.append((e,N,cf(e,N),cp))
        elif v>0: cnt[1]+=1
        else: cnt[2]+=1
    t=time.time(); scan(E,m,NM,EW,cb)
    print(w,m,'adm',cnt[0],'pos',cnt[1],'neg',cnt[2],'zeros',len(Z),Z[:20],'%.1fs'%(time.time()-t))
