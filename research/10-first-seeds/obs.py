import sys,pickle,cmath,math; import numpy as np
exec(open('adn.py').read().split("if __name__")[0])
def Rn(M,z):
    R=np.eye(2,dtype=complex); d=z-1/z; S=np.array([[0,-1],[1,0]])
    T=lambda k:np.array([[z**k,(z**k-z**-k)/d],[0,z**-k]])
    while M[2]:
        q=M[0]//M[2]; R=R@T(q)@S; M=im((0,1,-1,0),im((1,-q,0,1),M))
    if M[0]<0: R=-R; M=tuple(-x for x in M)
    return R@T(M[1])
# lines v_c(z) as a function of c mod 2n, z=exp(i pi k/n)
ROOTS=[(n,k) for n in (2,3,4,5) for k in range(1,n) if gcd(k,2*n)==1 or (gcd(k,n)==1 )]
TAB={}
for n,k in ROOTS:
    z=cmath.exp(1j*math.pi*k/n); d=z-1/z; T=np.array([[z,1],[0,1/z]]); S=np.array([[0,-1],[1,0]]); L=2*n
    D={(1,0):np.array([1,0],complex)}; Fq=[(1,0)]
    while Fq:
        c=Fq.pop(); v=D[c]
        for c2,v2 in (((c[0]+c[1])%L,c[1]),T@v),((-c[1]%L,c[0]),S@v):
            if c2 in D: assert abs(D[c2][0]*v2[1]-D[c2][1]*v2[0])<1e-9,(n,k,c2)
            else: D[c2]=v2; Fq.append(c2)
    TAB[n,k]=(z,D)
def allowed(E):
    A={}
    for (n,k),(z,D) in TAB.items():
        M=Rn(im(E,W),z)@np.array([[z-1/z,1],[1,1/z-z]])-np.eye(2); L=2*n
        a=np.zeros((L,L,L,L),bool)
        for c,v in D.items():
            w=M@v
            for c2,v2 in D.items(): a[c[0],c[1],c2[0],c2[1]]=abs(w[0]*v2[1]-w[1]*v2[0])<1e-7
        A[n]=A.get(n,True)&a
    return A
def survivors(E,m,use=(2,3,4,5)):
    A=allowed(E); K=math.lcm(*[2*n for n in use])
    # c mod K*m with (E-1)c = 0 mod m
    a,b,c,d=E[0]-1,E[1],E[2],E[3]-1; res=0; tot=0
    # kernel lines mod m
    ker=[(x,y) for x in range(m) for y in range(m) if (a*x+b*y)%m==0 and (c*x+d*y)%m==0 and gcd(gcd(x,y),m)==1]
    Zx,Zy=np.meshgrid(np.arange(K),np.arange(K),indexing='ij')
    primes=[p for p in (2,3,5) if K%p==0]
    for x0,y0 in ker:
        if (x0,y0)>((-x0)%m,(-y0)%m): continue
        x=x0+m*Zx; y=y0+m*Zy; p=(a*x+b*y)//m; q=(c*x+d*y)//m; ok=np.ones(x.shape,bool)
        for pr in primes: ok&=((x%pr!=0)|(y%pr!=0))&((p%pr!=0)|(q%pr!=0))
        tot+=ok.sum()
        for n in use: L=2*n; ok&=A[n][x%L,y%L,p%L,q%L]
        res+=ok.sum()
    return int(res),int(tot)
if __name__=='__main__':
    o=pickle.load(open('out_10.pkl','rb')); fin=[x for x in o if x[3] is not None]; c=Counter()
    for x in sorted(fin,key=lambda x:(x[4] is not None,x[0])):
        full=survivors(x[2],x[0]); c[(x[4] is not None,full[0]>0)]+=1
        if x[4] is None: print(x[0],x[1][2],'restent',full,'par n',[survivors(x[2],x[0],(n,))[0] for n in (2,3,4,5)],flush=True)
        elif full[0]==0: print('CONTRADICTION',x)
    print('(germe connu, case libre)',c)
