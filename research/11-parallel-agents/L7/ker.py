exec(open('bfs.py').read().split("phi={")[0])
# BFS over pairs, collect kernel elements K = R1^{-1} R2
def inv(A):  # det 1
    neg=lambda a: tuple((-x)%p for x in a)
    return (A[3],neg(A[1]),neg(A[2]),A[0])
phi={(1,0,0,1):(I,O,O,I)}
stack=[(1,0,0,1)]; K=set()
while stack:
    M=stack.pop(); R=phi[M]
    for zg,rg in gens:
        M2=mmZ(M,zg); R2=mmR(R,rg)
        if M2 in phi:
            if phi[M2]!=R2: K.add(mmR(inv(phi[M2]),R2))
        else:
            phi[M2]=R2; stack.append(M2)
# close K under group generated
Kg=set([(I,O,O,I)]); fr=list(Kg)
Kl=list(K)
while fr:
    nf=[]
    for a in fr:
        for b in Kl:
            c=mmR(a,b)
            if c not in Kg: Kg.add(c); nf.append(c)
    fr=nf
print(len(K),len(Kg))
for k in list(Kg)[:10]: print(k)
