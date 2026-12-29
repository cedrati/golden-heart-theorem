"""Parcours de l'arbre de Stern-Brocot avec rho evalue (vectorise) aux racines d'une moitie X.
Pour chaque fraction c : logH(c) = sum_i log ||(A(u_i), u_i B(u_i))||."""
import sys,math; sys.path.insert(0,'/tmp/agents/C')
import numpy as np
def make(rts):
    us=np.sqrt(rts.astype(complex)); d=us-1/us
    one=np.ones_like(us); zero=np.zeros_like(us)
    def arr(a,b,c,dd): return np.stack([np.stack([a,b],-1),np.stack([c,dd],-1)],-2)  # (n,2,2)
    T=arr(us,one,zero,1/us); Ti=arr(1/us,-one,zero,us)
    S=arr(zero,-one,one,zero); Si=arr(zero,one,-one,zero)
    B=S@Ti@Si     # rho of (1,0;1,1)
    return us,T,B,S
def logHv(R,us,B):
    v=(R@B)[:,:,0]   # v_mediant = rho(G B) e1
    A=v[:,0]; Bv=v[:,1]*us
    return float(np.sum(np.log(np.sqrt(np.abs(A)**2+np.abs(Bv)**2))))
def walk(rts,NM,cb,neg=True,XM=6):
    us,T,B,S=make(rts)
    I=np.broadcast_to(np.eye(2,dtype=complex),T.shape).copy()
    starts=[((1,0,0,1),I)]
    if neg: starts.append(((0,-1,1,0),S.copy()))
    # also the cusps 0 and infinity themselves
    for G0,R0 in starts:
        st=[(G0,R0)]
        while st:
            G,R=st.pop()
            p=G[0]+G[1]; r=G[2]+G[3]
            if abs(r)>NM or abs(p)>XM*max(abs(r),1): continue
            cb((p,r) if r>0 else (-p,-r),logHv(R,us,B),G)
            st.append(((G[0],G[0]+G[1],G[2],G[2]+G[3]),R@T))
            st.append(((G[0]+G[1],G[1],G[2]+G[3],G[3]),R@B))
def logH_inf_zero(rts):
    us,T,B,S=make(rts)
    out={}
    for nm,v in (('1/0',np.stack([np.ones_like(us),np.zeros_like(us)],-1)),('0/1',S[:,:,0])):
        out[nm]=float(np.sum(np.log(np.sqrt(np.abs(v[:,0])**2+np.abs(v[:,1]*us)**2))))
    return out
