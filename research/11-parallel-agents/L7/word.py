from sim import *
def wordlist(g):
    a0,a1,a2,a3=g; L=[]
    def Tq(q): return [(True, q>0)]*abs(q)
    while a2:
        q=a0//a2; L+=Tq(q); L+=[(False,True)]
        b0,b1=a0-q*a2,a1-q*a3; a0,a1,a2,a3=a2,a3,-b0,-b1
    if a0<0: L+=[(False,True)]*2; a0,a1,a2,a3=-a0,-a1,-a2,-a3
    L+=Tq(a1); return L
L=wordlist(hm); print(len(L))
R=(I,O,O,I)
for b,s in L: R=mmR(R,{(True,True):RT,(True,False):RTi,(False,True):RS,(False,False):RSi}[(b,s)])
print(R==Rh, R)
def zm(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
Z=(1,0,0,1)
for b,s in L: Z=zm(Z,{(True,True):(1,1,0,1),(True,False):(1,-1,0,1),(False,True):(0,-1,1,0),(False,False):(0,1,-1,0)}[(b,s)])
print(Z,hm)
print("["+", ".join(f"({str(b).lower()}, {str(s).lower()})" for b,s in L)+"]")
