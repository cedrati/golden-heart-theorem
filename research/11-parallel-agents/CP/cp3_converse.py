"""Reciproque, m=28 : pour tous (n,Y), 1<n<=Nmax, pgcd(n,28)=1, n | R : la cle de phiT(n,Y) determine-t-elle
la cle de phi(n,Y) = [-mn,2mY-t,-R/n] (classe de q_E) et inversement ?  (phi ~ q_E <=> (n,Y) vient d'un c admissible, preuve ecrite)"""
import sys
from cplib import *
m=28; t=-m*m-2; Nmax=int(sys.argv[1])
T2P={}; P2T={}; npairs=0
for n in range(2,Nmax+1):
    if gcd(n,m)!=1: continue
    for Y in range(n):
        if (m*Y*Y-t*Y+m)%n: continue
        npairs+=1
        kT=key(phiT(m,t,n,Y)); kP=key(phi(m,t,n,Y))
        T2P.setdefault(kT,set()).add(kP); P2T.setdefault(kP,set()).add(kT)
print('couples',npairs,'cles T',len(T2P),'cles phi',len(P2T))
print('T -> phi fonction :',all(len(v)==1 for v in T2P.values()),' phi -> T fonction :',all(len(v)==1 for v in P2T.values()))
# classes des mots m=28
import ast
rows=[l.rstrip('\n').split('\t') for l in open('../F/f1_census.tsv')][1:]
for r in rows:
    if int(r[0])!=m: continue
    w=ast.literal_eval(r[1]); E,A,_,_=data(w); kq=key(qE(E))
    if w in [(1,9,11,2,2),(1,2,2,11,9),(2,2,5,5,5),(1,27,27)] :
        print(w,'g=',kq[0],'classe T associee :',P2T.get(kq))
print('contenus des cles phi :',sorted(set(k[0] for k in P2T)))
