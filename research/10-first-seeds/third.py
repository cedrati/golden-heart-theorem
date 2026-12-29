import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal2.py')).read().split("\nif __name__")[0])
t=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t.split("def info(m,E):")[1].split("\nG=[]")[0])
def show(m,w):
    I=info(m,Eof(w)); print(m,w,[(c,e) for c,e,_ in I['pairs']],[(c,e) for c,e,_ in I['selfm']])
    for z in study(m,w,I): print('   ',z[0],z[1:4],[y for y in z if isinstance(y,str) and 'al' in y],z[-3:] if z[0]!='impair' else '')
show(28,(1,9,11,2,2)); show(28,(1,2,2,11,9))
o=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/pred_27.pkl'),'rb'))
print('--- autres predits OUI, trouves: classe / unimodulaire')
c=Counter()
for m,w,r in o:
    if r=='OUI':
        zs=[z for z in study(m,w,info(m,Eof(w))) if 'ideal ok' in z]
        k=tuple(sorted({(str(z[-2]),str(z[-1])) for z in zs})); c[k]+=1
for k,v in c.most_common(): print(v,k)
