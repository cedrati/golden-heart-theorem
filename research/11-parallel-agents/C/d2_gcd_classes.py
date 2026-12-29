# gcd of d2(c) over the first 60 admissible c, for 24 classes (one in twelve fertile, one in 120 sterile). Paths point to the agent's folder.
import sys,random,math
sys.path.insert(0,'/tmp/agents/C')
src=open('/tmp/agents/C/d2formula.py').read().split("w=(1,9,11,2,2); E=Eof(w)")[0]
exec(src)
L=[x.rstrip('\n').split('\t') for x in open('/home/claude/golden-heart-theorem/research/10-first-seeds/classes.tsv') if not x.startswith('#')][1:]
random.seed(3)
pick=[x for x in L if x[2]=='GIVES'][::12]+[x for x in L if x[2]=='NONE'][::120]
for m,w,s,r in pick:
    m=int(m); E=Eof(tuple(map(int,w.split()))); g=0; n=0
    for N in range(2,120):
        for e in range(-3*N,3*N):
            if math.gcd(e,N)!=1: continue
            A=(E[0]-1,E[1],E[2],E[3]-1); p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
            if p%m or q%m or math.gcd(p,q)!=m: continue
            try: d=d2form(E,m,e,N)
            except Exception: continue
            g=math.gcd(g,int(d)); n+=1
            if n>=60: break
        if n>=60: break
    print(s,m,w,'pgcd des d2 =',g,'(%d valeurs)'%n,'| m^2*... ? g/m =',g/m if m else '-')
