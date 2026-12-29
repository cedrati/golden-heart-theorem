import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','K'))
from klib import *
from step1_identity import setup, AB
from math import gcd
def col(g):
    a,c=g[0],g[2]
    return (-a,-c) if c<0 else (a,c)
def triples(word,Nmax,emul=3):
    E,m,M,h=setup(word); out=[]
    for N in range(1,Nmax+1):
        for e in range(-emul*N,emul*N+1):
            if gcd(e,N)!=1: continue
            r=AB(E,m,h,e,N)
            if r is None: continue
            cp,A,B=r
            a,n=col(A); b,n2=col(B); assert n==n2
            out.append(dict(e=e,N=N,cp=cp,A=A,B=B,a=a%n if n else a,b=b%n if n else b,n=n,eps=1 if B[2]>0 else -1))
    return out
