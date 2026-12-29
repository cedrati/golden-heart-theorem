import sys
from math import gcd
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
S=(0,-1,1,0); T=(1,1,0,1); b=mul(S,T); Bi=(b[3],-b[1],-b[2],b[0])
G={'a':S,'b':b,'B':Bi}
def prod(word):  # word s1 s2 ... sk applied in order -> matrix sk...s1
    M=(1,0,0,1)
    for s in word: M=mul(G[s],M)
    return M
def inv(A): return (A[3],-A[1],-A[2],A[0])
w1,w2=sys.argv[1],sys.argv[2]
W1=prod(w1); W2=prod(w2)
g=mul(inv(W1),W2)
e,N=g[0],g[2]
if N<0 or (N==0 and e<0): e,N=-e,-N
print('c =',e,'/',N, ' g=',g)
