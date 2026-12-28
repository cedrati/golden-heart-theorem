# Couverture des hits par les paires admissibles du fichier Lean (Adm), recherche par classes x mod 1
import sys
from math import sqrt
from bfs_lean import *
def run(p,S=30000):
    E=(1-p-p*p,2-p*p,p,p-1); D=p**4+4
    lo,hi=sorted(((E[0]-E[3]+sqrt(D))/(2*p),(E[0]-E[3]-sqrt(D))/(2*p)))
    Nmax={3:4700,4:11100,5:21700,6:37500,7:59500,8:88700,9:126300}[p]
    start=[(True,[],[]),(False,wL(p),[('T',1)]+wLi(p))]
    cls={}; st=[]
    def key(g):
        M=mi(g); e,N=M[0],M[2]
        if N<0: e,N=-e,-N
        return (e%N if N else 1,N)
    for b,g,gp in start: cls[key(g)]=(b,g,gp); st.append(key(g))
    PP=[(wP(p),wPp(p)),(inv(wP(p)),inv(wPp(p)))]
    while st:
        k=st.pop(); b,g,gp=cls[k]; e,N=k
        for x,y in PP:
            # choisir T^j : x=e/N+j ; P x a un denominateur  |N - p*(...)|... on essaie une plage de j
            for j in range(-(Nmax//max(N,1))//p-3,(Nmax//max(N,1))//p+4) if N else [0]:
                g2=x+[('T',j)]+g; gp2=y+[('T',j)]+gp; k2=key(g2)
                if 0<k2[1]<=Nmax and k2 not in cls: cls[k2]=(b,g2,gp2); st.append(k2)
    found={}; bad=0; nn=0
    for (e,N),(b,g,gp) in cls.items():
        x0=mi(g); 
        for j in range(int(lo)-int(sqrt(S))//max(N,1)-4,int(hi)+int(sqrt(S))//max(N,1)+5):
            G=[('T',j)]+g; Gp=[('T',j)]+gp
            A0=wA(p,G,Gp); B0=wB(p,G,Gp); MA=mi(A0); s=MA[2]
            if s<0: A0=[('S',2)]+A0; B0=[('S',2)]+B0; s=-s
            if not 3<s<S: continue
            n=norm_n(A0); A=[('T',-n)]+A0+[('T',-n)]; B=[('T',-n)]+B0+[('T',n)]
            MA,MB=mi(A),mi(B)
            if not (0<MB[3]<s): nn+=1
            ok=exact(A,B); bad+=not ok
            found[(s,orb(MA[0]%s,s),orb(MB[0]%s,s))]=ok
    return len(cls),found,bad,nn
if __name__=='__main__':
    tot=set()
    for p in range(3,10):
        nc,f,bad,nn=run(p); hp={k for k,m in H.items() if m==p}; got=set(f)&hp; tot|=got
        print('p',p,'classes x',nc,'paires testees',len(f),'non exactes',bad,'B non normalise',nn,'hits retrouves',len(got),'/',len(hp),'hors hits',len(set(f)-set(H)),flush=True)
    print('total',len(tot))
