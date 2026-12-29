import sys; sys.path.insert(0,'/tmp/agents/D')
from lib import *
import random
random.seed(1)
# sanity: homomorphism, relations, twist
def rnd():
    g=(1,0,0,1)
    for _ in range(6): g=imul(g, random.choice([S,T,iinv(T),iinv(S)]))
    return g
def eq(A,B): return all(padd(A[i][j],B[i][j],-1)=={} for i in (0,1) for j in (0,1))
for _ in range(30):
    g1,g2=rnd(),rnd()
    assert eq(rho_poly(imul(g1,g2)), mmul(rho_poly(g1),rho_poly(g2),pmul,padd))
    gt=(g1[3],g1[2],g1[1],g1[0])  # rows and cols exchanged
    assert eq(mmul(rho_poly(gt),K0_poly(),pmul,padd), mmul(K0_poly(),rho_poly(g1),pmul,padd))
print('rho hom + twist ok')
