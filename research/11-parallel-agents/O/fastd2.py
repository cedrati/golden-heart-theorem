"""d2 rapide en entiers (meme formule que ../C/d2formula.py:d2form), y(T^q) = (q^2/2, q(q^2+5)/6; q, q^2/2)."""
import math
def yword6(g):
    # returns G (2x2 tuple), Y6 = 6*y(g)
    a0,a1,a2,a3=g
    G=(1,0,0,1); Y=(0,0,0,0)
    def mulT(G,Y,q):
        yq=(3*q*q, q*(q*q+5), 6*q, 3*q*q)
        Tq=(1,q,0,1)
        # Y <- Y*Tq + G*yq ; G <- G*Tq
        Y=(Y[0], Y[0]*q+Y[1], Y[2], Y[2]*q+Y[3])
        Y=(Y[0]+G[0]*yq[0]+G[1]*yq[2], Y[1]+G[0]*yq[1]+G[1]*yq[3], Y[2]+G[2]*yq[0]+G[3]*yq[2], Y[3]+G[2]*yq[1]+G[3]*yq[3])
        G=(G[0],G[0]*q+G[1],G[2],G[2]*q+G[3])
        return G,Y
    while a2:
        q=a0//a2
        G,Y=mulT(G,Y,q)
        # right-multiply by S=(0,-1;1,0): (x,y;z,w)->(y,-x;w,-z)
        Y=(Y[1],-Y[0],Y[3],-Y[2]); G=(G[1],-G[0],G[3],-G[2])
        # g <- S^-1 T^-q g : (0,1;-1,0)*(a0-q a2, a1-q a3; a2,a3)
        b0,b1=a0-q*a2,a1-q*a3
        a0,a1,a2,a3=a2,a3,-b0,-b1
    if a0<0:
        G=tuple(-x for x in G); Y=tuple(-x for x in Y); a0,a1,a2,a3=-a0,-a1,-a2,-a3
    G,Y=mulT(G,Y,a1)
    return G,Y
def gmat(e,N):
    if N==0: return (e,0,0,e)
    if N==1: return (e,-1,1,0)
    y=pow(e%N,-1,N); return (e,(e*y-1)//N,N,y)
def det(v,w): return v[0]*w[1]-v[1]*w[0]
class D2:
    def __init__(s,E,m):
        s.E=E; s.m=m; s.A=(E[0]-1,E[1],E[2],E[3]-1)
        h=(E[1],E[0],E[3],E[2])  # E*W
        H,Yh=yword6(h)
        s.YhW=(Yh[1],Yh[0],Yh[3],Yh[2])  # 6*y(h)W
    def __call__(s,e,N):
        A=s.A; m=s.m
        a=A[0]*e+A[1]*N; b=A[2]*e+A[3]*N; a//=m; b//=m
        if b>0 or (b==0 and a>0): gp=gmat(a,b)
        else: gp=tuple(-x for x in gmat(-a,-b))
        g=gmat(e,N)
        G,Yg=yword6(g); Gp,Ygp=yword6(gp)
        f=(G[0],G[2]); f2=(G[1],G[3]); fp=(Gp[0],Gp[2]); f2p=(Gp[1],Gp[3])
        Af2=(A[0]*f2[0]+A[1]*f2[1],A[2]*f2[0]+A[3]*f2[1])
        alpha=det(Af2,f2p)
        yg=(Yg[0],Yg[2]); Ayg=(A[0]*yg[0]+A[1]*yg[1],A[2]*yg[0]+A[3]*yg[1])
        ygp=(Ygp[0],Ygp[2]); YW=s.YhW; Yf=(YW[0]*f[0]+YW[1]*f[1],YW[2]*f[0]+YW[3]*f[1])
        t6=6*alpha+det(Ayg,fp)+m*det(fp,ygp)+det(Yf,fp)+12*det(f,fp)
        assert t6%6==0
        return t6//6
if __name__=='__main__':
    import pickle,random,time,os
    HERE=os.path.dirname(os.path.abspath(__file__))
    E=(-575,-232,-518,-209); d=D2(E,28)
    g,V=pickle.load(open(os.path.join(HERE,'../C/vals_1_9_11_2_2_1000.pkl'),'rb'))
    random.seed(0); S=random.sample(V,5000); t=time.time()
    bad=sum(1 for v,e,N,_ in S if d(e,N)!=v)
    print('mismatch',bad,'/5000  time',time.time()-t)
