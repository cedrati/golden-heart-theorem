from slope import *
import pickle
def cf(a,s):
    o=[];p,q=s,a
    while q:o.append(p//q);p,q=q,p%q
    return o
def cont(c):
    p,q=1,0
    for t in reversed(c):p,q=t*p+q,p
    return p,q
R=[]
for l in open('sol.txt'):
    s,a,m=map(int,l.split())
    if gcd(a,s)==1 and gcd(a-m,s)==1 and eq(a,a-m,s): R.append((s,a,m))
pickle.dump(R,open('hits.pkl','wb')); print('hits',len(R),Counter(r[2] for r in R))
