import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from delta import adm,lov,hiv
def run(w,NM,EW=4,top=15):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mof(E); L=[]
    for e,N,cp in adm(E,m,NM,EW):
        v=vc(e,N); ww=vc(*cp); Mv=mv(M,v); D=det2(Mv,ww)
        if D.iszero(): L.append((10**9,10**9,e,N,cf(e,N),cp)); continue
        lo=D.lo()-lov(Mv)-lov(ww); hi=hiv(Mv)+hiv(ww)-D.hi()
        L.append((lo,hi,e,N,cf(e,N),cp))
    return L
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); L=run(w,int(sys.argv[2]))
    L.sort(key=lambda t:-t[0])
    from collections import Counter
    print(w,'n',len(L),'distribution lo:',sorted(Counter(t[0] for t in L).items())[-12:])
    for t in L[:12]: print(t)
    print('lo==hi partout ?',all(t[0]==t[1] for t in L))
