import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys
sys.path.insert(0,_os.path.join(RES,'3-lambda'))
import sympy as sp
from fractions import Fraction as Fr
from seedgen import run, gof, mul, inv
u=sp.symbols('u'); d=u-1/u
def U_(n): return sp.Matrix([[u**n,sp.cancel((u**n-u**-n)/d)],[0,u**-n]])
S=sp.Matrix([[0,-1],[1,0]]); K0=sp.Matrix([[d,1],[1,-d]])
def word(g):
    a,b,c,dd=g; seq=[]
    while c:
        n=a//c; seq.append(n); a,b,c,dd=c,dd,-(a-n*c),-(b-n*dd)
    sg=a; tail=b*a   # g = prod(T^n S) * sg*(1,tail;0,1)
    return seq,sg,tail
def rho(g):
    seq,sg,tail=word(g); M=sp.eye(2)
    for n in seq: M=M*U_(n)*S
    M=M*U_(tail)*sg; return M.applyfunc(sp.cancel)
def lean(g):
    seq,sg,tail=word(g); parts=[]
    for n in seq: parts.append('wT ^ (%d : ℤ) * wS'%n)
    if sg==-1: parts.append('wS * wS')
    parts.append('wT ^ (%d : ℤ)'%tail)
    return ' * '.join(parts)
def seedmat(m,t,z,x):
    v=t*z-2; Ssum=v//m-m; w=Ssum-x; y=(x*w-1)//z; g2=(x,y,z,w); M1=(x+m,y+t,z,w+m); g1=(M1[1],M1[0],M1[3],M1[2]); return g1,g2
for seed in [(2,0,1,0,0),(6,2,-5,1,0)]:
    g1,g2=seedmat(*seed[:4]); X=(rho(g1)*K0-rho(g2)).applyfunc(sp.factor)
    print(seed,'g1',g1,'g2',g2,'\n  X =',X,'\n  g1 :',lean(g1),'\n  g2 :',lean(g2))
    if seed[0]==6:
        E,na,got,tg,bad=run(seed,40)
