# Q3a : conjugateurs entiers P avec P E_w = E_t P ; base entiere exacte du reseau (PARI matkerint) ; forme det.
import sys,math; sys.path.insert(0,'.')
from w2lib import *
import cypari2; pari=cypari2.Pari()
from sympy import factorint
Ew=Eof(WIT); Et=Eof(TW)
def lattice(A,B):
    # inconnues (p,q,r,s) ; P A - B P = 0
    a,b,c,d=A; e,f,g,h=B
    rows=[[a-e,c,-f,0],[b,d-e,0,-f],[-g,0,a-h,c],[0,-g,b,d-h]]
    K=pari.matkerint(pari.matrix(4,4,[x for r in rows for x in r]))
    K=[[int(x) for x in K[j]] for j in range(2)] if False else K
    return [tuple(int(K[i,j]) for i in range(4)) for j in range(2)]
def detform(v1,v2):
    # det(x v1 + y v2) = A x^2 + B xy + C y^2
    A=det(v1); C=det(v2); B=det(tuple(x+y for x,y in zip(v1,v2)))-A-C
    return A,B,C
out=[]
for name,(A,B) in [('w->t',(Ew,Et)),('w->mirror',(Ew,Eof((1,2,2,11,9)))),('w->w (centraliseur)',(Ew,Ew)),('t->t',(Et,Et))]:
    v1,v2=lattice(A,B)
    for v in (v1,v2): assert mul(v,A)==mul(B,v)
    F=detform(v1,v2)
    vals=sorted(set((abs(F[0]*x*x+F[1]*x*y+F[2]*y*y),x,y) for x in range(-80,81) for y in range(-80,81) if (x,y)!=(0,0) and math.gcd(x,y)==1))[:40]
    print(name,'base',v1,v2,'forme det',F,'disc',F[1]**2-4*F[0]*F[2])
    primes=sorted(set(v for v,x,y in vals if len(factorint(v))==1 and list(factorint(v).values())==[1])); print('    |det| premiers (petits):',primes[:12]); print('    |det| premiers a 14:',sorted(set(v for v,x,y in vals if math.gcd(v,14)==1))[:10])
    for val,x,y in vals[:4]:
        P=tuple(x*s+y*t for s,t in zip(v1,v2)); print('    |det|=',val,factorint(val),'P=',P)
