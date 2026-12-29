"""Agent F : classes de formes / groupes de classes. Outils."""
import os, sys
from math import gcd, isqrt
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','T'))
from formclass import canon
import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
BASE=os.path.join(HERE,'..','..','10-first-seeds')
def readtsv(f):
    return [x.rstrip('\n').split('\t') for x in open(f) if not x.startswith('#')][1:]
def Eof(w):
    a,b,c,d=1,0,0,1
    for q in w: a,b,c,d=a*q+b,a,c*q+d,c
    return (-a,-b,-c,-d)
def formE(E):
    a,b,c,d=E; f=(c,d-a,-b); g=gcd(gcd(abs(f[0]),abs(f[1])),abs(f[2]))
    return tuple(x//g for x in f), g
def comp(f,g):
    r=pari.qfbcomp(pari.Qfb(*f),pari.Qfb(*g)); return canon(int(r[0]),int(r[1]),int(r[2]))
def ident(D):
    b=D%2; s=isqrt(D)
    # principal form [1,b,(b^2-D)/4]
    return canon(1,b,(b*b-D)//4)
_G={}
def group(D):
    """liste des classes (canoniques) de disc D primitif, avec coordonnees dans la decomposition cyclique PARI"""
    if D in _G: return _G[D]
    q=pari.quadclassunit(D); cyc=[int(x) for x in q[1]]; gens=[q[2][i] for i in range(len(cyc))]
    gens=[canon(int(g[0]),int(g[1]),int(g[2])) for g in gens]
    e=ident(D); table={e:tuple([0]*len(cyc))}
    elems=[(e,tuple([0]*len(cyc)))]
    for i,(g,o) in enumerate(zip(gens,cyc)):
        new=[]
        for (f,v) in elems:
            x=f
            for k in range(o):
                vv=list(v); vv[i]=k; new.append((x,tuple(vv))); x=comp(x,g)
        elems=new
    table={f:v for f,v in elems}
    assert len(table)==len(elems), ('collision',D,len(table),len(elems))
    _G[D]=(cyc,gens,table)
    return _G[D]
def coords(f,D):
    cyc,gens,table=group(D); return table[canon(*f)]
def order(v,cyc):
    from math import lcm
    o=1
    for x,c in zip(v,cyc): o=lcm(o, c//gcd(x,c))
    return o
def genus(v,cyc):
    """image dans Cl/Cl^2 : coordonnees mod 2 des facteurs cycliques pairs"""
    return tuple(x%2 for x,c in zip(v,cyc) if c%2==0)
