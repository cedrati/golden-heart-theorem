import random, collections, difflib
from pulib import *
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
TW=key_nY(m,L[0][0],L[0][1])
random.seed(2)
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
st=collections.Counter(); shapes=collections.Counter()
ex=[]
for (n,Y,dd) in random.sample(L,1500):
    X=EnY(n,Y); assert X and pairX(X)==(n,Y) and d2(n,Y)==dd
    u=cf(Y,n)
    for i in range(1,len(u)+1):
        H=u[:i]
        for V in Vs:
            G=mul(mul(Mw(H),Mw(V)),inv(Mw(H)))
            if not inG0(G): continue
            X1=conj(G,X); n1,Y1=pairX(X1)
            from math import gcd
            if n1<2 or gcd(n1,Y1)!=1 or gcd(n1,(Y1+m)%n1)!=1: st['degenere']+=1; continue
            same_key=key_nY(m,n1,Y1)==TW
            dd1=d2(n1,Y1)
            w=cf(Y1,n1)
            ops=[o for o in difflib.SequenceMatcher(None,u,w,autojunk=False).get_opcodes() if o[0]!='equal']
            shape='2ins' if (len(ops)==2 and all(o[0]=='insert' for o in ops)) else ('1ins' if len(ops)==1 and ops[0][0]=='insert' else 'other')
            r=('key' if same_key else 'KEY?', 'same' if dd1==dd else ('neg' if dd1==-dd else 'diff'), shape)
            st[r]+=1
            if len(ex)<5 and r[1]=='diff' and shape=='2ins': ex.append((u,w,dd//240,dd1//240))
print(st)
for e in ex: print(e)
# random G in Gamma0(28)
gens=[(1,1,0,1),(1,0,28,1),(1,-1,0,1),(1,0,-28,1),(3,-1,28,-9)]
c2=collections.Counter()
for (n,Y,dd) in random.sample(L,500):
    G=I
    for _ in range(random.randrange(1,5)): G=mul(G,random.choice(gens))
    n1,Y1=pairX(conj(G,EnY(n,Y)))
    from math import gcd
    if n1<2 or gcd(n1,Y1*(Y1+m))!=1: c2['deg']+=1; continue
    c2[(key_nY(m,n1,Y1)==TW, abs(d2(n1,Y1))==abs(dd))]+=1
print('G aleatoire dans Gamma0(28): (cle preservee, |d2| preserve):',c2)
