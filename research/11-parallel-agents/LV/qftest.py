import collections
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
c=collections.Counter(abs(d)//240 for n,Y,d in L)
lev=sorted(k for k in c if k<=400)
allowed=[k for k in range(1,401) if k%7 in (0,1,6)]
non=[k for k in allowed if k not in c]
print('levels<=400',len(lev),lev); print('allowed non-levels',len(non))
def rep(D,k):  # D square mod 4k (some form of disc D represents k, maybe imprimitively ignoring)
    return any((x*x-D)%(4*k)==0 for x in range(2*k))
def sqfree_ok(D,k):
    # k represented (possibly non-primitively) by some form of disc D: exists f^2|k with D square mod 4k/f^2
    f=1
    while f*f<=k:
        if k%(f*f)==0 and rep(D,k//(f*f)): return True
        f+=1
    return False
res=[]
for D in list(range(-3000,3001))+[614660,153665,1152,4*153665]:
    if D%4 not in (0,1) or D==0: continue
    if int(abs(D)**.5)**2==abs(D) and D>0: continue
    if all(sqfree_ok(D,k) for k in lev):
        frac=sum(sqfree_ok(D,k) for k in non)/len(non)
        res.append((frac,D))
res.sort(); print(res[:15])
