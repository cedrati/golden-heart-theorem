exec(open('/tmp/adn/ideal.py').read().split("\nif __name__")[0])
t_=open('/tmp/adn/halves.py').read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
from cypari import pari
pari.allocatemem(2*10**9)
import os; os.chdir('/tmp/agents/A')
def toq(d,s): return {(k+s)//2:v for k,v in d.items()}
def lp(d):
    if not d: return pari(0)
    lo=min(d); return pari('q')**lo*pari('Pol')(pari([d.get(k,0) for k in range(max(d),lo-1,-1)]),'q')
def setup(m,w):
    E=Eof(w); M=Mq(E); N=[[toq(M[0][0],0),toq(M[0][1],1)],[toq(M[1][0],-1),toq(M[1][1],0)]]
    Nq=[[lp(N[i][j]) for j in (0,1)] for i in (0,1)]
    hs=[]
    for x in halves(info(m,E)):
        lx=x[::-1]
        if any(v for i,v in enumerate(lx) if i%2): continue
        y=lx[::2]
        if y[-1]<0: y=[-t for t in y]
        hs.append(pari('Pol')(pari(y[::-1]),'q'))
    return E,Nq,hs
