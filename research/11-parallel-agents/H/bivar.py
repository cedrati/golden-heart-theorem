"""Controle : sur un coset (k = k0 + L i, beta = b0 + s1 j) de la couche 2 (c = (k beta + 1) P + beta Q),
d2 (signe de fastd2) est-il un polynome de bidegre <= (3,3) en (i,j) ?  Interpolation 4x4, controle sur 8x8."""
import sys,os,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lines import *
def run(w,npairs=3):
    E=Eof(w); m=mval(E); S=Strip(E); d=D2safe(E,m); A=(E[0]-1,E[1],E[2],E[3]-1)
    def sP(p):
        g=math.gcd(A[0]*p[0]+A[1]*p[1],A[2]*p[0]+A[3]*p[1]); return (m//math.gcd(m,g))**2
    done=0; ok=0
    for (P,Q) in S.bound:
        if det(P,Q)!=1: P,Q=Q,P
        L=math.lcm(sP(P),m); s1=m*m  # pas en beta : multiple de tout s(x1)
        c=lambda k,b:((k*b+1)*P[0]+b*Q[0],(k*b+1)*P[1]+b*Q[1])
        for k0 in range(1,L+1):
            for b0 in range(1,s1+1):
                if adm(E,m,*c(k0,b0)): break
            else: continue
            break
        else: continue
        val=lambda i,j: d(c(k0+L*i,b0+s1*j))
        G=[[val(i,j) for j in range(8)] for i in range(8)]
        # interpolation : pour chaque i, cubique en j sur j=0..3, puis cubique en i
        good=True
        for i in range(8):
            Pj=newton_interp([0,1,2,3],G[i][:4])
            good&=all(evalp(Pj,j)==G[i][j] for j in range(8))
        for j in range(8):
            Pi=newton_interp([0,1,2,3],[G[i][j] for i in range(4)])
            good&=all(evalp(Pi,i)==G[i][j] for i in range(8))
        done+=1; ok+=good
        print(w,'arete',(P,Q),'coset k0=%d L=%d b0=%d s1=%d'%(k0,L,b0,s1),'bidegre<=(3,3) sur 8x8 :',good)
        if done>=npairs: break
run((1,9,11,2,2)); run((1,1,1,7,9))
