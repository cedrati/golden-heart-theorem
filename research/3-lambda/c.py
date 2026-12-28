import random
from math import gcd
P=(1<<61)-1; random.seed(3); US=[random.randrange(3,P) for _ in range(2)]
inv=lambda x:pow(x,P-2,P)
def mm(A,B): return ((A[0]*B[0]+A[1]*B[2])%P,(A[0]*B[1]+A[1]*B[3])%P,(A[2]*B[0]+A[3]*B[2])%P,(A[2]*B[1]+A[3]*B[3])%P)
def rho(g,uu):
    u,ui,di=uu; a,b,c,d=g; M=(1,0,0,1)
    while c:
        q=a//c; x=pow(u,q%(P-1),P); y=pow(ui,q%(P-1),P); M=mm(mm(M,(x,(x-y)*di%P,0,y)),(0,P-1,1,0)); a,b,c,d=c,d,-(a-q*c),-(b-q*d)
    s=a; q=a*b; x=pow(u,q%(P-1),P); y=pow(ui,q%(P-1),P); M=mm(M,(x,(x-y)*di%P,0,y))
    return tuple(s*v%P for v in M)
CU=[]
for u in US: ui=inv(u); CU.append((u,ui,inv(u-ui)))
def X(g1,g2,j,uu):
    u,ui,di=uu; d=(u-ui)%P; A=mm(rho(g1,uu),(d,1,1,P-d)); B=rho(g2,uu); f=pow(u,j%(P-1),P)
    return tuple((x-f*y)%P for x,y in zip(A,B))
def seeds(m,t,Z):
    out=[]
    for z in range(-Z,Z+1):
        if z==0: continue
        v=t*z-2
        if v%m: continue
        S=v//m-m     # x+w
        for x in range(abs(z)):
            w=S-x; q=x*w-1
            if q%z: continue
            y=q//z; g2=(x,y,z,w); M1=(x+m,y+t,z,w+m); assert M1[0]*M1[3]-M1[1]*M1[2]==-1
            g1=(M1[1],M1[0],M1[3],M1[2])   # M1 = g1*W
            for j in range(-3,4):
                ok=True
                for uu in CU:
                    A=X(g1,g2,j,uu); d=(uu[0]-uu[1])%P
                    if A[2] or (A[0]-A[3]-d*A[1])%P: ok=False;break
                if ok: out.append((z,x,j,g1,g2))
    return out
if __name__=='__main__':
    for m in range(2,16):
        for t in range(0,m//2+1):
            o=seeds(m,t,120)
            if o: print('m',m,'t',t,'translation %d/%d'%(t//gcd(t,m),m//gcd(t,m)),len(o),[(q[0],q[1],q[2]) for q in sorted(o,key=lambda q:abs(q[0]))[:6]],flush=True)
