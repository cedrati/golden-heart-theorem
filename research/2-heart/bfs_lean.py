import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Controle independant : on parcourt les paires admissibles (g,g') du fichier Lean (generateurs T, P/P', T^n a droite),
# on forme les mots A(g,g'), B(g,g') EXACTEMENT comme dans Coeur.lean, on evalue rho par un evaluateur neuf (mod 2^61-1,
# produit de matrices des lettres), on teste J(A)=u^-1 Sigma(B) et on compare les classes obtenues aux hits.
import pickle,sys,random
from collections import Counter
P=(1<<61)-1; random.seed(7); US=[random.randrange(3,P-3) for _ in range(2)]
# mots : listes de (lettre, exposant) ; lettre 'S' ou 'T'
def inv(w): return [(l,-e) for l,e in reversed(w)]
def wL(p): return [('S',1),('T',-p),('S',-1)]
def wLi(p): return [('S',1),('T',p),('S',-1)]
def tilde(w):
    o=[]
    for l,e in w:
        if l=='S': o.append(('S',-e))
        else: o+= [('S',1),('T',-e),('S',-1)]
    return o
def wP(p): return wL(p)+[('T',1)]+wLi(p)
def wPp(p): return [('T',1)]+wLi(p)+[('T',1)]+wL(p)+[('T',-1)]
def wA(p,g,gp): return inv(gp)+[('S',-1)]+[('S',1),('T',-(p-1)),('S',-1),('T',1)]+tilde(g)+[('S',1),('T',1)]
def wB(p,g,gp): return inv(gp)+[('S',-1),('T',p+1)]+g
def mi(w):
    M=(1,0,0,1)
    for l,e in w:
        if l=='T': X=(1,e,0,1)
        else: X=[(1,0,0,1),(0,-1,1,0),(-1,0,0,-1),(0,1,-1,0)][e%4]
        M=(M[0]*X[0]+M[1]*X[2],M[0]*X[1]+M[1]*X[3],M[2]*X[0]+M[3]*X[2],M[2]*X[1]+M[3]*X[3])
    return M
def mq(w,u):
    ui=pow(u,P-2,P); di=pow((u-ui)%P,P-2,P); M=(1,0,0,1)
    for l,e in w:
        if l=='T': x=pow(u,e%(P-1),P); y=pow(ui,e%(P-1),P); X=(x,(x-y)*di%P,0,y)
        else: X=[(1,0,0,1),(0,P-1,1,0),(P-1,0,0,P-1),(0,1,P-1,0)][e%4]
        M=((M[0]*X[0]+M[1]*X[2])%P,(M[0]*X[1]+M[1]*X[3])%P,(M[2]*X[0]+M[3]*X[2])%P,(M[2]*X[1]+M[3]*X[3])%P)
    return M
def exact(A,B):
    for u in US:
        ui=pow(u,P-2,P); d=(u-ui)%P; MA=mq(A,u); MB=mq(B,u)
        J=(MA[2]-d*MA[3])%P
        if J!=ui*MB[2]%P: return False
    return True
def norm_n(A):  # n tel que T^-n A T^-n ait coin inf. droit dans ]0,s[ (s>0)
    a,b,c,d=mi(A); 
    if c<0: return None
    return (d-1)//c if c else None
R=pickle.load(open(_os.path.join(RES,'1-slope-and-core/hits.pkl'),'rb'))
def orb(a,s):
    i=pow(a,-1,s); return min(a%s,s-a%s,i,s-i)
H={}
for s,a,m in R: H.setdefault((s,orb(a,s),orb(a-m,s)),m)
SMAX=30000
def run(p,depth,E):
    seen=set(); found={}; bad=0; nonnorm=0
    start=[(True,[],[]),(False,wL(p),[('T',1)]+wLi(p))]
    gens=[([('T',1)],[('T',1)]),([('T',-1)],[('T',-1)]),(wP(p),wPp(p)),(inv(wP(p)),inv(wPp(p)))]
    frontier=start
    for it in range(depth):
        nf=[]
        for b,g,gp in frontier:
            Mg=mi(g)
            if (Mg,b) in seen: continue
            seen.add((Mg,b))
            A0=wA(p,g,gp); MA=mi(A0); s=MA[2]
            if s<0:  # -I = S^2 a gauche des deux
                g2,gp2=g,gp; A0=[('S',2)]+A0; B0=[('S',2)]+wB(p,g,gp)
            else: B0=wB(p,g,gp)
            MA=mi(A0); s=MA[2]
            if 3<s<SMAX:
                n=norm_n(A0)
                A=[('T',-n)]+A0+[('T',-n)]; B=[('T',-n)]+B0+[('T',n)]
                MA,MB=mi(A),mi(B)
                assert MA[2]==MB[2]==s and 0<MA[3]<s
                ok=exact(A,B); bad+= not ok
                if not (0<MB[3]<s): nonnorm+=1
                a,bb=MA[0]%s,MB[0]%s
                k=(s,orb(a,s),orb(bb,s)); found[k]=(b,ok)
            for x,y in gens:
                g2=x+g; gp2=y+gp
                if max(abs(t) for t in mi(g2))<E: nf.append((b,g2,gp2))
        frontier=nf
    return found,bad,nonnorm
if __name__=='__main__':
    tot=set()
    for p in range(3,10):
        f,bad,nn=run(p,int(sys.argv[1]),int(sys.argv[2]))
        hp={k for k,m in H.items() if m==p}
        got=set(f)&set(H); tot|=got
        print('p',p,'paires',len(f),'non exactes',bad,'B non normalise',nn,'classes de hits retrouvees',len(got&hp),'/',len(hp),'hors hits',len(set(f)-set(H)),flush=True)
    print('total classes',len(tot))
