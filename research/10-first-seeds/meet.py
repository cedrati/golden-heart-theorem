import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
from sympy import Poly,symbols,gcd as pg,primerange,resultant
q=symbols('q')
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
def meet(m,w):
    x=halves(info(m,Eof(w)))[0][::-1][::2]; P=Poly(x[::-1],q); Pb=Poly(x,q)
    R=abs(int(resultant(P,Pb)))
    from sympy import factorint
    f=factorint(R) if R else {}
    out=[]
    for p in f:
        g=pg(Poly(P,q,modulus=p),Poly(Pb,q,modulus=p))
        out.append((p,str(g.as_expr())))
    return out
for m,w,s,r in L:
    if r=='ideal' or s=='OPEN' or (s=='GIVES' and m=='28'):
        print(s,r,m,w,meet(int(m),tuple(map(int,w.split()))))
