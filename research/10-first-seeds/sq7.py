import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
from sympy import Poly,symbols,factorint,discriminant
q=symbols('q')
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
from collections import Counter
c=Counter(); ex=[]
for m,w,s,r in L:
    if s=='NONE': continue
    m=int(m); w=tuple(map(int,w.split())); E=Eof(w)
    hs=halves(info(m,E)); flags=[]
    for h in hs:
        lx=h[::-1]
        if any(v for i,v in enumerate(lx) if i%2): continue
        P=Poly(lx[::2][::-1],q)
        bad=[p for p in factorint(m) if p>2 and any(e>1 and f.degree()>0 for f,e in Poly(P,q,modulus=p).factor_list()[1])]
        flags.append(tuple(bad))
    k=(s, all(f for f in flags) if flags else None); c[k]+=1
    if k[1]: ex.append((s,m,w,flags))
print(c); print(ex[:20])
