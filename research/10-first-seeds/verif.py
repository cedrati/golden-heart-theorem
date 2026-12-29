import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
import subprocess,sys
o=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/pred_27.pkl'),'rb')); sel=[x for x in o if x[2]!='pas norme']; todo=list(range(len(sel))); found={}
for NM in (100,600,2500):
    inp=[];own=[]
    for i in todo:
        m,w,_=sel[i]
        for r in range(len(w)): inp.append("%d %d %d %d %d %d\n"%(len(own),m,*Eof(w[r:]+w[:r]))); own.append(i)
    h=len(inp)//2; ps=[subprocess.Popen([_os.path.join(RES,'10-first-seeds/s'),str(NM)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for _ in (0,1)]
    for p,b in zip(ps,(inp[::2],inp[1::2])): p.stdin.write(''.join(b)); p.stdin.close()
    for p in ps:
        for l in p.stdout:
            a=list(map(int,l.split()))
            if a[2]>=0: found.setdefault(own[a[0]],[]).append((a[1],a[2]))
    todo=[i for i in todo if i not in found]
    print('jusqu a',NM,Counter((sel[i][2],i in found) for i in range(len(sel))),flush=True)
for i in todo:
    if sel[i][2]=='OUI': print('predit mais pas trouve',sel[i])
for i in found:
    if sel[i][2]!='OUI': print('CONTRADICTION',sel[i],found[i])
