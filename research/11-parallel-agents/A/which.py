exec(open('/tmp/agents/A/base.py').read())
import sys
def gmat(e,N):
    if N==0: return (e,0,0,e)
    if N==1: return (e,-1,1,0)
    y=pow(e%N,-1,N); return (e,(e*y-1)//N,N,y)
def wvec(e,N):
    R=Q.rho(gmat(e,N)); v0,v1=dict(R[0][0]),dict(R[1][0])
    # w=(u v0, v1) ; check parity and return q-polys times u^k
    a={k+1:c for k,c in v0.items() if c}; b={k:c for k,c in v1.items() if c}
    par={k%2 for k in list(a)+list(b)}
    assert len(par)==1, par
    s=par.pop(); return lp(toq(a,-s)),lp(toq(b,-s)),s
def which(m,w,NM=60):
    E,N,hs=setup(m,w)
    c,_=cusp_search(E,m,NM)
    if c is None: return None
    a,b,s=wvec(*c)
    Nw=[N[0][0]*a+N[0][1]*b, N[1][0]*a+N[1][1]*b]
    r=[]
    for h in hs:
        r.append(all(pari.numerator(t)%h==0 for t in Nw) if True else None)
    return c,r
if __name__=='__main__':
    m=int(sys.argv[1])
    for w in sys.argv[2:]: print(w,which(m,tuple(map(int,w.split(','))),200),flush=True)
