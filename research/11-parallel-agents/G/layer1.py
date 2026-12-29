"""Layer 1 of the Farey strip: cusps x adjacent (|det|=1) to a strip vertex v, x = x0 + k v, |k|<=K.
Search admissible x with d2(x)=0 (then check D exactly)."""
import sys,math; sys.path.insert(0,'.')
from census import *
def egcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=egcd(b,a%b); return (g,y,x-(a//b)*y)
def layer1(w,K,exact=True):
    E=Eof(w); m=mval(E); d=D2(E,m); verts,_,_=strip(E)
    reps={}
    for v in verts:
        key=canon(E,*v) if v[1] else v
        reps.setdefault(key,v)
    found=[]; nadm=0
    for v in reps.values():
        p,q=v
        g,a,b=egcd(p,q)   # a p + b q = 1 ; x0=(-b,a): det(x0,v)= -b q - a p = -1
        x0=(-b,a)
        for k in range(-K,K+1):
            e,N=x0[0]+k*p, x0[1]+k*q
            if N<0 or (N==0 and e<0): e,N=-e,-N
            if not adm(E,m,e,N): continue
            nadm+=1
            if d(e,N)==0: found.append(((e,N),cprime(E,m,e,N),v,k))
    M=Mof(E) if (exact and found) else None
    out=[]
    for c,cp,v,k in found:
        ok=Dc(E,m,M,*c)[0].iszero() if M else None
        out.append((c,cp,v,k,ok))
    return len(reps),nadm,out
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split(','))); K=int(sys.argv[2])
    nr,na,out=layer1(w,K)
    print(w,'strip reps',nr,'admissible layer-1 tested',na,'zeros',len(out))
    seen=set()
    for c,cp,v,k,ok in out:
        print('  c=%d/%d cf=%s  c\'=%d/%d cf\'=%s  v=%s k=%d D0=%s'%(c[0],c[1],cf(*c),cp[0],cp[1],cf(*cp),v,k,ok))
