import sys,subprocess,ast
exec(open('/tmp/agents/S/ptest2.py').read().split("i=int(sys.argv[1])")[0].replace("for l in open('sols.txt')","for l in []"))
B=sys.argv[1]
tot=0;bad=0
for i in map(int,sys.argv[2:]):
    out=subprocess.run(['python3','/tmp/agents/S/stabprep.py',str(i)],capture_output=True,text=True).stdout.split('\n')[0].split()
    j,p,a,b,c,d,e,f=out
    r=subprocess.run(['nice','-n','10','/tmp/agents/S/stabc',p,a,b,c,d,e,f,B],capture_output=True,text=True).stdout.split('\n')
    gs=[tuple(map(int,l.split()[1:])) for l in r if l.startswith('F ')]
    _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
    res=[]
    for g in gs:
        if g==(1,0,0,1): continue
        q=inG(E,m,g); res.append(bool(q))
    tot+=len(res); bad+=res.count(False)
    print(i,m,w,st,'|Sigma∩box|-1 =',len(res),'all in G_E:',all(res),'traces:',sorted(set(abs(g[0]+g[3]) for g in gs if g!=(1,0,0,1)))[:6],flush=True)
print('total',tot,'not in G_E',bad)
