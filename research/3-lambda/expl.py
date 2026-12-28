from a import *
W=sp.Matrix([[1,1],[0,-d]])  # base (e1, w-)
def data(a,n):
    I,M=cusp(a,n); return M, sp.cancel(d*M[0,0]+M[1,0]), M[1,0], Jv(M)
def Lamb(a,b,n):
    M,Jb,S,J=data(a,n); M2,Jb2,S2,J2=data(b,n)
    return E(W*sp.diag(sp.cancel(Jb2*S),sp.cancel(Jb*S2))*W.inv()),M,M2,sp.cancel(J*Jb-J2*Jb2)==0
for a,b,n in ((1,2,3),(2,3,5),(2,3,7),(2,5,7),(3,4,11),(1,2,7),(2,3,11),(1,2,5)):
    La,M,M2,eq=Lamb(a,b,n); P=E(M*rT(1)*M.inv());P2=E(M2*rT(1)*M2.inv())
    c1=E(La*rT(1)-rT(1)*La)==sp.zeros(2,2); c2=E(La*P-P2*La)==sp.zeros(2,2)
    L1=(La/ n).applyfunc(lambda e:sp.limit(sp.cancel(e),u,1))
    print((a,b,n),'JJ_ egaux',eq,'| commute T',c1,'entrelace P',c2,'| u=1:',list(L1), 'Jbarre=bar(J)',sp.cancel(data(a,n)[1]-data(a,n)[3].subs(u,1/u))==0)
