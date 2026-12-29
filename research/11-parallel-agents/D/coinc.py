import sys,pickle; sys.path.insert(0,'/tmp/agents/D')
from lib import *
tsv=pickle.load(open('tsv.pkl','rb'))
ST=imul(S,T); STi=iinv(ST)
bad=0;n=0;seen=set()
for l in open('/home/claude/golden-heart-theorem/research/10-first-seeds/coincidences.tsv'):
    if l.startswith('#') or l.startswith('a-b'): continue
    m,w,s,a,b=l.split('\t'); m=int(m); w=tuple(map(int,w.split())); s,a,b=int(s),int(a),int(b)
    assert abs(a-b)==m
    A=complete(a,s); B=complete(b,s)
    J=J_poly(A); Sg=Sig_poly(B)
    r=unit_ratio(J,Sg)
    if r is None: print('NOT A COINCIDENCE',m,w,s,a,b); bad+=1; continue
    sg,k=r  # J = sg u^k Sig(B)
    # fix: B -> B T^{k+1}: Sig(B T^n)= u^n Sig(B)
    B2=imul(B,(1,k+1,0,1))
    if sg<0: A=tuple(-x for x in A)
    assert padd(J_poly(A),{e-1:v for e,v in Sig_poly(B2).items()},-1)=={}
    h=imul(imul(iinv(B2),A),STi); E=imul(h,W)
    cw=class_word(E); tr=E[0]+E[3]
    ok = tr==-m*m and (m,cw) in tsv and tsv[(m,cw)][0]=='GIVES' and cw==class_word(Eof(w))
    if not ok: print('MISMATCH',m,w,s,a,b,tr,cw); bad+=1
    n+=1; seen.add((m,cw))
print('rows',n,'bad',bad,'distinct classes',len(seen),'GIVES in tsv',sum(1 for v in tsv.values() if v[0]=='GIVES'))
