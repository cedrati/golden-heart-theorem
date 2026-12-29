import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path[:0]=[_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core')]
import pickle,re,random,c as C
from fractions import Fraction as Fr
P=C.P; random.seed(4242); u=random.randrange(3,P); ui=C.inv(u); uu=(u,ui,C.inv(u-ui)); T=(u,1,0,ui)
def g(e,N): d=pow(e,-1,N) if N>1 else 0; return (e,(e*d-1)//N,N,d)
iv=lambda M:(M[3],-M[1]%P,-M[2]%P,M[0])
info=pickle.load(open(_os.path.join(RES,'5-last-sixty/data/info60.pkl'),'rb')); res={}
rows=[l for l in open('out.txt') if re.match(r's \d',l)]; ok=n=0
for (s,b),l in zip(info,rows):
    m=re.match(r's (\d+) m (-?\d+) pas (\d+) : (-?\d+)/(\d+)',l); assert l.startswith('s %d '%s)
    if not m: continue
    e,N=int(m[4]),int(m[5]); f=Fr(e,N)+Fr(b[7],b[6]); X=C.X(b[4],b[5],0,uu); A,B=C.rho(g(e,N),uu),C.rho(g(f.numerator,N),uu); assert f.denominator==N
    PA,PB=C.mm(C.mm(A,T),iv(A)),C.mm(C.mm(B,T),iv(B)); n+=1; ok+= C.mm(X,PA)==C.mm(PB,X) and C.mm(X,T)==C.mm(T,X) and PA!=PB
print('verifies',ok,'/',n)
