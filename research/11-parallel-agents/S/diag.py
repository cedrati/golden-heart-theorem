import sys,subprocess,ast
exec(open('/tmp/agents/S/ptest2.py').read().split("i=int(sys.argv[1])")[0].replace("for l in open('sols.txt')","for l in []"))

from collections import Counter
B=sys.argv[1]
for i in map(int,sys.argv[2:]):
    _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
    import re; _o=subprocess.run(["python3","/tmp/agents/S/halfx.py",str(i)],capture_output=True,text=True).stdout.strip(); hs=ast.literal_eval(re.match(r"^\d+ [\d ]+? (\(.*\))$",_o).group(1))[1]
    out=subprocess.run(['python3','/tmp/agents/S/stabprep.py',str(i)],capture_output=True,text=True).stdout.split('\n')[0].split()
    j,p,a,b,c,d,e,f=out
    r=subprocess.run(['nice','-n','10','/tmp/agents/S/stabc',p,a,b,c,d,e,f,B],capture_output=True,text=True).stdout.split('\n')
    gs=[tuple(map(int,l.split()[1:])) for l in r if l.startswith('F ')]
    C=Counter()
    for g in gs:
        if g==(1,0,0,1): continue
        q=inG(E,m,g); C['None' if q is None else ('in' if q else 'False')]+=1
    print(i,m,w,'factors(deg,mult):',[(len(h)-1,e) for h,e in hs],dict(C),flush=True)
