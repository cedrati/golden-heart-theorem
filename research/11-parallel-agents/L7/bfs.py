import sys
p=7; P=49
def rm(a,b):
    return ((a[0]*b[0])%p, (a[0]*b[1]+a[1]*b[0])%p, (a[0]*b[2]+a[1]*b[1]+a[2]*b[0])%p)
def ra(a,b): return tuple((x+y)%p for x,y in zip(a,b))
def mmR(A,B):
    return (ra(rm(A[0],B[0]),rm(A[1],B[2])), ra(rm(A[0],B[1]),rm(A[1],B[3])),
            ra(rm(A[2],B[0]),rm(A[3],B[2])), ra(rm(A[2],B[1]),rm(A[3],B[3])))
def mmZ(A,B,q=P):
    return ((A[0]*B[0]+A[1]*B[2])%q,(A[0]*B[1]+A[1]*B[3])%q,(A[2]*B[0]+A[3]*B[2])%q,(A[2]*B[1]+A[3]*B[3])%q)
O=(0,0,0); I=(1,0,0); m1=(p-1,0,0)
u=(1,1,0); ui=(1,p-1,1)
assert rm(u,ui)==I
RT=(u,I,O,ui); RS=(O,m1,I,O)
ZT=(1,1,0,1); ZS=(0,P-1,1,0)
gens=[(ZS,RS),(ZT,RT)]
phi={(1,0,0,1):(I,O,O,I)}
stack=[(1,0,0,1)]
conf=0
while stack:
    M=stack.pop(); R=phi[M]
    for zg,rg in gens:
        M2=mmZ(M,zg); R2=mmR(R,rg)
        if M2 in phi:
            if phi[M2]!=R2: conf+=1
        else:
            phi[M2]=R2; stack.append(M2)
print(len(phi),"conflicts",conf)
import pickle; pickle.dump(phi,open('phi49.pkl','wb'))
