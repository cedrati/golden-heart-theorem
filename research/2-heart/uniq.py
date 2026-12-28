# unicite de la classe torique : degre => somme des lettres = 2m-1 ; enumeration m<=60
from classes import *
import sys
def words2(t,Smax):
    out=set()
    def rec(w,M,s):
        A,B,C,D=M
        if len(w)%2 and A+D==t and s==Smax: out.add(min(w[i:]+w[:i] for i in range(len(w))))
        c=w[0] if w else 1
        while s+c<=Smax:
            M2=(A*c+B,A,C*c+D,C)
            if M2[0]>t: break
            rec(w+(c,),M2,s+c); c+=1
    rec((),(1,0,0,1),0); return out
for m in range(1,int(sys.argv[1])+1):
    W=words2(m*m,2*m-1); g=[w for w in W if all((qtr(w,e)-e[2]**2-tt(m,e))%P==0 for e in EN)]
    assert g==[min(((1,m-1,m-1)*2)[i:i+3] for i in range(3))] or m==1,(m,g)
    print(m,len(W),end='; ',flush=True)
