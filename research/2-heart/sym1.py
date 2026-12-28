# verification symbolique des identites de base (theoreme du coeur)
import sympy as sp
u,P,Y=sp.symbols('u P Y'); d=u-1/u; N6=1+d**2
s=lambda M:M.applyfunc(sp.factor)
H=sp.Matrix([[d,1],[-1,d]]); K0=sp.Matrix([[d,1],[1,-d]]); W=sp.Matrix([[0,1],[1,0]])
def U_(v): return sp.Matrix([[v,(v-1/v)/d],[0,1/v]])
def L_(v): return sp.Matrix([[v,0],[(v-1/v)/d,1/v]])
bar=lambda M:M.subs({u:1/u,P:1/P,Y:1/Y},simultaneous=True)
T=U_(u);S=sp.Matrix([[0,-1],[1,0]])
inQ=lambda M:s(bar(M).T*H-H*M.adjugate())
print('T,S,K0 dans Q:',inQ(T),inQ(S),inQ(K0))
til=lambda M:W*bar(M)*W   # rho(R)-> rho(R~), R~ = R avec U<->L
print('K0 rho(R~)=rho(R)K0 :',s(K0*til(U_(Y))-U_(Y)*K0),s(K0*til(L_(Y))-L_(Y)*K0))
CJ=L_(Y*P/u)*U_(u)*L_(Y); CK=L_(Y)*U_(Y*P*u)
N=s(CJ*K0-CK*1)
print('N coeur F3 =',N,'det',sp.factor(N.det()))
tau=(N6*P-1/P)/d; taub=(P-N6/P)/d
print('dans Q',inQ(N),'det+tau taub',sp.simplify(N.det()-tau*taub),sp.simplify(N.det()+tau*taub))
