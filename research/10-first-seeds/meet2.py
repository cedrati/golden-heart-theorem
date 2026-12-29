import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/meet.py')).read().split("for m,w,s,r in L:")[0])
from collections import Counter
c=Counter(); ex=[]
for m,w,s,r in L:
    if s=='NONE' and r!='ideal': continue
    try: o=meet(int(m),tuple(map(int,w.split())))
    except Exception as e: o='err'
    if o=='err': k='err'
    elif o==[] : k='partagent un facteur'
    else:
        off=[(p,g) for p,g in o if g not in ('q - 1','q + 1') and not (p==2 and g in('q + 1','q - 1'))]
        k='hors centre' if off else 'seulement au centre'
    c[(s or 'NONE',r if s=='NONE' else '',k)]+=1
    if (s=='GIVES' and k!='seulement au centre') or s=='OPEN': ex.append((s,m,w,k,o))
print(c); [print(e) for e in ex if e[3]=="hors centre"]
