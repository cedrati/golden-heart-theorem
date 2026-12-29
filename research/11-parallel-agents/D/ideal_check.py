import sys,itertools; sys.path.insert(0,'/tmp/agents/D')
from lib import *
import sympy as sp
u=sp.symbols('u')
def toexpr(d): return sum(v*u**k for k,v in d.items())
def lowcoef(p):  # sympy poly -> low->high list
    return [int(c) for c in p.all_coeffs()[::-1]]
classes=[]
for l in open('/home/claude/golden-heart-theorem/research/10-first-seeds/classes.tsv'):
    if l.startswith('#') or l.startswith('a-b'): continue
    m,w,st,r=l.rstrip('\n').split('\t')
    if r=='ideal' or st=='OPEN': classes.append((int(m),tuple(map(int,w.split())),st))
PR=[p for p in range(2,80) if sp.isprime(p)]
def evalR(R,d):  # laurent dict -> element of R
    U,V=R.u(),R.uinv(); acc=R.const(0)
    for k,c in d.items():
        e=R.const(c); base=U if k>=0 else V
        for _ in range(abs(k)): e=R.mul(e,base)
        acc=R.add(acc,e)
    return acc
summary=[]
for m,w,st in classes:
    h=imul(Eof(w),W); M=M_poly(h); D=det_poly(M)
    lo=min(D); P=sp.Poly(toexpr({k-lo:v for k,v in D.items()}),u)
    c,fl=sp.factor_list(P)
    facs=[(sp.Poly(f,u),e) for f,e in fl if sp.Poly(f,u).as_expr()!=u]
    # group into self-reciprocal / pairs
    def rev(f):
        co=lowcoef(f); r=sp.Poly(sum(v*u**i for i,v in enumerate(co[::-1])),u)
        return r
    used=set(); choices=[]; base=sp.Poly(1,u); okstruct=True
    if c<0 or sp.integer_nthroot(abs(int(c)),2)[1]==False: okstruct=False
    cc=sp.integer_nthroot(abs(int(c)),2)[0]
    for i,(f,e) in enumerate(facs):
        if i in used: continue
        rf=rev(f)
        if sp.div(rf,f)[1].is_zero and sp.degree(sp.div(rf,f)[0])==0:  # self-reciprocal up to sign
            if e%2: okstruct=False
            base=base*f**(e//2); used.add(i); continue
        j=[k for k,(g,e2) in enumerate(facs) if k not in used and k!=i and sp.div(rf,g)[1].is_zero and sp.degree(sp.div(rf,g)[0])==0]
        if not j or facs[j[0]][1]!=e: okstruct=False; break
        used|={i,j[0]}; choices.append([(f**a)*(facs[j[0]][0]**(e-a)) for a in range(e+1)])
    if not okstruct: summary.append((m,w,'det M not a norm?!')); continue
    halves=[]
    for ch in itertools.product(*choices):
        x=base*cc
        for z in ch: x=x*z
        halves.append(x)
    allcert=True; detail=[]
    for x in halves:
        xd0={i:int(v) for i,v in enumerate(lowcoef(x)) if v}
        for par in (0,1):
            # centre: x = u^k * poly with chosen parity; ideal depends only on parity of shift
            k=-(max(xd0)//2)*1
            k = k if (k%2)==par else k-1
            xd={e+k:v for e,v in xd0.items()}; xb=pbar(xd)
            dif=padd(xb,xd,-1)
            # y = dif/(u-u^-1): solve via polynomial division
            dl=sp.Poly(u**2-1,u); lo2=min(dif) if dif else 0
            num=sp.Poly(toexpr({e-lo2:v for e,v in dif.items()}),u) if dif else sp.Poly(0,u)
            qq,rr=sp.div(num,dl); assert rr.is_zero
            yd={i+lo2+1:int(v) for i,v in enumerate(lowcoef(qq)) if v}  # dif/(u-1/u)=u*dif/(u^2-1)
            gens=[xd,xb,yd]
            cert=None
            for l in PR:
                # candidate points: roots of irreducible factors of x, xbar and of M entries' gcd? use x and xbar
                pts=set()
                for g in (xd,xb):
                    lg=min(g); gp=sp.Poly(toexpr({e-lg:v for e,v in g.items()}),u,modulus=l)
                    if gp.is_zero: continue
                    for f,_ in gp.factor_list()[1]:
                        co=[int(v)%l for v in f.all_coeffs()[::-1]]
                        if len(co)>1 and co[0]!=0 and len(co)<=6: pts.add(tuple(co))
                if any((v%l) for v in xd0.values())==False: pts.add((l-1,1)) # x == 0 mod l: any point, take u=1
                for co in pts:
                    inv=pow(co[-1],-1,l); co=[(v*inv)%l for v in co]
                    R=Ring(co,l)
                    zg=[R.iszero(evalR(R,g)) for g in gens]
                    zM=[R.iszero(evalR(R,M[i][j])) for i in (0,1) for j in (0,1)]
                    if all(zg)!=all(zM): cert=(l,tuple(co),all(zg),all(zM)); break
                if cert: break
            detail.append((sp.degree(x),par,cert))
            if not cert: allcert=False
    summary.append((m,w,st,len(halves),allcert,detail))
for s in summary: print(s[:5], [d for d in s[5] if d[2] is None] if len(s)>5 else '')
