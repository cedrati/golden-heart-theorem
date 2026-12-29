import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
import subprocess
L=[l.rstrip('\n').split('\t') for l in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not l.startswith('#')][1:]
sel=[(int(m),tuple(map(int,w.split()))) for m,w,s,_ in L if s=='GIVES']
inp=[];own=[]
for i,(m,w) in enumerate(sel):
    for r in range(len(w)): inp.append("%d %d %d %d %d %d\n"%(len(own),m,*Eof(w[r:]+w[:r]))); own.append((i,r))
ps=[subprocess.Popen([_os.path.join(RES,'10-first-seeds/s'),'1500'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for _ in (0,1)]
for p,b in zip(ps,(inp[::2],inp[1::2])): p.stdin.write(''.join(b)); p.stdin.close()
hit={}
for p in ps:
    for l in p.stdout:
        a=list(map(int,l.split()))
        if a[2]>=0:
            i,r=own[a[0]]
            if i not in hit or a[2]<hit[i][2]: hit[i]=(r,a[1],a[2])
def gm(e,N):
    if N==0: return (e,0,0,e)
    if N==1: return (e,-1,1,0)
    y=pow(e%N,-1,N); return (e,(e*y-1)//N,N,y)
def J(M):
    R=Q.rho(M); return Q.pa(Q.pa(R[1][0],Q.pm(R[1][1],{-1:1})),Q.pm(R[1][1],{1:1}),-1)
ok=0; bad=[]; ex=[]
for i,(m,w) in enumerate(sel):
    if i not in hit: bad.append(('pas de point',m,w)); continue
    r,e,N=hit[i]; E=Eof(w[r:]+w[:r]); h=im(E,W)
    p=((E[0]-1)*e+E[1]*N)//m; q=(E[2]*e+(E[3]-1)*N)//m
    if q<0: p,q=-p,-q
    k=gm(e,N); kp=gm(p,q); til=lambda x:im(im(W,x),W)
    A=im(im(im(iv(kp),h),til(k)),(0,-1,1,1)); B=im(iv(kp),k)
    til=lambda x:im(im(W,x),W); T=(1,1,0,1); n=0
    while abs(B[2])<=2 and n<6:
        g1=im(A,iv((0,-1,1,1))); hh=im(iv(B),g1); P=im(im(hh,til(T)),iv(hh)); Qm=im(im(g1,til(im(im(iv(B),T),B))),iv(g1))
        A=im(im(im(iv(Qm),g1),til(P)),(0,-1,1,1)); B=im(im(iv(Qm),B),P); n+=1
    a,s=A[0],A[2]; b=B[0]
    if B[2]!=s: bad.append(('denominateurs',m,w,A,B)); continue
    j=J(A); sg=Q.rho(B)[1][0]
    # J(A) = +- u^k * Sigma(B) ?
    k=min(j)-min(sg); good=any(Q.pm(sg,{k:c})==j for c in (1,-1)) if j and sg else False
    ok+=good
    if not good: bad.append(('pas egal',m,w))
    else: ex.append((m,w,s,a,b))
print('certifies exactement',ok,'/',len(sel)); print(bad[:5]); print(sorted(ex)[-3:])
o=['# One exact coincidence for each of the 166 classes that give coincidences (a-b from 1 to 34).',
'# The knot s/(-a) and the fraction b/s: J(A) = +- u^k Sigma(B), checked with exact Laurent polynomials by certify_exact.py (not by Lean).',
'a-b\tword\ts\ta\tb']
for m,w,s,a,b in sorted(ex,key=lambda z:(z[0],z[1])):
    if s<0: s,a,b=-s,-a,-b
    o.append('%d\t%s\t%d\t%d\t%d'%(m,' '.join(map(str,w)),s,a,b))
open(_os.path.join(RES,'10-first-seeds/coincidences.tsv'),'w').write('\n'.join(o)+'\n')
pickle.dump(ex,open(_os.path.join(RES,'10-first-seeds/data/exact166.pkl'),'wb'))
