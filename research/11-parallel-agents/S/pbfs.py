exec(open('/tmp/agents/S/comp.py').read().split("if __name__")[0])
def parm(e,N): return (1-e*N, e*e, -N*N, 1+e*N)
def pbfs(i,c0s,B,NB,WB,maxpts=3000000):
    E=ast.literal_eval(idx[i][4]); Ei=inv(E)
    pars=[parm(*c) for c in c0s]
    seen=set(c0s); fr=list(c0s)
    while fr and len(seen)<maxpts:
        nf=[]
        for c in fr:
            cand=[act(E,c),act(Ei,c)]
            e,N=c
            for (e2,N2) in c0s:
                # images under P_{c2}^k : (e,N)-kD(e2,N2)
                D=e*N2-N*e2
                if D==0: continue
                step=D*N2
                kmax=(B+N)//abs(step)+1 if N2 else 0
                if N2==0:
                    kmax=(B)//abs(D)+1  # e changes only; bound |e|<=B
                for k in range(-kmax,kmax+1):
                    if k: 
                        d=(e-k*D*e2,N-k*D*N2)
                        if d[1]<0 or (d[1]==0 and d[0]<0): d=(-d[0],-d[1])
                        cand.append(d)
            for d in cand:
                if d[1]<=B and abs(d[0])<=B and d not in seen:
                    seen.add(d); nf.append(d)
        fr=nf
    win={c for c in seen if c[1]<=NB and abs(c[0])<=WB*c[1] and c[1]>0}
    return seen,win
if __name__=='__main__':
    sols=load(sys.argv[1]); i=int(sys.argv[2]); B=int(float(sys.argv[3])); NB=int(sys.argv[4]); WB=int(sys.argv[5])
    c0s=[tuple(map(int,x.split('/'))) for x in sys.argv[6:]]
    seen,win=pbfs(i,c0s,B,NB,WB)
    S=set(c for c in sols[i] if c[1]<=NB and abs(c[0])<=WB*c[1] and c[1]>0)
    print(i,'orbit pts',len(seen),'in window',len(win),'S',len(S),'S∩orb',len(S&win),'orb-S',len(win-S),'S-orb',sorted(S-win,key=lambda z:z[1])[:8])
