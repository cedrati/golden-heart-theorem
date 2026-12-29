"""Distance de Farey du partenaire c' pour les sols trouves (classes hors couches 0-1)."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from soilsearch import *
from lib import cprime, cf
H=int(sys.argv[1])
for a in sys.argv[2:]:
    w=tuple(map(int,a.split(','))); E=Eof(w); m=mval(E); S=Strip(E)
    so=[x for x in search(w,H) if x[1]]
    pairs=sorted(((x[2],fdist(S,cprime(E,m,*x[0]))[0]),x[0],cprime(E,m,*x[0])) for x in so)
    mm=min((max(p[0]),p) for p in pairs) if pairs else None
    print(' '.join(map(str,w)),'(d(c),d(c\')) :',sorted(set(p[0] for p in pairs)),' min max:',mm[0] if mm else None, 'ex', [(p[1],cf(*p[1]),p[2],cf(*p[2])) for p in pairs[:2]],flush=True)
