import sympy as sp
from a import *
# formule exacte et cas 943
def tr1(a,n):
    I,M=cusp(a,n); t=sp.cancel((rT(1)*par(a,n)).trace()); return sp.cancel(t-(u**2+u**-2)+Jv(M)*Jv(M).subs(u,1/u)),sp.cancel(t-2+Jv(M)*Jv(M).subs(u,1/u))
print([tr1(a,n) for a,n in ((1,3),(2,5),(3,8),(5,13),(4,11))])
