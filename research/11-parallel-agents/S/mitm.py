import sys,ast,time
exec(open('/tmp/agents/S/stab.py').read().split("\nif __name__=='__main__'")[0])
INF='inf'
def mk(p,us):
    uis=[pow(u,p-2,p) for u in us]
    def A(z):  # S: x-> -1/x
        return tuple(INF if x==0 else (0 if x==INF else (-pow(x,p-2,p))%p) for x in z)
    def Bm(z,inv=False):
        out=[]
        for x,u,ui in zip(z,us,uis):
            if not inv:
                # b=(0,-ui;u,1): x->(-ui)/(u x+1)
                if x==INF: out.append(0); continue
                den=(u*x+1)%p
                out.append(INF if den==0 else (-ui)*pow(den,p-2,p)%p)
            else:
                # b^-1 = (1,ui;-u,0): x->(x+ui)/(-u x)
                if x==INF: out.append((-ui)%p*1 if False else ( (1*pow((-u)%p,p-2,p))%p )); continue
                if x==0: out.append(INF); continue
                out.append((x+ui)*pow((-u*x)%p,p-2,p)%p)
        return tuple(out)
    return A,Bm
def bfs(start,A,Bm,maxn):
    seen={start:None}; fr=[start]
    while fr and len(seen)<maxn:
        nf=[]
        for z in fr:
            for lab,w in (('a',A(z)),('b',Bm(z)),('B',Bm(z,True))):
                if w not in seen: seen[w]=(z,lab); nf.append(w)
                if len(seen)>=maxn: break
        fr=nf
    return seen
def path(seen,z):
    w=[]
    while seen[z] is not None:
        z0,l=seen[z]; w.append(l); z=z0
    return w[::-1]   # word from start to z: z = s_k ... s_1 start
if __name__=='__main__':
    idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
    i=int(sys.argv[1]); nmax=int(float(sys.argv[2]))
    E=ast.literal_eval(idx[i][4])
    c,hs=halves_of(E)
    print(i,idx[i][2],idx[i][3],flush=True)
    for j,(h,e) in enumerate(hs):
        p,data=setup(E,h)
        us=[R.u for R,k in data]
        xi=tuple(INF if k[1]%p==0 else k[0]*pow(k[1],p-2,p)%p for R,k in data)
        A,Bm=mk(p,us)
        t=time.time()
        S1=bfs(xi,A,Bm,nmax); S2=bfs((INF,INF),A,Bm,nmax)
        common=[z for z in S1 if z in S2]
        print(' half',j,'|orb xi|',len(S1),'|orb inf|',len(S2),'common',len(common),'%.0fs'%(time.time()-t),flush=True)
        if common:
            z=min(common,key=lambda z:len(path(S1,z))+len(path(S2,z)))
            print('   word xi->z',''.join(path(S1,z)),' word inf->z',''.join(path(S2,z)))
