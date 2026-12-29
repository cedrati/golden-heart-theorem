exec(open('/tmp/agents/S/uf.py').read().split("for i in map")[0])
def nrm(A): return max(abs(x) for x in A)
def orbit(i,ngen,H,base=None,maxel=2000000):
    E=ast.literal_eval(idx[i][4]); S=sols.get(i,[]); Sset=set(S)
    gs=[E,inv(E)]
    for c in sorted(S,key=lambda v:v[1])[:ngen]:
        P=par(*c); gs+=[P,inv(P)]
    if base is None: base=[min(S,key=lambda v:v[1])]
    seen={(1,0,0,1)}; frontier=[(1,0,0,1)]; reach=set(); bad=0
    while frontier and len(seen)<maxel:
        nf=[]
        for g in frontier:
            for b in base:
                d=act(g,b)
                if inwin(d):
                    if d in Sset: reach.add(d)
                    else: bad+=1
            for A in gs:
                h=imul(g,A)
                if h[2]<0 or (h[2]==0 and h[3]<0): h=tuple(-x for x in h)
                if nrm(h)<=H and h not in seen: seen.add(h); nf.append(h)
        frontier=nf
    return len(S),len(reach),bad,len(seen),sorted(Sset-reach,key=lambda v:v[1])[:6]
def imul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
if __name__=='__main__':
    i=int(sys.argv[1]); ng=int(sys.argv[2]); H=int(float(sys.argv[3]))
    print(i,idx[i][1],idx[i][2],orbit(i,ng,H),flush=True)
