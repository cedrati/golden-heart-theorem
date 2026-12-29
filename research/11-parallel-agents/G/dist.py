import sys,math; sys.path.insert(0,'.')
from census import *
from strip import mul, inv
def stripset(E,K=3):
    verts,_,_=strip(E); S=set()
    P=(1,0,0,1); Ei=inv(E)
    pows=[(1,0,0,1)]
    A=(1,0,0,1); B=(1,0,0,1)
    for k in range(K): A=mul(A,E); B=mul(B,Ei); pows+= [A,B]
    for g in pows:
        for v in verts:
            a,b=g[0]*v[0]+g[1]*v[1], g[2]*v[0]+g[3]*v[1]
            if b<0 or (b==0 and a<0): a,b=-a,-b
            S.add((a,b))
    return S
def dist(x,S):
    if x in S: return 0
    for v in S:
        if abs(x[0]*v[1]-x[1]*v[0])==1: return 1
    return 2
def search(E,m,H):
    d=D2(E,m); out=[]
    for N in range(1,H+1):
        for e in range(-H,H+1):
            if math.gcd(e,N)!=1: continue
            p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
            if p%m or q%m or math.gcd(p,q)!=m: continue
            if d(e,N)==0: out.append((e,N))
    return out
if __name__=='__main__':
    H=int(sys.argv[1]) if len(sys.argv)>1 else 200
    rows=readtsv(BASE+'coincidences.tsv'); summ={}
    f=open('soil_dist.tsv','w'); f.write('m\tword\tnsoils(H=%d)\tmin(dist c + dist c\')\tbest soil\tcf(c)\tcf(c\')\n'%H)
    for r in rows:
        w=tuple(map(int,r[1].split())); E=Eof(w); m=mval(E); S=stripset(E)
        so=search(E,m,H)
        best=None
        for c in so:
            cp=cprime(E,m,*c); dd=(dist(c,S),dist(cp,S))
            key=(sum(dd),max(abs(c[0]),c[1]))
            if best is None or key<best[0]: best=(key,c,cp,dd)
        if best:
            k,c,cp,dd=best
            f.write(f"{m}\t{r[1]}\t{len(so)}\t{dd}\t{c[0]}/{c[1]}->{cp[0]}/{cp[1]}\t{cf(*c)}\t{cf(*cp)}\n")
            summ[dd]=summ.get(dd,0)+1
        else:
            f.write(f"{m}\t{r[1]}\t0\t-\t-\t-\t-\n"); summ['none']=summ.get('none',0)+1
    print(summ)
