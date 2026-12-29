"""Is d2(f + s f0) = d2(f) + d2(f0) s^2 + b s (up to signs) along a line through an admissible f0?  Twins.
Mode t: shifts s multiple of t = det(f, f0) (the powers of the parabolic matrix P fixing f0). Mode 1: every integer s.
Run: python3 vieta_lines.py t ; python3 vieta_lines.py 1"""
import sys,math,random,pickle
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','O'))
from fastd2 import D2
from common import adm
from fractions import Fraction as Fr
MODE=sys.argv[1] if len(sys.argv)>1 else 't'
for nm,E in [('jumelles',(-575,-232,-518,-209))]:
    if E is None: E=pickle.load(open('/home/claude/golden-heart-theorem/research/11-parallel-agents/O/gen_1-3-8-3-6_1500.pkl','rb'))['E']
    m=28; F=D2(E,m)
    def dd(e,N):
        g=math.gcd(e,N); e//=g; N//=g
        if N<0: e,N=-e,-N
        return F(e,N)
    pts=[(e,N) for N in range(1,50) for e in range(-2*N,2*N) if adm(E,m,e,N)]
    random.seed(7); ok=bad=tested=0; svals=set()
    for _ in range(60):
        f=random.choice(pts); f0=random.choice(pts)
        if f[0]*f0[1]-f[1]*f0[0]==0: continue
        t0=f[0]*f0[1]-f[1]*f0[0]; step=abs(t0) if MODE=='t' else 1; S=[s for s in range(-60*step,60*step+1,step) if (lambda z: z[1]!=0 and math.gcd(*z)==1 and adm(E,m,*((z[0],z[1]) if z[1]>0 else (-z[0],-z[1]))))((f[0]+s*f0[0],f[1]+s*f0[1]))]
        if len(S)<4: continue
        vals=[(s,dd(f[0]+s*f0[0],f[1]+s*f0[1])) for s in S]
        d0=dd(*f0); df=dd(*f)
        # fit sign-free: check |vals| = |df + d0 s^2 + b s| for a common b  (try signs)
        found=False
        for sg in (1,-1):
          for sf in (1,-1):
            # find b from first nonzero s
            s1,v1=[x for x in vals if x[0]!=0][0]
            for sv in (1,-1):
                b=Fr(sv*v1-sf*df-sg*d0*s1*s1,s1)
                if all(abs(v)==abs(sf*df+sg*d0*s*s+b*s) for s,v in vals): found=True
        tested+=1; ok+=found; bad+=not found
        svals.update(S[:3])
    print(nm,'mode',MODE,': lines tested',tested,'quadratic in s on all admissible shifts:',ok,'failures',bad)
