"""Pour chaque c admissible : (n, Y) -> forme [n, 2mY-t, C] de disc t^2-4m^2 ; classe canonique.
Compare jumelles et (2,2,5,5,5) (meme m=28, meme t=-786)."""
from tlib import *
from formclass import canon
from collections import Counter
for w in [(1,9,11,2,2),(2,2,5,5,5),(1,3,3),(1,1,7)]:
    E,m,M,h=setup(w); t=E[0]+E[3]-2; D=t*t-4*m*m
    T=triples(w,40); cl=Counter()
    for x in T:
        n,A,B=abs(x['n']),x['A'],x['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; Y=(sig*B[0])%n
        bq=2*m*Y-t; assert (bq*bq-D)%(4*n)==0
        cl[canon(n,bq,(bq*bq-D)//(4*n))]+=1
    print(w,'E',E,'disc',D,'classes:',dict(cl))
